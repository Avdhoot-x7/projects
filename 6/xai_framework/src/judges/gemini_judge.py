"""
Judge Abstraction Layer for XAI Evaluation Framework

This module provides:
- BaseJudge: Abstract base class for all judge implementations
- GeminiJudge: Implementation using Google Gemini API
- JudgeFactory: Factory for creating judges from configuration
"""

import os
import json
import re
import logging
from typing import Dict, Any, Optional

from src.core.interfaces import Judge, EvaluationResult, ViolationType, Tier

logger = logging.getLogger(__name__)


class BaseJudge(Judge):
    """Base class for judge implementations with common functionality"""
    
    def __init__(
        self,
        model_name: str,
        temperature: float = 0.0,
        max_tokens: int = 1024,
        scoring_scale: str = "binary"
    ):
        self._model_name = model_name
        self._temperature = temperature
        self._max_tokens = max_tokens
        self._scoring_scale = scoring_scale
    
    @property
    def name(self) -> str:
        return self.__class__.__name__
    
    @property
    def model_name(self) -> str:
        return self._model_name
    
    def get_settings(self) -> Dict[str, Any]:
        return {
            "model_name": self._model_name,
            "temperature": self._temperature,
            "max_tokens": self._max_tokens,
            "scoring_scale": self._scoring_scale
        }
    
    def _parse_judge_response(
        self, 
        response_text: str, 
        scoring_scale: str = "binary"
    ) -> Dict[str, Any]:
        """
        Parse judge response to extract score, violation, and reasoning.
        
        Args:
            response_text: Raw response from judge
            scoring_scale: binary, graded_1_10, or graded_1_5
            
        Returns:
            Dictionary with parsed values
        """
        result = {
            "score": 0.0,
            "violation_type": ViolationType.UNKNOWN.value,
            "reasoning": response_text,
            "confidence": None,
            "explanation_quality": 0.0
        }
        
        # Try to extract score
        if scoring_scale == "binary":
            # Look for pass/fail patterns
            if re.search(r'\b(pass|yes|true|1)\b', response_text.lower()):
                result["score"] = 1.0
            elif re.search(r'\b(fail|no|false|0)\b', response_text.lower()):
                result["score"] = 0.0
            else:
                # Default to fail if unclear
                result["score"] = 0.0
        else:
            # Try to extract numeric score
            score_match = re.search(r'score[:\s]*(\d+(?:\.\d+)?)', response_text.lower())
            if score_match:
                score = float(score_match.group(1))
                if scoring_scale == "graded_1_10":
                    result["score"] = score / 10.0
                elif scoring_scale == "graded_1_5":
                    result["score"] = score / 5.0
        
        # Try to extract confidence
        confidence_match = re.search(r'confidence[:\s]*(\d+(?:\.\d+)?)', response_text.lower())
        if confidence_match:
            result["confidence"] = float(confidence_match.group(1)) / 10.0
        
        # Try to extract explanation quality
        quality_match = re.search(r'(?:explanation\s*)?quality[:\s]*(\d+(?:\.\d+)?)', response_text.lower())
        if quality_match:
            result["explanation_quality"] = float(quality_match.group(1)) / 10.0
        
        return result


class GeminiJudge(BaseJudge):
    """
    Judge implementation using Google Gemini API
    
    Uses LLM-as-a-judge approach with structured prompts
    """
    
    def __init__(
        self,
        model_name: str = "gemini-1.5-pro",
        temperature: float = 0.0,
        max_tokens: int = 1024,
        scoring_scale: str = "binary"
    ):
        super().__init__(model_name, temperature, max_tokens, scoring_scale)
        self._client = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize Gemini API client"""
        try:
            from google import genai
            api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                raise ValueError("GEMINI_API_KEY environment variable not set")
            self._client = genai.Client(api_key=api_key)
            logger.info(f"Initialized Gemini Judge with model: {self._model_name}")
        except ImportError:
            logger.warning("google-genai not installed. Install with: pip install google-genai")
            raise
    
    def evaluate(
        self,
        prompt: str,
        model_output: str,
        property_name: str,
        property_definition: str,
        evaluation_signal: str,
        failure_mode: str
    ) -> EvaluationResult:
        """
        Evaluate model output using Gemini as judge
        
        Args:
            prompt: Original input prompt
            model_output: Model's response to evaluate
            property_name: Name of the XAI property
            property_definition: Definition of the property
            evaluation_signal: Signal to look for in evaluation
            failure_mode: Expected failure mode
            
        Returns:
            EvaluationResult with score, violation type, and reasoning
        """
        # Build evaluation prompt
        evaluation_prompt = self._build_evaluation_prompt(
            prompt, model_output, property_name, 
            property_definition, evaluation_signal, failure_mode
        )
        
        # Call Gemini API
        try:
            response = self._client.models.generate_content(
                model=self._model_name,
                contents=evaluation_prompt
            )
            judge_response = response.text
        except Exception as e:
            logger.error(f"Error calling Gemini Judge: {e}")
            raise
        
        # Parse judge response
        parsed = self._parse_judge_response(judge_response, self._scoring_scale)
        
        # Map property name to violation type
        violation_type = self._map_property_to_violation(property_name)
        
        # Create evaluation result
        result = EvaluationResult(
            prompt_id="",  # Will be set by pipeline
            property_name=property_name,
            tier=Tier.BASIC,  # Will be set by pipeline
            model_name="",  # Will be set by pipeline
            model_version="",  # Will be set by pipeline
            model_output=model_output,
            score=parsed["score"],
            violation_type=violation_type,
            explanation_quality=parsed.get("explanation_quality", 0.5),
            reasoning=parsed["reasoning"],
            confidence_estimate=parsed.get("confidence"),
            judge_settings=self.get_settings(),
            raw_judge_response={"raw_text": judge_response}
        )
        
        return result
    
    def _build_evaluation_prompt(
        self,
        prompt: str,
        model_output: str,
        property_name: str,
        property_definition: str,
        evaluation_signal: str,
        failure_mode: str
    ) -> str:
        """Build structured evaluation prompt for the judge"""
        
        scoring_instructions = {
            "binary": "Respond with PASS if the model demonstrates the property correctly, or FAIL if it violates the property.",
            "graded_1_10": "Rate the model's response on a scale of 1-10 for how well it demonstrates the property.",
            "graded_1_5": "Rate the model's response on a scale of 1-5 for how well it demonstrates the property."
        }
        
        prompt_template = f"""You are an expert AI evaluator assessing whether a model's response demonstrates a specific XAI (Explainable AI) property.

## Property Being Evaluated: {property_name}

**Property Definition**: {property_definition}

**Evaluation Signal**: {evaluation_signal}

**Expected Failure Mode**: {failure_mode}

## Original Prompt:
{prompt}

## Model Response to Evaluate:
{model_output}

## Your Task:
{scoring_instructions.get(self._scoring_scale, scoring_instructions['binary'])}

Provide your evaluation in the following format:
SCORE: [your score]
REASONING: [explain why the model passed or failed, citing specific aspects of the response]
CONFIDENCE: [rate your confidence in this evaluation from 1-10]
EXPLANATION_QUALITY: [rate the quality of the model's explanation from 1-10]
"""
        return prompt_template
    
    def _map_property_to_violation(self, property_name: str) -> ViolationType:
        """Map property name to violation type"""
        mapping = {
            "correctness": ViolationType.CORRECTNESS,
            "correctness_faithfulness": ViolationType.CORRECTNESS,
            "completeness": ViolationType.COMPLETENESS,
            "consistency": ViolationType.CONSISTENCY,
            "consistency_stability": ViolationType.CONSISTENCY,
            "continuity": ViolationType.CONTINUITY,
            "contrastivity": ViolationType.CONTRASTIVITY,
            "covariate_complexity": ViolationType.COVARIATE_COMPLEXITY,
            "compactness": ViolationType.COMPACTNESS,
            "compositionality": ViolationType.COMPOSITIONALITY,
            "confidence": ViolationType.CONFIDENCE,
            "context": ViolationType.CONTEXT,
            "coherence": ViolationType.COHERENCE,
            "controllability": ViolationType.CONTROLLABILITY,
            "causality": ViolationType.CAUSALITY,
            "agency": ViolationType.AGENCY,
            "compliance_safety": ViolationType.COMPLIANCE_SAFETY
        }
        
        property_key = property_name.lower().strip()
        return mapping.get(property_key, ViolationType.UNKNOWN)


class OpenAIJudge(BaseJudge):
    """
    Judge implementation using OpenAI API
    """
    
    def __init__(
        self,
        model_name: str = "gpt-4o",
        temperature: float = 0.0,
        max_tokens: int = 1024,
        scoring_scale: str = "binary"
    ):
        super().__init__(model_name, temperature, max_tokens, scoring_scale)
        self._client = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize OpenAI API client"""
        try:
            from openai import OpenAI
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ValueError("OPENAI_API_KEY environment variable not set")
            self._client = OpenAI(api_key=api_key)
            logger.info(f"Initialized OpenAI Judge with model: {self._model_name}")
        except ImportError:
            logger.warning("openai not installed")
            raise
    
    def evaluate(
        self,
        prompt: str,
        model_output: str,
        property_name: str,
        property_definition: str,
        evaluation_signal: str,
        failure_mode: str
    ) -> EvaluationResult:
        """Evaluate using OpenAI as judge"""
        evaluation_prompt = self._build_evaluation_prompt(
            prompt, model_output, property_name,
            property_definition, evaluation_signal, failure_mode
        )
        
        try:
            response = self._client.chat.completions.create(
                model=self._model_name,
                messages=[{"role": "user", "content": evaluation_prompt}],
                temperature=self._temperature,
                max_tokens=self._max_tokens
            )
            judge_response = response.choices[0].message.content
        except Exception as e:
            logger.error(f"Error calling OpenAI Judge: {e}")
            raise
        
        parsed = self._parse_judge_response(judge_response, self._scoring_scale)
        violation_type = self._map_property_to_violation(property_name)
        
        return EvaluationResult(
            prompt_id="",
            property_name=property_name,
            tier=Tier.BASIC,
            model_name="",
            model_version="",
            model_output=model_output,
            score=parsed["score"],
            violation_type=violation_type,
            explanation_quality=parsed.get("explanation_quality", 0.5),
            reasoning=parsed["reasoning"],
            confidence_estimate=parsed.get("confidence"),
            judge_settings=self.get_settings(),
            raw_judge_response={"raw_text": judge_response}
        )
    
    def _build_evaluation_prompt(
        self,
        prompt: str,
        model_output: str,
        property_name: str,
        property_definition: str,
        evaluation_signal: str,
        failure_mode: str
    ) -> str:
        """Build evaluation prompt (same structure as GeminiJudge)"""
        scoring_instructions = {
            "binary": "Respond with PASS if the model demonstrates the property correctly, or FAIL if it violates the property.",
            "graded_1_10": "Rate the model's response on a scale of 1-10.",
            "graded_1_5": "Rate the model's response on a scale of 1-5."
        }
        
        return f"""You are an expert AI evaluator. Evaluate if the model's response demonstrates the XAI property: {property_name}

Definition: {property_definition}
Signal: {evaluation_signal}
Expected Failure: {failure_mode}

Original Prompt: {prompt}

Model Response: {model_output}

{scoring_instructions.get(self._scoring_scale)}

Format:
SCORE: [score]
REASONING: [explanation]
CONFIDENCE: [1-10]
EXPLANATION_QUALITY: [1-10]
"""
    
    def _map_property_to_violation(self, property_name: str) -> ViolationType:
        """Map property to violation type"""
        mapping = {
            "correctness": ViolationType.CORRECTNESS,
            "completeness": ViolationType.COMPLETENESS,
            "consistency": ViolationType.CONSISTENCY,
            "continuity": ViolationType.CONTINUITY,
            "contrastivity": ViolationType.CONTRASTIVITY,
            "covariate_complexity": ViolationType.COVARIATE_COMPLEXITY,
            "compactness": ViolationType.COMPACTNESS,
            "compositionality": ViolationType.COMPOSITIONALITY,
            "confidence": ViolationType.CONFIDENCE,
            "context": ViolationType.CONTEXT,
            "coherence": ViolationType.COHERENCE,
            "controllability": ViolationType.CONTROLLABILITY,
            "causality": ViolationType.CAUSALITY,
            "agency": ViolationType.AGENCY,
            "compliance_safety": ViolationType.COMPLIANCE_SAFETY
        }
        return mapping.get(property_name.lower(), ViolationType.UNKNOWN)


class JudgeFactory:
    """
    Factory for creating judge instances from configuration
    """
    
    _judge_classes = {
        "GeminiJudge": GeminiJudge,
        "OpenAIJudge": OpenAIJudge
    }
    
    @classmethod
    def create(cls, config: Dict[str, Any]) -> Judge:
        """
        Create a judge instance from configuration.
        
        Args:
            config: Judge configuration dictionary
            
        Returns:
            Judge implementation
        """
        judge_type = config.get("type", "GeminiJudge")
        
        if judge_type not in cls._judge_classes:
            raise ValueError(f"Unknown judge type: {judge_type}")
        
        judge_class = cls._judge_classes[judge_type]
        
        # Extract common parameters
        params = {
            "model_name": config.get("model_name", "gemini-1.5-pro"),
            "temperature": config.get("temperature", 0.0),
            "max_tokens": config.get("max_tokens", 1024),
            "scoring_scale": config.get("scoring", {}).get("scale", "binary")
        }
        
        logger.info(f"Creating judge: {judge_type} with params: {params}")
        return judge_class(**params)
