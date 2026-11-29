import requests

def test_create_post():
    url = "https://jsonplaceholder.typicode.com/posts"

    # Datos que se que envian a la API
    payload = {
        "title": "Prueba de automatizacion",
        "body": "Publicacion creada con Python y Requests",
        "userId": 1
    }

    # Realizo la solicitud POST
    r = requests.post(url, json=payload, timeout=10)

    # Valido que el recurso fue creado
    assert r.status_code == 201

    # Converto la respuesta a JSON
    data = r.json()

    # Valido los datos devueltos
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]

    # Verific que la API asignó un identificador
    assert "id" in data
