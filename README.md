# AI QA Agent using MCP + Playwright + Python

A production-grade AI-driven QA automation framework that converts natural language testing requests into executable Playwright workflows using an MCP-style tool layer.

## Features

- **Natural Language → Execution Plans**: Convert plain English test requests into JSON execution steps
- **MCP Browser Tools**: Thin Playwright wrapper with standardized MCP-style interface
- **Playwright Integration**: Full browser automation with Chromium/Firefox/WebKit support
- **Execution Logging**: Detailed logs of each step execution
- **Screenshot Capture**: Automatic screenshots on failures
- **HTML Reporting**: Basic execution reports with status and errors
- **Video Recording**: Playwright records execution videos (when enabled)
- **Pytest Integration**: Full test integration with pytest
- **CI/CD Ready**: GitHub Actions workflow included

## Architecture

```
User Natural Language Request
        ↓
    Planner Agent
   (NL → JSON Plan)
        ↓
   Execution Plan
  {"steps": [...]}
        ↓
  Executor Agent
 (Execute steps)
        ↓
MCP Browser Tools
 (Playwright wrapper)
        ↓
   Playwright Browser
        ↓
   Execution Logs +
  Screenshots + Reports
```

## Project Structure

```
ai-qa-agent/
├── agents/
│   ├── __init__.py
│   ├── planner.py           # Convert NL → JSON plan
│   └── executor.py          # Execute plan steps
├── mcp_server/
│   ├── __init__.py
│   └── browser_tools.py     # Playwright MCP tools
├── prompts/
│   └── system_prompt.txt    # AI prompt template
├── utils/
│   ├── __init__.py
│   └── logger.py            # Logging utility
├── tests/
│   ├── __init__.py
│   ├── test_planner.py
│   └── test_executor.py
├── screenshots/             # Failure screenshots (auto-created)
├── reports/                 # Execution reports (auto-created)
├── app.py                   # Interactive CLI app
├── requirements.txt
├── .env
├── .env.example
├── pytest.ini
├── README.md
└── .github/workflows/ci.yml
```

## Quick Start

### 1. Install Dependencies

```powershell
python -m pip install -r requirements.txt
python -m playwright install
```

### 2. Configure Environment

```powershell
copy .env.example .env
# Optionally add OPENAI_API_KEY to .env for AI-based planning
```

### 3. Run Interactive App

```powershell
python app.py
# Enter: Login and search employee
```

### 4. Run Tests

```powershell
pytest -v
```

## Usage Examples

### Example 1: Simple Login

```python
from agents.planner import Planner
from agents.executor import Executor

planner = Planner()
plan = planner.plan("Login as admin")
print(plan)
# Output:
# {
#   "steps": [
#     {"action": "open_page", "value": "https://..."},
#     {"action": "fill", "selector": "...", "value": "Admin"},
#     ...
#   ]
# }

executor = Executor(headless=False)  # Set headless=False to see browser
result = executor.execute_plan(plan)
print(result["status"])  # "passed" or "failed"
```

### Example 2: Search Employee

```python
planner = Planner()
plan = planner.plan("Search for employee Linda")
executor = Executor()
result = executor.execute_plan(plan)
```

## MCP Browser Tools API

All tools are available through `BrowserTools` class:

```python
from mcp_server.browser_tools import BrowserTools

tools = BrowserTools(headless=False)  # Set to False to see the browser
tools.launch()
tools.open_page("https://example.com", timeout=30000)  # Enhanced with networkidle wait
tools.fill("input#username", "admin", timeout=10000)  # Auto-waits for selector
tools.click("button#login", timeout=10000)  # Auto-waits for selector
tools.take_screenshot("screenshot.png")
dom = tools.extract_dom()
text = tools.get_text("h1")
tools.wait(2)
tools.navigate("https://other.com")
tools.close()
```

### Available Actions

- `launch()` - Initialize browser with video recording enabled
- `open_page(url, timeout=30000)` - Navigate to URL with networkidle wait
- `click(selector, timeout=10000)` - Click element by CSS selector (auto-waits)
- `fill(selector, text, timeout=10000)` - Fill text input (auto-waits)
- `take_screenshot(path)` - Capture screenshot
- `extract_dom()` - Get page HTML content
- `wait(seconds)` - Wait/sleep
- `navigate(url)` - Navigate (alias for open_page)
- `get_text(selector)` - Extract text content
- `close()` - Close browser

## Planner Examples

### Input/Output Format

**Input:**
```
"Login and search employee"
```

**Output:**
```json
{
  "steps": [
    {"action": "open_page", "value": "https://opensource-demo.orangehrmlive.com/"},
    {"action": "fill", "selector": "input#txtUsername", "value": "Admin"},
    {"action": "fill", "selector": "input#txtPassword", "value": "admin123"},
    {"action": "click", "selector": "input#btnLogin"},
    {"action": "click", "selector": "#menu_pim_viewPimModule"},
    {"action": "click", "selector": "#menu_pim_viewEmployeeList"},
    {"action": "fill", "selector": "input#empsearch_employee_name_empName", "value": "Linda"},
    {"action": "click", "selector": "input#searchBtn"}
  ]
}
```

### Supported Test Types (Fallback Planner)

- `Login` - Automates OrangeHRM login
- `Search employee` - Searches for employees
- `Create employee` - Creates new employee record
- `Checkout` - Generic checkout flow (placeholder)

## Execution Reports

After running a plan, the executor generates:

1. **HTML Report** - `reports/report_<timestamp>.html`
2. **Screenshots** - `screenshots/failure_<step>_<timestamp>.png` (on failure)
3. **Logs** - Console output with detailed step-by-step logging

## Testing

```powershell
# Run all tests
pytest -v

# Run specific test file
pytest tests/test_planner.py -v

# Run specific test
pytest tests/test_planner.py::test_planner_fallback -v

# Run with coverage
pytest --cov=agents --cov=mcp_server
```

## CI/CD

GitHub Actions workflow runs tests on every push/PR to `main`.

See `.github/workflows/ci.yml` for configuration.

To enable locally:
```powershell
# Simulate GitHub Actions locally with act
act -j test
```

## Configuration

### Environment Variables

```
OPENAI_API_KEY=sk-...    # Optional: Enable AI-based planning
```

### Playwright Configuration

Edit `mcp_server/browser_tools.py` to change:
- `headless=True/False` - Run browser visibly (or pass as parameter to Executor)
- `record_video_dir` - Store execution videos
- Browser choice - Chromium, Firefox, WebKit

### Executor Configuration

```python
# Show browser during execution
executor = Executor(headless=False)

# Specify output directory for reports/screenshots
executor = Executor(output_dir="./custom_output", headless=False)
```

## Recent Improvements (Latest Update)

- **Enhanced Selector Waiting**: `click()` and `fill()` now automatically wait for selectors
- **Better Network Handling**: `open_page()` now waits for `networkidle` state
- **Configurable Timeouts**: All tools support customizable timeout parameters
- **Flexible Browser Control**: `Executor` now accepts `headless` parameter for interactive testing
- **Updated Selectors**: Improved OrangeHRM selector compatibility for better test reliability

## Future Enhancements

- [ ] AI-generated defect summaries
- [ ] Self-healing: automatic selector suggestions on failure
- [ ] Persistent memory store (SQLite) for previous failures
- [ ] Allure report integration
- [ ] Docker containerization
- [ ] Web UI for test execution and reporting
- [ ] Advanced retry and backoff strategies
- [ ] Mobile browser testing

## OrangeHRM Test Credentials

**Demo Site**: https://opensource-demo.orangehrmlive.com/

| Username | Password |
|----------|----------|
| Admin    | admin123 |

## Troubleshooting

### Playwright browsers not found
```powershell
python -m playwright install --with-deps
```

### Permission errors on Windows
- Run PowerShell as Administrator
- Check file permissions on workspace directory

### Import errors
```powershell
# Ensure packages installed
python -m pip install -r requirements.txt

# Verify Python path
python -c "import playwright; import pytest; import dotenv; print('OK')"
```

### Browser connection timeout
- Increase timeout in `browser_tools.py` (default 10s for click, 5s for fill)
- Adjust network settings
- Check website availability

## Architecture Notes

### Separation of Concerns

- **Planner**: Converts natural language to structured execution plans
- **Executor**: Maps actions to MCP tools and handles execution flow
- **Browser Tools**: Low-level Playwright wrapper with standardized interface
- **Logger**: Centralized logging across modules

### Resilience

- Executor captures screenshots on failure
- Detailed error messages with stack traces
- Graceful cleanup in finally blocks
- Directory creation with `mkdir -p` equivalent

### Extensibility

Add new MCP tools in `browser_tools.py`:
```python
def custom_action(self):
    """Add your custom tool here."""
    if not self.page:
        raise RuntimeError("Browser not launched")
    # your code
```

Then register in `executor._execute_step()`:
```python
elif action == "custom_action":
    self.browser.custom_action()
```

## Production Considerations

- Use `headless=True` for CI/CD environments
- Store credentials in `.env`, never commit to git
- Use video recording only when debugging (disk space)
- Implement retry logic for flaky tests
- Use Allure or other reporting tools for better visibility
- Add monitoring and alerting for failed test runs

## License

MIT

## Contributing

1. Fork repository
2. Create feature branch
3. Add tests
4. Submit PR

## Support

For issues or questions:
- Check existing GitHub issues
- Review troubleshooting section above
- Check Playwright documentation: https://playwright.dev/python/
