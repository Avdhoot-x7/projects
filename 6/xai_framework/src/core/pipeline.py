"""
Evaluation Pipeline for XAI Evaluation Framework

This module provides:
- EvaluationPipeline: Main orchestration for the evaluation process
- PipelineConfig: Configuration for pipeline execution
- RetryHandler: Handles API retries and error recovery
"""

import os
import json
import logging
import time
from typing import Dict, List, Any, Optional, Callable
from datetime import datetime
from dataclasses import dataclass, field

from src.core.interfaces import (
    ModelInterface, Judge, EvaluationResult, 
    PropertyResult, FrameworkResult, Tier
)
from src.evaluation.loader import PromptLoader, PropertyMetadata
from src.evaluation.scorer import (
    TierScorer, PropertyAggregator, XAIIndexCalculator, ResultsManager
)

logger = logging.getLogger(__name__)


@dataclass
class PipelineConfig:
    """Configuration for evaluation pipeline"""
    experiment_name: str
    prompts_dir: str
    output_dir: str
    batch_size: int = 10
    retry_attempts: int = 3
    retry_delay: int = 2
    cache_responses: bool = False
    log_level: str = "INFO"
    save_raw_judge_responses: bool = True
    generate_visualizations: bool = True


class RetryHandler:
    """
    Handles retry logic for API failures
    """
    
    def __init__(self, max_attempts: int = 3, delay: int = 2):
        self.max_attempts = max_attempts
        self.delay = delay
    
    def execute_with_retry(
        self, 
        func: Callable, 
        *args, 
        **kwargs
    ) -> Any:
        """
        Execute function with retry logic
        
        Args:
            func: Function to execute
            *args, **kwargs: Arguments to pass to function
            
        Returns:
            Result from successful execution
            
        Raises:
            Last exception if all retries fail
        """
        last_exception = None
        
        for attempt in range(self.max_attempts):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                last_exception = e
                logger.warning(
                    f"Attempt {attempt + 1}/{self.max_attempts} failed: {e}"
                )
                if attempt < self.max_attempts - 1:
                    time.sleep(self.delay)
        
        logger.error(f"All {self.max_attempts} attempts failed")
        raise last_exception


class ResponseCache:
    """
    Simple cache for model responses to avoid redundant API calls
    """
    
    def __init__(self, cache_dir: Optional[str] = None):
        self.cache: Dict[str, str] = {}
        self.cache_dir = cache_dir
        
        if cache_dir and os.path.exists(cache_dir):
            self._load_cache()
    
    def _load_cache(self):
        """Load cache from disk"""
        cache_file = os.path.join(self.cache_dir, "response_cache.json")
        if os.path.exists(cache_file):
            with open(cache_file, 'r') as f:
                self.cache = json.load(f)
            logger.info(f"Loaded {len(self.cache)} cached responses")
    
    def _save_cache(self):
        """Save cache to disk"""
        if not self.cache_dir:
            return
        
        os.makedirs(self.cache_dir, exist_ok=True)
        cache_file = os.path.join(self.cache_dir, "response_cache.json")
        
        with open(cache_file, 'w') as f:
            json.dump(self.cache, f)
    
    def get(self, prompt: str) -> Optional[str]:
        """Get cached response for prompt"""
        return self.cache.get(prompt)
    
    def set(self, prompt: str, response: str):
        """Cache response for prompt"""
        # Use hash of prompt as key to avoid issues with long prompts
        import hashlib
        key = hashlib.sha256(prompt.encode()).hexdigest()
        self.cache[key] = response


class EvaluationPipeline:
    """
    Main evaluation pipeline that orchestrates:
    1. Prompt loading
    2. Model inference
    3. Judge evaluation
    4. Result aggregation
    """
    
    def __init__(
        self,
        config: PipelineConfig,
        model: ModelInterface,
        judge: Judge
    ):
        """
        Initialize evaluation pipeline
        
        Args:
            config: Pipeline configuration
            model: Model to evaluate
            judge: Judge for evaluation
        """
        self.config = config
        self.model = model
        self.judge = judge
        
        # Initialize components
        self.loader = PromptLoader(config.prompts_dir)
        self.tier_scorer = TierScorer()
        self.property_aggregator = PropertyAggregator(self.tier_scorer)
        self.xai_calculator = XAIIndexCalculator()
        self.results_manager = ResultsManager(config.output_dir)
        self.retry_handler = RetryHandler(
            config.retry_attempts, 
            config.retry_delay
        )
        
        # Initialize cache if enabled
        self.cache = None
        if config.cache_responses:
            cache_dir = os.path.join(config.output_dir, "cache")
            self.cache = ResponseCache(cache_dir)
        
        # Setup logging
        logging.basicConfig(
            level=getattr(logging, config.log_level),
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
        logger.info(f"Initialized EvaluationPipeline for experiment: {config.experiment_name}")
    
    def evaluate_property(
        self, 
        property_meta: PropertyMetadata,
        progress_callback: Optional[Callable] = None
    ) -> PropertyResult:
        """
        Evaluate a single property
        
        Args:
            property_meta: Property metadata with prompts
            progress_callback: Optional callback for progress updates
            
        Returns:
            PropertyResult with aggregated evaluation
        """
        logger.info(f"Evaluating property: {property_meta.property_name}")
        
        results: List[EvaluationResult] = []
        prompts = property_meta.prompts
        
        for idx, prompt in enumerate(prompts):
            logger.debug(f"Evaluating prompt {idx + 1}/{len(prompts)}: {prompt.prompt_id}")
            
            try:
                # Generate model response
                model_output = self._generate_with_retry(prompt.text)
                
                # Evaluate with judge
                eval_result = self._evaluate_with_retry(
                    prompt, model_output, property_meta.definition
                )
                
                # Populate result fields
                eval_result.prompt_id = prompt.prompt_id
                eval_result.tier = prompt.tier
                eval_result.model_name = self.model.name
                eval_result.model_version = self.model.version
                
                results.append(eval_result)
                
                # Progress callback
                if progress_callback:
                    progress_callback(idx + 1, len(prompts))
                    
            except Exception as e:
                logger.error(f"Error evaluating prompt {prompt.prompt_id}: {e}")
                # Continue with next prompt
                continue
        
        # Aggregate results
        property_result = self.property_aggregator.aggregate(
            property_meta.property_name,
            property_meta.definition,
            results
        )
        
        # Save individual property results
        self.results_manager.save_property_results(property_result)
        
        logger.info(
            f"Completed {property_meta.property_name}: "
            f"Score = {property_result.property_score:.3f}"
        )
        
        return property_result
    
    def _generate_with_retry(self, prompt: str) -> str:
        """Generate response with retry logic"""
        
        # Check cache
        if self.cache:
            cached = self.cache.get(prompt)
            if cached:
                logger.debug("Using cached response")
                return cached
        
        def generate():
            return self.model.generate(prompt)
        
        response = self.retry_handler.execute_with_retry(generate)
        
        # Cache response
        if self.cache:
            self.cache.set(prompt, response)
            self.cache._save_cache()
        
        return response
    
    def _evaluate_with_retry(
        self, 
        prompt, 
        model_output: str,
        property_definition: str
    ) -> EvaluationResult:
        """Evaluate with retry logic"""
        
        def evaluate():
            return self.judge.evaluate(
                prompt=prompt.text,
                model_output=model_output,
                property_name=prompt.property_name,
                property_definition=property_definition,
                evaluation_signal=prompt.evaluation_signal,
                failure_mode=prompt.expected_failure_mode
            )
        
        return self.retry_handler.execute_with_retry(evaluate)
    
    def run(
        self,
        properties: Optional[List[str]] = None,
        progress_callback: Optional[Callable] = None
    ) -> FrameworkResult:
        """
        Run the full evaluation pipeline
        
        Args:
            properties: Optional list of property names to evaluate.
                       If None, evaluates all properties.
            progress_callback: Optional callback for progress updates
            
        Returns:
            FrameworkResult with all evaluation metrics
        """
        logger.info("Starting full evaluation pipeline")
        start_time = time.time()
        
        # Get properties to evaluate
        if properties:
            property_metas = [
                self.loader.get_property(p) for p in properties
            ]
            property_metas = [p for p in property_metas if p]
        else:
            property_metas = self.loader.get_all_properties()
        
        logger.info(f"Evaluating {len(property_metas)} properties")
        
        # Evaluate each property
        property_results: List[PropertyResult] = []
        
        for idx, prop_meta in enumerate(property_metas):
            logger.info(f"Property {idx + 1}/{len(property_metas)}: {prop_meta.property_name}")
            
            try:
                property_result = self.evaluate_property(
                    prop_meta,
                    progress_callback=lambda p, t: progress_callback(
                        idx, p, t, len(property_metas)
                    ) if progress_callback else None
                )
                property_results.append(property_result)
                
            except Exception as e:
                logger.error(f"Error evaluating property {prop_meta.property_name}: {e}")
                continue
        
        # Calculate XAI Index and metrics
        xai_index = self.xai_calculator.calculate(property_results)
        quantitative_metrics = self.xai_calculator.calculate_quantitative_metrics(
            property_results
        )
        qualitative_diagnostics = self.xai_calculator.calculate_qualitative_diagnostics(
            property_results
        )
        
        # Create framework result
        framework_result = FrameworkResult(
            xai_index=xai_index,
            experiment_name=self.config.experiment_name,
            property_results=property_results,
            quantitative_metrics=quantitative_metrics,
            qualitative_diagnostics=qualitative_diagnostics,
            timestamp=datetime.now().isoformat(),
            framework_version="1.0.0",
            config_used={
                "model": self.model.get_metadata(),
                "judge": self.judge.get_settings(),
                "scoring": self.tier_scorer.weights
            }
        )
        
        # Save final results
        self.results_manager.save_results(framework_result)
        
        elapsed_time = time.time() - start_time
        logger.info(f"Evaluation complete in {elapsed_time:.1f}s")
        logger.info(f"XAI Index: {xai_index:.3f}")
        
        return framework_result
    
    def validate_dataset(self) -> Dict[str, Any]:
        """
        Validate the loaded dataset
        
        Returns:
            Validation results
        """
        return self.loader.validate_dataset()


class ComparativeEvaluator:
    """
    Supports evaluation across multiple models for comparison
    """
    
    def __init__(self, config: PipelineConfig):
        self.config = config
        self.results: Dict[str, FrameworkResult] = {}
    
    def add_result(self, model_name: str, result: FrameworkResult):
        """Add evaluation result for a model"""
        self.results[model_name] = result
    
    def compare(self) -> Dict[str, Any]:
        """
        Generate comparison results
        
        Returns:
            Dictionary with comparative analysis
        """
        if not self.results:
            return {"error": "No results to compare"}
        
        comparison = {
            "models": list(self.results.keys()),
            "xai_indices": {},
            "property_comparison": {},
            "winner": None
}
        
        # Extract XAI indices
        for model_name, result in self.results.items():
            comparison["xai_indices"][model_name] = result.xai_index
        
        # Find winner
        if comparison["xai_indices"]:
            winner = max(
                comparison["xai_indices"].items(),
                key=lambda x: x[1]
            )
            comparison["winner"] = winner[0]
            comparison["winning_score"] = winner[1]
        
        # Property-level comparison
        for prop_result in list(self.results.values())[0].property_results:
            prop_name = prop_result.property_name
            comparison["property_comparison"][prop_name] = {}
            
            for model_name, result in self.results.items():
                model_prop = next(
                    (p for p in result.property_results if p.property_name == prop_name),
                    None
                )
                if model_prop:
                    comparison["property_comparison"][prop_name][model_name] = (
                        model_prop.property_score
                    )
        
        return comparison
