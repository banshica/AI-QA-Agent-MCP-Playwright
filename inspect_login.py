from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto('https://opensource-demo.orangehrmlive.com/', timeout=60000, wait_until='networkidle')
    page.wait_for_timeout(5000)
    print('Title:', page.title())
    print('URL:', page.url)
    selectors = [
        'input#txtUsername',
        'input[name="txtUsername"]',
        '#txtUsername',
        'input#txtPassword',
        'input[name="txtPassword"]',
        '#txtPassword',
        'input[placeholder="Username"]',
        'input[placeholder="Password"]',
    ]
    for sel in selectors:
        elem = page.query_selector(sel)
        print(sel, 'exists', elem is not None, 'visible', elem.is_visible() if elem else 'N/A')
    print('\nHTML snippet:')
    print(page.content()[:2000])
    browser.close()
