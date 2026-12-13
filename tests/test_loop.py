import unittest
from unittest.mock import Mock

from arcloom.contracts import Reply, ToolCall
from arcloom_single_tool import SingleToolLoop


class SingleToolTests(unittest.TestCase):
    def test_only_first_request_is_executed(self):
        session = Mock()
        session.decide.return_value = ToolCall("lookup", {})
        reply = SingleToolLoop().run(session)
        session.call_tool.assert_called_once_with(ToolCall("lookup", {}))
        self.assertEqual(reply.status, "failed")

    def test_direct_reply_is_checked(self):
        session = Mock()
        session.decide.return_value = Reply("ok")
        self.assertEqual(SingleToolLoop().run(session).text, "ok")
        session.check_finish.assert_called_once_with(Reply("ok"))
        session.call_tool.assert_not_called()
