from __future__ import annotations

from arcloom import Run
from arcloom.contracts import Reply, ToolCall


class SingleToolLoop:
    name = "single-tool-loop@1"

    def run(self, session: Run) -> Reply:
        action = session.decide()
        if isinstance(action, ToolCall):
            session.call_tool(action)
            action = session.decide()
        if isinstance(action, Reply) and session.check_finish(action):
            return action
        return Reply("This task requires more steps than the current workflow permits.", "failed")
