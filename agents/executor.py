import os
import json
import time
from typing import Dict, Any
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

from mcp_server.browser_tools import BrowserTools
from utils.logger import get_logger

LOG = get_logger("executor")


class Executor:
    def __init__(self, output_dir: str = None, headless: bool = True):
        self.output_dir = Path(output_dir or os.getcwd())
        (self.output_dir / "screenshots").mkdir(parents=True, exist_ok=True)
        (self.output_dir / "reports").mkdir(parents=True, exist_ok=True)
        self.browser = BrowserTools(headless=headless)

    def execute_plan(self, plan: Dict[str, Any]) -> Dict[str, Any]:
        result = {"steps": [], "status": "passed", "errors": []}
        try:
            self.browser.launch()
            for idx, step in enumerate(plan.get("steps", [])):
                action = step.get("action")
                try:
                    LOG.info(f"Executing step {idx+1}: {action}")
                    self._execute_step(step)
                    result["steps"].append({"step": step, "status": "passed"})
                except Exception as e:
                    LOG.exception(f"Step {idx+1} failed")
                    result["steps"].append({"step": step, "status": "failed", "error": str(e)})
                    result["status"] = "failed"
                    result["errors"].append({"step": step, "error": str(e)})
                    break
        finally:
            try:
                self.browser.close()
            except:
                pass

        report_path = self.output_dir / "reports" / f"report_{int(time.time())}.html"
        with open(report_path, "w") as f:
            f.write(self._render_report(result))

        return result

    def _execute_step(self, step: Dict[str, Any]):
        action = step.get("action")
        if action == "open_page":
            self.browser.open_page(step.get("value"))
        elif action == "click":
            self.browser.click(step.get("selector"))
        elif action == "fill":
            self.browser.fill(step.get("selector"), step.get("value"))
        elif action == "take_screenshot":
            self.browser.take_screenshot(step.get("path"))
        elif action == "extract_dom":
            return self.browser.extract_dom()
        elif action == "wait":
            self.browser.wait(step.get("timeout", 1))
        elif action == "navigate":
            self.browser.navigate(step.get("value"))
        elif action == "get_text":
            return self.browser.get_text(step.get("selector"))
        elif action == "close_browser":
            self.browser.close()

    def _render_report(self, result: Dict[str, Any]) -> str:
        return "<html><body><h1>QA Execution Report</h1></body></html>"
