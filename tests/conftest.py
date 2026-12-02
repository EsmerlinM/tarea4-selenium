import os
import time
import uuid
from pathlib import Path

import pytest
import pytest_html
from selenium import webdriver

from pages import App

SHOTS = Path(__file__).parent / "reports" / "screenshots"


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1366,900")
    if os.getenv("HEADLESS") == "1":
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
    d = webdriver.Chrome(options=options)
    yield d
    d.quit()


@pytest.fixture
def app(driver):
    return App(driver)


@pytest.fixture
def logged(app):
    app.login()
    app.wait_url("/tools")
    return app


@pytest.fixture
def nombre(app):
    """Nombre único; al terminar borra lo que la prueba haya creado."""
    value = "Prueba " + uuid.uuid4().hex[:8]
    yield value
    app.cleanup(value)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    d = item.funcargs.get("driver")
    if report.when != "call" or d is None:
        return
    time.sleep(0.5)
    SHOTS.mkdir(parents=True, exist_ok=True)
    d.save_screenshot(str(SHOTS / f"{item.name}.png"))
    extras = getattr(report, "extras", [])
    extras.append(pytest_html.extras.png(d.get_screenshot_as_base64(), item.name))
    report.extras = extras
