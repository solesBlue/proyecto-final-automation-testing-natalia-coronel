import pytest
import logging

@pytest.fixture(autouse=True)
def registrar_ejecucion(request):
    logging.info("INICIO del test: %s", request.node.name)

    yield

    logging.info("FIN del test: %s", request.node.name)