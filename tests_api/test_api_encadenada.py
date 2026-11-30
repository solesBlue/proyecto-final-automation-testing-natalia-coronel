
import logging
import requests


def test_api_encadenada():
    base_url = "https://jsonplaceholder.typicode.com"

    # Paso 1: Consulto post existente
    respuesta_get = requests.get(
        f"{base_url}/posts/1",
        timeout=10
    )

    assert respuesta_get.status_code == 200

    post = respuesta_get.json()
    post_id = post["id"]

    logging.info("GET exitoso. ID del post obtenido: %s", post_id)

    # Paso 2: Creo un comentario asociado al post
    comentario = {
        "postId": post_id,
        "name": "Prueba de automatizacion",
        "email": "qa@example.com",
        "body": "Comentario creado mediante una prueba API encadenada"
    }

    respuesta_post = requests.post(
        f"{base_url}/comments",
        json=comentario,
        timeout=10
    )

    assert respuesta_post.status_code == 201

    comentario_creado = respuesta_post.json()

    assert comentario_creado["postId"] == post_id
    assert comentario_creado["body"] == comentario["body"]
    assert "id" in comentario_creado

    logging.info(
        "POST exitoso. Comentario simulado asociado al post %s",
        post_id
    )

    # Paso 3: Consulto comentarios del mismo post
    respuesta_comentarios = requests.get(
        f"{base_url}/posts/{post_id}/comments",
        timeout=10
    )

    assert respuesta_comentarios.status_code == 200

    comentarios = respuesta_comentarios.json()

    assert isinstance(comentarios, list)
    assert len(comentarios) > 0
    assert all(item["postId"] == post_id for item in comentarios)

    logging.info(
        "GET de comentarios exitoso. Se encontraron %s comentarios del post %s",
        len(comentarios),
        post_id
    )
