
import pytest
import pytest_html
import pathlib
import base64
import logging

from datetime import datetime
from selenium import webdriver
from pathlib import Path

ruta_captura = pathlib.Path("reportes/capturas")
ruta_captura.mkdir(parents=True, exist_ok=True)


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when == "call" and reporte.failed:
        driver = item.funcargs.get("driver")

        if driver:
            fecha_hora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            nombre_test = item.name
            nombre_archivo = f"{nombre_test}_{fecha_hora}.png"
            ruta_archivo = ruta_captura / nombre_archivo

            # Guardar la captura de pantalla en la ruta especificada
            driver.save_screenshot(str(ruta_archivo))

            # Incorporar captura al reporte
            imagen_base64 = base64.b64encode(
                ruta_archivo.read_bytes()
            ).decode("utf-8")

            extras = getattr(reporte, "extras", [])
            extras.append(
                pytest_html.extras.png(imagen_base64, name="Captura del fallo")
            )
            reporte.extras = extras

@pytest.fixture(autouse=True)
def registrar_ejecucion(request):
    logging.info("INICIO del test: %s", request.node.name)

    yield

    logging.info("FIN del test: %s", request.node.name)