from langchain_core.tools import tool

from claims_agent.agent import make_llm
from claims_agent.config import Settings


@tool
def get_member(member_id: str) -> str:
    """Look up a member."""
    return "{}"


def test_claude_request_has_no_temperature_and_no_forced_tool_choice(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test")
    llm = make_llm(Settings(llm_provider="anthropic", chat_model="claude-opus-5-5", llm_effort="medium"))
    bound = llm.bind_tools([get_member])
    p = llm._get_request_payload([("system", "S"), ("human", "hi")], **bound.kwargs)
    assert p["model"] == "claude-opus-5-5" and p["output_config"] == {"effort": "medium"}
    assert "temperature" not in p and "tool_choice" not in p
    assert p["system"] == "S" and p["tools"][0]["name"] == "get_member"
