"""
XAI Evaluation Framework

A modular, extensible, production-ready framework for evaluating
Explainable AI (XAI) properties using LLM-as-a-judge approach.
"""

__version__ = "1.0.0"
__author__ = "XAI Evaluation Team"

from .core.interfaces import (
    ModelInterface,
    Judge,
    EvaluationResult,
    PropertyResult,
    FrameworkResult,
    Tier,
    ViolationType
)

from .core.pipeline import EvaluationPipeline, PipelineConfig

__all__ = [
    # Core interfaces
    "ModelInterface",
    "Judge",
    "EvaluationResult", 
    "PropertyResult",
    "FrameworkResult",
    "Tier",
    "ViolationType",
    # Pipeline
    "EvaluationPipeline",
    "PipelineConfig",
]
