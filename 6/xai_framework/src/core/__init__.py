"""
XAI Evaluation Framework

A modular, extensible framework for evaluating XAI properties.
"""

__version__ = "1.0.0"
__author__ = "XAI Evaluation Team"

from .interfaces import (
    ModelInterface,
    Judge,
    EvaluationResult,
    PropertyResult,
    FrameworkResult,
    Tier,
    ViolationType
)

from .pipeline import EvaluationPipeline, PipelineConfig

__all__ = [
    "ModelInterface",
    "Judge",
    "EvaluationResult", 
    "PropertyResult",
    "FrameworkResult",
    "Tier",
    "ViolationType",
    "EvaluationPipeline",
    "PipelineConfig"
]
