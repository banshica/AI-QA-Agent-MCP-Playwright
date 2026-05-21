from agents.planner import Planner
from agents.executor import Executor


def test_executor_smoke(tmp_path):
    p = Planner()
    plan = p.plan("Login")
    ex = Executor(output_dir=str(tmp_path))
    res = ex.execute_plan(plan)
    assert "status" in res
