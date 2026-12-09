import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome",
                     help="chrome, firefox or edge")
    parser.addoption("--headless", action="store_true", default=False,
                     help="run without a visible browser window")


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser").lower()
    headless = request.config.getoption("--headless")

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        })
        if headless:
            options.add_argument("--headless=new")
        driver = webdriver.Chrome(options=options)
    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)
    elif browser == "edge":
        options = webdriver.EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
        driver = webdriver.Edge(options=options)
    else:
        raise ValueError(f"Unsupported browser: {browser}")

    if headless:
        driver.set_window_size(1920, 1080)

    yield driver
    driver.quit()

import re
from datetime import datetime
from pathlib import Path

import pytest_html

SCREENSHOT_DIR = Path(__file__).resolve().parent / "screenshots"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extras = getattr(report, "extras", [])

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver is not None:
            # 1. save a PNG file, as before
            SCREENSHOT_DIR.mkdir(exist_ok=True)
            safe_name = re.sub(r"[^A-Za-z0-9_-]", "_", item.name)
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            driver.save_screenshot(str(SCREENSHOT_DIR / f"{safe_name}_{stamp}.png"))

            # 2. also embed the image in the HTML report
            screenshot_b64 = driver.get_screenshot_as_base64()
            extras.append(pytest_html.extras.image(screenshot_b64))

    report.extras = extras


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    reports_dir = Path(__file__).resolve().parent / "reports"
    reports_dir.mkdir(exist_ok=True)
    workerinput = getattr(config, "workerinput", None)

    if workerinput is None:
        # main process (also a normal run without xdist)
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        config._run_stamp = stamp
        config.option.htmlpath = str(reports_dir / f"report_{stamp}.html")
        if not getattr(config.option, "numprocesses", None):
            config.option.log_file = str(reports_dir / f"test_{stamp}.log")
    else:
        # a worker process
        stamp = workerinput["run_stamp"]
        worker = workerinput["workerid"]
        config.option.log_file = str(reports_dir / f"test_{stamp}_{worker}.log")


def pytest_configure_node(node):
    # runs in the main process for each worker: hand them the shared stamp
    node.workerinput["run_stamp"] = node.config._run_stamp