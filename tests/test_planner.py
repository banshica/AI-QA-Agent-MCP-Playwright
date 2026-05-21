from agents.planner import Planner


def test_planner_fallback():
    p = Planner()
    plan = p.plan("Login and search employee")
    assert "steps" in plan
    assert len(plan["steps"]) > 0
    assert any(s.get("action") == "open_page" for s in plan["steps"])
