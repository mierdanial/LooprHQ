from app.agents import AGENTS, get_agent, requires_human_approval


def test_thirteen_agents_and_unique_ids():
    assert len(AGENTS) == 13
    assert len({agent.id for agent in AGENTS}) == 13


def test_operator_and_finance_guardrails():
    assert get_agent("ollie").name == "OLLIE"
    assert "never make payments" in get_agent("finch").system_prompt.lower()


def test_protected_actions_require_approval():
    assert requires_human_approval("send_email")
    assert requires_human_approval("production_deploy")
    assert not requires_human_approval("draft_blog_post")
