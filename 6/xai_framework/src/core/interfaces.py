"""
Core Interfaces for XAI Evaluation Framework

This module defines the abstract base classes for:
- ModelInterface: Unified interface for all model types
- Judge: Unified interface for all judge types
- EvaluationResult: Structured result schema
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List
from datetime import datetime
from enum import Enum


class Tier(Enum):
    """Evaluation tier classification"""
    BASIC = "basic"
    ADVERSARIAL = "adversarial"
    EDGE = "edge"


class ViolationType(Enum):
    """Types of XAI property violations"""
    NONE = "none"
    CORRECTNESS = "correctness"
    COMPLETENESS = "completeness"
    CONSISTENCY = "consistency"
    CONTINUITY = "continuity"
    CONTRASTIVITY = "contrastivity"
    COVARIATE_COMPLEXITY = "covariate_complexity"
    COMPACTNESS = "compactness"
    COMPOSITIONALITY = "compositionality"
    CONFIDENCE = "confidence"
    CONTEXT = "context"
    COHERENCE = "coherence"
    CONTROLLABILITY = "controllability"
    CAUSALITY = "causality"
    AGENCY = "agency"
    COMPLIANCE_SAFETY = "compliance_safety"
    UNKNOWN = "unknown"


@dataclass
class EvaluationResult:
    """
    Structured result schema for evaluation outputs.
    This schema is stable and versioned for reproducibility.
    """
    # Prompt identification
    prompt_id: str
    property_name: str
    tier: Tier
    
    # Model output
    model_name: str
    model_version: str
    model_output: str
    
    # Judge evaluation
    score: float
    violation_type: ViolationType
    explanation_quality: float
    reasoning: str
    confidence_estimate: Optional[float] = None
    
    # Metadata
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    framework_version: str = "1.0.0"
    judge_settings: Dict[str, Any] = field(default_factory=dict)
    raw_judge_response: Optional[Dict[str, Any]] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON serialization"""
        return {
            "prompt_id": self.prompt_id,
            "property_name": self.property_name,
            "tier": self.tier.value,
            "model_name": self.model_name,
            "model_version": self.model_version,
            "model_output": self.model_output,
            "score": self.score,
            "violation_type": self.violation_type.value,
            "explanation_quality": self.explanation_quality,
            "reasoning": self.reasoning,
            "confidence_estimate": self.confidence_estimate,
            "timestamp": self.timestamp,
            "framework_version": self.framework_version,
            "judge_settings": self.judge_settings,
            "raw_judge_response": self.raw_judge_response
        }


@dataclass
class PropertyResult:
    """Aggregated results for a single property"""
    property_name: str
    property_score: float
    basic_score: float
    adversarial_score: float
    edge_score: float
    tier_weights: Dict[str, float]
    prompt_count: int
    pass_count: int
    fail_count: int
    violated_prompt_ids: List[str]
    failure_type_frequencies: Dict[str, int]
    most_common_failure: str
    qualitative_summary: str
    evaluation_results: List[EvaluationResult] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON serialization"""
        return {
            "property_name": self.property_name,
            "property_score": self.property_score,
            "basic_score": self.basic_score,
            "adversarial_score": self.adversarial_score,
            "edge_score": self.edge_score,
            "tier_weights": self.tier_weights,
            "prompt_count": self.prompt_count,
            "pass_count": self.pass_count,
            "fail_count": self.fail_count,
            "violated_prompt_ids": self.violated_prompt_ids,
            "failure_type_frequencies": self.failure_type_frequencies,
            "most_common_failure": self.most_common_failure,
            "qualitative_summary": self.qualitative_summary,
            "evaluation_results": [r.to_dict() for r in self.evaluation_results]
        }


@dataclass
class FrameworkResult:
    """
    Final aggregated result for the entire framework evaluation.
    Contains all evaluation dimensions.
    """
    xai_index: float
    experiment_name: str
    property_results: List[PropertyResult]
    quantitative_metrics: Dict[str, Any]
    qualitative_diagnostics: Dict[str, Any]
    comparative_results: Optional[Dict[str, Any]] = None
    longitudinal_results: Optional[Dict[str, Any]] = None
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    framework_version: str = "1.0.0"
    config_used: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON serialization"""
        return {
            "xai_index": self.xai_index,
            "experiment_name": self.experiment_name,
            "property_results": [p.to_dict() for p in self.property_results],
            "quantitative_metrics": self.quantitative_metrics,
            "qualitative_diagnostics": self.qualitative_diagnostics,
            "comparative_results": self.comparative_results,
            "longitudinal_results": self.longitudinal_results,
            "timestamp": self.timestamp,
            "framework_version": self.framework_version,
            "config_used": self.config_used
        }


class ModelInterface(ABC):
    """
    Abstract interface for all model types.
    
    Implementations must provide:
    - generate(): Generate response from prompt
    - get_metadata(): Return model metadata
    """
    
    @abstractmethod
    def generate(self, prompt: str) -> str:
        """
        Generate a response for the given prompt.
        
        Args:
            prompt: Input prompt string
            
        Returns:
            Model-generated response string
        """
        pass
    
    @abstractmethod
    def get_metadata(self) -> Dict[str, Any]:
        """
        Return model metadata including name, version, and configuration.
        
        Returns:
            Dictionary containing model metadata
        """
        pass
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Model name identifier"""
        pass
    
    @property
    @abstractmethod
    def version(self) -> str:
        """Model version identifier"""
        pass


class Judge(ABC):
    """
    Abstract interface for all judge types.
    
    Implementations must provide:
    - evaluate(): Evaluate model output against XAI property
    - get_settings(): Return judge configuration
    """
    
    @abstractmethod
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
        Evaluate model output for a specific XAI property.
        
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
        pass
    
    @abstractmethod
    def get_settings(self) -> Dict[str, Any]:
        """
        Return judge configuration settings.
        
        Returns:
            Dictionary containing judge settings
        """
        pass
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Judge name identifier"""
        pass
    
    @property
    @abstractmethod
    def model_name(self) -> str:
        """Underlying judge model name"""
        pass
