import os
import json
from agents.planner import Planner
from agents.executor import Executor


def main():
    p = Planner()
    user = input("Enter test request: ")
    plan = p.plan(user)
    print("Generated Plan:")
    print(json.dumps(plan, indent=2))
    
    ex = Executor(output_dir=os.path.dirname(__file__), headless=False)
    result = ex.execute_plan(plan)
    print("\nExecution Result:")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
