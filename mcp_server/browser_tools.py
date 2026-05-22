import os
from pathlib import Path
from typing import Optional

from playwright.sync_api import sync_playwright, Page, Browser, BrowserContext


class BrowserTools:
    """MCP-style tool wrapper around Playwright sync API."""

    def __init__(self, headless: bool = True):
        self.headless = headless
        self._play = None
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None

    def launch(self):
        self._play = sync_playwright().start()
        self.browser = self._play.chromium.launch(headless=self.headless)
        self.context = self.browser.new_context(record_video_dir=str(Path.cwd() / "reports"))
        self.page = self.context.new_page()

    def open_page(self, url: str, timeout: int = 30000):
        if not self.page:
            raise RuntimeError("Browser not launched")
        self.page.goto(url, timeout=timeout, wait_until="networkidle")

    def click(self, selector: str, timeout: int = 10000):
        if not self.page:
            raise RuntimeError("Browser not launched")
        self.page.wait_for_selector(selector, timeout=timeout)
        self.page.click(selector, timeout=timeout)

    def fill(self, selector: str, text: str, timeout: int = 10000):
        if not self.page:
            raise RuntimeError("Browser not launched")
        self.page.wait_for_selector(selector, timeout=timeout)
        self.page.fill(selector, text, timeout=timeout)

    def take_screenshot(self, path: str):
        if not self.page:
            raise RuntimeError("Browser not launched")
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        self.page.screenshot(path=path, full_page=True)

    def extract_dom(self) -> str:
        if not self.page:
            raise RuntimeError("Browser not launched")
        return self.page.content()

    def wait(self, seconds: float = 1.0):
        if not self.page:
            raise RuntimeError("Browser not launched")
        self.page.wait_for_timeout(int(seconds * 1000))

    def navigate(self, url: str):
        self.open_page(url)

    def get_text(self, selector: str) -> str:
        if not self.page:
            raise RuntimeError("Browser not launched")
        return self.page.text_content(selector)

    def close(self):
        try:
            if self.context:
                self.context.close()
        finally:
            if self.browser:
                self.browser.close()
            if self._play:
                self._play.stop()