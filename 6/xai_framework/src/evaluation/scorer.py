"""
Tier-Based Scoring Engine for XAI Evaluation Framework

This module provides:
- TierScorer: Calculates scores based on tier weights
- PropertyAggregator: Aggregates results per property
- XAIIndexCalculator: Calculates the final XAI Index
"""

import logging
from typing import Dict, List, Any, Optional
from collections import Counter

from src.core.interfaces import (
    EvaluationResult, PropertyResult, FrameworkResult, 
    Tier, ViolationType
)

logger = logging.getLogger(__name__)


class TierScorer:
    """
    Calculates scores based on configurable tier weights
    
    Default tier weights:
    - Basic: 0.2
    - Adversarial: 0.5
    - Edge: 0.3
    """
    
    def __init__(self, weights: Optional[Dict[str, float]] = None):
        """
        Initialize scorer with tier weights
        
        Args:
            weights: Dictionary with tier weights. If None, uses defaults.
        """
        self.weights = weights or {
            "basic": 0.2,
            "adversarial": 0.5,
            "edge": 0.3
        }
        
        # Normalize weights to sum to 1
        total = sum(self.weights.values())
        self.normalized_weights = {
            tier: weight / total for tier, weight in self.weights.items()
        }
        
        logger.info(f"Initialized TierScorer with weights: {self.normalized_weights}")
    
    def calculate_tier_score(self, results: List[EvaluationResult], tier: Tier) -> float:
        """
        Calculate mean score for a specific tier
        
        Args:
            results: List of evaluation results
            tier: The tier to calculate score for
            
        Returns:
            Mean score for the tier (0.0 to 1.0)
        """
        tier_results = [r for r in results if r.tier == tier]
        
        if not tier_results:
            logger.warning(f"No results found for tier: {tier.value}")
            return 0.0
        
        scores = [r.score for r in tier_results]
        return sum(scores) / len(scores)
    
    def calculate_property_score(self, results: List[EvaluationResult]) -> float:
        """
        Calculate weighted property score using tier weights
        
        Formula: PropertyScore = Σ (tier_score × tier_weight)
        
        Args:
            results: List of evaluation results for a property
            
        Returns:
            Weighted property score (0.0 to 1.0)
        """
        tier_scores = {}
        
        for tier in [Tier.BASIC, Tier.ADVERSARIAL, Tier.EDGE]:
            tier_score = self.calculate_tier_score(results, tier)
            tier_scores[tier.value] = tier_score
            logger.debug(f"{tier.value} score: {tier_score:.3f}")
        
        # Calculate weighted sum
        property_score = sum(
            tier_scores[tier.value] * self.normalized_weights[tier.value]
            for tier in [Tier.BASIC, Tier.ADVERSARIAL, Tier.EDGE]
        )
        
        logger.info(f"Property score: {property_score:.3f}")
        return property_score
    
    def get_tier_breakdown(self, results: List[EvaluationResult]) -> Dict[str, float]:
        """
        Get score breakdown by tier
        
        Args:
            results: List of evaluation results
            
        Returns:
            Dictionary with tier scores
        """
        return {
            "basic": self.calculate_tier_score(results, Tier.BASIC),
            "adversarial": self.calculate_tier_score(results, Tier.ADVERSARIAL),
            "edge": self.calculate_tier_score(results, Tier.EDGE)
        }


class PropertyAggregator:
    """
    Aggregates evaluation results for a single property
    """
    
    def __init__(self, tier_scorer: TierScorer):
        self.tier_scorer = tier_scorer
    
    def aggregate(
        self,
        property_name: str,
        property_definition: str,
        results: List[EvaluationResult]
    ) -> PropertyResult:
        """
        Aggregate results for a property
        
        Args:
            property_name: Name of the property
            property_definition: Definition of the property
            results: List of evaluation results
            
        Returns:
            PropertyResult with aggregated metrics
        """
        if not results:
            raise ValueError("No results to aggregate")
        
        # Calculate tier scores
        tier_breakdown = self.tier_scorer.get_tier_breakdown(results)
        property_score = self.tier_scorer.calculate_property_score(results)
        
        # Calculate pass/fail counts
        pass_count = sum(1 for r in results if r.score >= 0.5)
        fail_count = len(results) - pass_count
        
        # Find violated prompt IDs
        violated_prompt_ids = [
            r.prompt_id for r in results if r.score < 0.5
        ]
        
        # Calculate failure type frequencies
        violation_types = [r.violation_type.value for r in results if r.score < 0.5]
        failure_frequencies = dict(Counter(violation_types))
        
        # Find most common failure
        most_common_failure = "none"
        if failure_frequencies:
            most_common_failure = max(failure_frequencies, key=failure_frequencies.get)
        
        # Generate qualitative summary
        qualitative_summary = self._generate_summary(
            property_name, tier_breakdown, failure_frequencies
        )
        
        return PropertyResult(
            property_name=property_name,
            property_score=property_score,
            basic_score=tier_breakdown["basic"],
            adversarial_score=tier_breakdown["adversarial"],
            edge_score=tier_breakdown["edge"],
            tier_weights=self.tier_scorer.normalized_weights,
            prompt_count=len(results),
            pass_count=pass_count,
            fail_count=fail_count,
            violated_prompt_ids=violated_prompt_ids,
            failure_type_frequencies=failure_frequencies,
            most_common_failure=most_common_failure,
            qualitative_summary=qualitative_summary,
            evaluation_results=results
        )
    
    def _generate_summary(
        self,
        property_name: str,
        tier_breakdown: Dict[str, float],
        failure_frequencies: Dict[str, int]
    ) -> str:
        """Generate human-readable qualitative summary"""
        
        # Determine overall performance
        overall = sum(tier_breakdown.values()) / 3
        if overall >= 0.8:
            performance = "excellent"
        elif overall >= 0.6:
            performance = "good"
        elif overall >= 0.4:
            performance = "moderate"
        else:
            performance = "poor"
        
        # Identify weakest tier
        weakest = min(tier_breakdown, key=tier_breakdown.get)
        
        # Identify top failure types
        top_failures = sorted(
            failure_frequencies.items(), 
            key=lambda x: x[1], 
            reverse=True
        )[:3]
        
        summary = f"The model shows {performance} performance on {property_name}. "
        summary += f"Basic tier: {tier_breakdown['basic']:.1%}, "
        summary += f"Adversarial: {tier_breakdown['adversarial']:.1%}, "
        summary += f"Edge: {tier_breakdown['edge']:.1%}. "
        
        if top_failures:
            summary += f"Most common failures: {', '.join(f'{k} ({v})' for k, v in top_failures)}. "
        
        summary += f"Weakest area: {weakest} tier."

        return summary


class XAIIndexCalculator:
    """
    Calculates the final XAI Index from property results
    
    XAI_Index = mean(PropertyScore_1 … PropertyScore_15)
    """
    
    def __init__(self, property_weights: Optional[Dict[str, float]] = None):
        """
        Initialize calculator
        
        Args:
            property_weights: Optional weights for each property.
                             If None, uses equal weights.
        """
        self.property_weights = property_weights
    
    def calculate(
        self,
        property_results: List[PropertyResult]
    ) -> float:
        """
        Calculate XAI Index from property results
        
        Args:
            property_results: List of property results
            
        Returns:
            XAI Index (0.0 to 1.0)
        """
        if not property_results:
            raise ValueError("No property results to calculate XAI Index")
        
        if self.property_weights:
            # Use weighted average
            weighted_sum = 0.0
            total_weight = 0.0
            
            for prop_result in property_results:
                weight = self.property_weights.get(prop_result.property_name, 1.0)
                weighted_sum += prop_result.property_score * weight
                total_weight += weight
            
            xai_index = weighted_sum / total_weight if total_weight > 0 else 0.0
        else:
            # Use simple average
            scores = [r.property_score for r in property_results]
            xai_index = sum(scores) / len(scores)
        
        logger.info(f"XAI Index: {xai_index:.3f}")
        return xai_index
    
    def calculate_quantitative_metrics(
        self,
        property_results: List[PropertyResult]
    ) -> Dict[str, Any]:
        """
        Calculate quantitative metrics from property results
        
        Args:
            property_results: List of property results
            
        Returns:
            Dictionary with quantitative metrics
        """
        all_scores = [r.property_score for r in property_results]
        
        # Pass/fail rates
        total_prompts = sum(r.prompt_count for r in property_results)
        total_passes = sum(r.pass_count for r in property_results)
        total_fails = sum(r.fail_count for r in property_results)
        
        metrics = {
            "xai_index": self.calculate(property_results),
            "property_count": len(property_results),
            "total_prompts": total_prompts,
            "pass_count": total_passes,
            "fail_count": total_fails,
            "overall_pass_rate": total_passes / total_prompts if total_prompts > 0 else 0.0,
            "property_scores": {
                r.property_name: r.property_score for r in property_results
            },
            "tier_breakdown": {
                r.property_name: {
                    "basic": r.basic_score,
                    "adversarial": r.adversarial_score,
                    "edge": r.edge_score
                }
                for r in property_results
            }
        }
        
        return metrics
    
    def calculate_qualitative_diagnostics(
        self,
        property_results: List[PropertyResult]
    ) -> Dict[str, Any]:
        """
        Calculate qualitative diagnostics
        
        Args:
            property_results: List of property results
            
        Returns:
            Dictionary with qualitative diagnostics
        """
        # Aggregate failure patterns
        all_failures = {}
        for prop_result in property_results:
            for failure_type, count in prop_result.failure_type_frequencies.items():
                if failure_type not in all_failures:
                    all_failures[failure_type] = 0
                all_failures[failure_type] += count
        
        # Find dominant failure patterns
        dominant_failures = sorted(
            all_failures.items(),
            key=lambda x: x[1],
            reverse=True
        )[:5]
        
        # Aggregate qualitative summaries
        summaries = [r.qualitative_summary for r in property_results]
        
        diagnostics = {
            "dominant_failure_patterns": [
                {"type": f, "count": c} for f, c in dominant_failures
            ],
            "property_summaries": {
                r.property_name: r.qualitative_summary 
                for r in property_results
            },
            "weakest_properties": sorted(
                [(r.property_name, r.property_score) for r in property_results],
                key=lambda x: x[1]
            )[:3],
            "strongest_properties": sorted(
                [(r.property_name, r.property_score) for r in property_results],
                key=lambda x: x[1],
                reverse=True
            )[:3]
        }
        
        return diagnostics


class ResultsManager:
    """
    Manages storage and retrieval of evaluation results
    """
    
    def __init__(self, output_dir: str):
        self.output_dir = output_dir
    
    def save_results(self, result: FrameworkResult, format: str = "json"):
        """Save framework results to file"""
        import json
        from datetime import datetime
        
        if format == "json":
            filename = f"xai_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            filepath = os.path.join(self.output_dir, filename)
            
            with open(filepath, 'w') as f:
                json.dump(result.to_dict(), f, indent=2)
            
            logger.info(f"Results saved to {filepath}")
            return filepath
        else:
            raise ValueError(f"Unsupported format: {format}")
    
    def save_property_results(self, result: PropertyResult, format: str = "json"):
        """Save individual property results"""
        import json
        from datetime import datetime
        
        if format == "json":
            filename = f"{result.property_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            filepath = os.path.join(self.output_dir, filename)
            
            with open(filepath, 'w') as f:
                json.dump(result.to_dict(), f, indent=2)
            
            return filepath
        else:
            raise ValueError(f"Unsupported format: {format}")
    
    def load_results(self, filepath: str) -> FrameworkResult:
        """Load results from file"""
        import json
        
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        # Reconstruct FrameworkResult from dict
        # (simplified - in production would use proper deserialization)
        return data


import os
