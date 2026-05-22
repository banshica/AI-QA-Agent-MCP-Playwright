import os
import json
from typing import Dict, Any
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


class Planner:
    """Converts natural language test requests into JSON execution plans."""

    def __init__(self, system_prompt_path: str = None):
        self.system_prompt = None

    def plan(self, natural_language: str) -> Dict[str, Any]:
        """Produce a JSON execution plan from natural language."""
        nl = natural_language.lower()
        steps = []

        if "login" in nl:
            steps.append({"action": "open_page", "value": "https://opensource-demo.orangehrmlive.com/"})
            steps.append({"action": "fill", "selector": "input[placeholder=\"Username\"]", "value": "Admin"})
            steps.append({"action": "fill", "selector": "input[placeholder=\"Password\"]", "value": "admin123"})
            steps.append({"action": "click", "selector": "button.orangehrm-login-button"})

        if "search" in nl and "employee" in nl:
            steps.append({"action": "click", "selector": "#menu_pim_viewPimModule"})
            steps.append({"action": "click", "selector": "#menu_pim_viewEmployeeList"})
            steps.append({"action": "fill", "selector": "input#empsearch_employee_name_empName", "value": "Linda"})
            steps.append({"action": "click", "selector": "input#searchBtn"})

        if "create" in nl and "employee" in nl:
            steps.append({"action": "click", "selector": "#menu_pim_viewPimModule"})
            steps.append({"action": "click", "selector": "#menu_pim_addEmployee"})
            steps.append({"action": "fill", "selector": "input#firstName", "value": "Auto"})
            steps.append({"action": "fill", "selector": "input#lastName", "value": "Created"})
            steps.append({"action": "click", "selector": "input#btnSave"})

        if not steps:
            steps.append({"action": "open_page", "value": "https://opensource-demo.orangehrmlive.com/"})

        return {"steps": steps}


if __name__ == "__main__":
    p = Planner()
    print(json.dumps(p.plan("Login and search employee"), indent=2))