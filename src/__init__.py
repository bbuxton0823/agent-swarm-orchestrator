"""
Dynamic Agent Swarm Orchestrator

Hierarchical coordination system for spawning and managing specialized
AI agent swarms based on task complexity analysis.
"""

from .orchestrator import (
    AgentSpec,
    ComplexityLevel,
    CoordinationPattern,
    MasterOrchestrator,
    TaskAnalysis,
)

__version__ = "1.0.0"

__all__ = [
    "AgentSpec",
    "ComplexityLevel",
    "CoordinationPattern",
    "MasterOrchestrator",
    "TaskAnalysis",
    "__version__",
]
