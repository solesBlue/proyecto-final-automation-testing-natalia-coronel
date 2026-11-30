import requests
import logging

def test_get_post():
    url = "https://jsonplaceholder.typicode.com/posts/1"

    logging.info("Iniciando solicitud GET: %s", url)

    # Realiza la solicitud GET
    r = requests.get(url, timeout=10)

    logging.info("Código de respuesta GET: %s", r.status_code)

    # Valida el código de respuesta
    assert r.status_code == 200

    # Converti la respuesta a JSON
    data = r.json()

    # Valida la estructura y el contenido
    assert data["id"] == 1
    assert "title" in data
    assert "body" in data
    assert "userId" in data

    logging.info("Validación GET completada correctamente")