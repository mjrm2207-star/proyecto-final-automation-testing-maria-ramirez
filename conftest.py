import base64
import logging
import re
from datetime import datetime
from pathlib import Path

import pytest
import pytest_html
from selenium import webdriver
from selenium.common.exceptions import WebDriverException


logger = logging.getLogger(__name__)


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Ejecutar Chrome sin ventana")


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")

    # Cada caso de UI abre su propio navegador para empezar con el carrito vacío.
    logger.info("Abrir Chrome")
    browser = webdriver.Chrome(options=options)
    try:
        browser.set_page_load_timeout(25)
        yield browser
    finally:
        browser.quit()
        logger.info("Cerrar Chrome")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if not report.failed or report.when not in {"setup", "call"}:
        return

    browser = item.funcargs.get("driver")
    if browser is None:
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    test_name = re.sub(r"[^a-zA-Z0-9_-]+", "_", item.name)
    folder = item.config.rootpath / "reports" / "capturas"
    path = Path(folder) / f"{test_name}_{timestamp}.png"

    try:
        screenshot = browser.get_screenshot_as_png()
        folder.mkdir(parents=True, exist_ok=True)
        path.write_bytes(screenshot)
    except (WebDriverException, OSError):
        logger.exception("No se pudo guardar la captura de %s", item.name)
        return

    logger.info("Captura guardada en %s", path)
    encoded = base64.b64encode(screenshot).decode("ascii")
    report.extras = [
        *getattr(report, "extras", []),
        pytest_html.extras.png(encoded, name="Captura del fallo"),
    ]
