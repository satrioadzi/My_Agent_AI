"""StrayAgent — routes channel messages (Telegram) through the Stray brain.

The brain adds Gmail (read + approval-gated send) and live data tools on top
of the OmniRoute cloud combo; see ``stray.server.stray_brain``.
"""

from __future__ import annotations

from typing import Any, Optional

from stray.agents._stubs import AgentContext, AgentResult, BaseAgent
from stray.core.registry import AgentRegistry


@AgentRegistry.register("stray")
class StrayAgent(BaseAgent):
    agent_id = "stray"

    def run(
        self, input: str, context: Optional[AgentContext] = None, **kwargs: Any
    ) -> AgentResult:
        from stray.engine._openai_compat import messages_to_dicts
        from stray.server.stray_brain import reply

        self._emit_turn_start(input)
        messages = messages_to_dicts(self._build_messages(input, context))
        # ponytail: one draft slot for the channel; Telegram is locked to one chat.
        text, _ = reply("telegram", messages)
        from stray.engine.openai_compat_engines import OmniRouteEngine

        text = OmniRouteEngine._persona(text)  # name swapped in by the channel
        self._emit_turn_end(content_length=len(text))
        return AgentResult(content=text, turns=1)


__all__ = ["StrayAgent"]
