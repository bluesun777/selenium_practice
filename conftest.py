import pytest
import os

import os
import pytest

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call":
        driver = item.funcargs.get("driver")
        if driver:
            screenshot_dir = os.path.join(os.getcwd(), "screenshots")
            os.makedirs(screenshot_dir, exist_ok=True)
            screenshot_path = os.path.join(screenshot_dir, f"{item.name}.png")
            driver.save_screenshot(screenshot_path)

    
            if item.config.pluginmanager.hasplugin("html"):
                extra = getattr(rep, "extra", [])
                from pytest_html import extras
                extra.append(extras.png(screenshot_path))
                rep.extra = extra
