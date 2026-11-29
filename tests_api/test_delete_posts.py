import requests

def test_delete_post():
    url = "https://jsonplaceholder.typicode.com/posts/1"

    # Realiza la solicitud DELETE
    r = requests.delete(url, timeout=10)

    # Valida que la solicitud fue exitosa
    assert r.status_code == 200

    # Valida que la respuesta no contiene datos
    data = r.json()
    assert data == {}
