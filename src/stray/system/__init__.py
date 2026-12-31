"""Top-level system composition: StraySystem, SystemBuilder, and helpers."""

from stray.system.builder import SystemBuilder
from stray.system.bundles import (
    AgentRuntime,
    Observability,
    Scheduling,
    SecurityContext,
)
from stray.system.core import StraySystem
from stray.system.orchestrator import QueryOrchestrator
from stray.system.protocols import OrchestratorDeps

__all__ = [
    "AgentRuntime",
    "StraySystem",
    "Observability",
    "OrchestratorDeps",
    "QueryOrchestrator",
    "Scheduling",
    "SecurityContext",
    "SystemBuilder",
]
