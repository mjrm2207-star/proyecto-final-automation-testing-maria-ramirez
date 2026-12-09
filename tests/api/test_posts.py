import logging

import pytest
import requests

from utils.test_data import load_json


BASE_URL = "https://jsonplaceholder.typicode.com"
logger = logging.getLogger(__name__)


@pytest.fixture
def call_api():
    with requests.Session() as session:
        def send(method, path, **kwargs):
            logger.info("%s %s", method, path)
            response = session.request(method, BASE_URL + path, timeout=15, **kwargs)
            logger.info("Estado HTTP: %s", response.status_code)
            return response

        yield send


def test_obtener_publicacion(call_api):
    response = call_api("GET", "/posts/1")

    assert response.status_code == 200
    post = response.json()
    assert post["id"] == 1
    assert post["userId"] == 1
    assert isinstance(post["title"], str) and post["title"].strip()
    assert isinstance(post["body"], str) and post["body"].strip()


def test_crear_publicacion(call_api):
    payload = load_json("post.json")
    response = call_api("POST", "/posts", json=payload)

    assert response.status_code == 201
    post = response.json()
    assert type(post["id"]) is int and post["id"] > 0
    assert {key: post[key] for key in payload} == payload


def test_eliminar_publicacion(call_api):
    response = call_api("DELETE", "/posts/1")

    assert response.status_code == 200
    assert response.json() == {}


def test_obtener_publicacion_inexistente(call_api):
    response = call_api("GET", "/posts/99999")

    assert response.status_code == 404
    assert response.json() == {}
