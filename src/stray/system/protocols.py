"""Structural protocols for substituting fakes in place of StraySystem."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, List, Optional, Protocol

if TYPE_CHECKING:
    from stray.core.config import StrayConfig
    from stray.core.events import EventBus
    from stray.engine._stubs import InferenceEngine
    from stray.security.capabilities import CapabilityPolicy
    from stray.sessions.session import SessionStore
    from stray.tools._stubs import BaseTool
    from stray.tools.storage._stubs import MemoryBackend
    from stray.traces.collector import TraceCollector
    from stray.traces.store import TraceStore


class OrchestratorDeps(Protocol):
    """Minimum surface of StraySystem that QueryOrchestrator depends on.

    Tests can satisfy this with a lightweight class — no need to construct
    the full StraySystem dataclass or materialize every subsystem.
    """

    config: StrayConfig
    bus: EventBus
    engine: InferenceEngine
    engine_key: str
    model: str
    agent_name: str
    tools: List[BaseTool]
    memory_backend: Optional[MemoryBackend]
    capability_policy: Optional[CapabilityPolicy]
    rate_limiter: Optional[Any]
    session_store: Optional[SessionStore]
    trace_store: Optional[TraceStore]
    trace_collector: Optional[TraceCollector]  # written by _run_agent

    # Optional attribute (getattr with default) — declared for type clarity.
    _skill_few_shot_examples: Any
