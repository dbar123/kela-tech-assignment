import os
import json
import pathlib
import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def config():
    """Load test configuration once per session."""
    cfg_path = pathlib.Path(os.getenv("CONFIG_FILE", "config.json"))
    data = json.loads(cfg_path.read_text(encoding="utf-8"))
    return data

@pytest.fixture(scope="session")
def browser():
    """Launch Chromium (Chrome-like). HEADLESS=0 to see the browser."""
    with sync_playwright() as p:
        headless = os.getenv("HEADLESS", "1") != "0"
        browser = p.chromium.launch(headless=headless)
        yield browser
        browser.close()

@pytest.fixture()
def page(browser):
    """Fresh page per test."""
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()

@pytest.fixture(autouse=True)
def cleanup_output(config):
    """Remove existing output file before each test."""
    out_path = pathlib.Path(config["output_file"])
    if out_path.exists():
        out_path.unlink()
