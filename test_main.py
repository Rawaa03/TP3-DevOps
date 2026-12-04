"""Tests unitaires de l'API FastAPI."""

import pytest
from fastapi.testclient import TestClient

import main

client = TestClient(main.app)


@pytest.fixture(autouse=True)
def reinitialiser_items_db(monkeypatch):
    """Réinitialise les données en mémoire avant chaque test."""
    monkeypatch.setattr(
        main,
        "items_db",
        {
            1: {"name": "item1", "value": 10.0},
            2: {"name": "item2", "value": 20.0},
        },
    )


def test_accueil():
    """Vérifie la route d'accueil."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "it works!"}


def test_addition():
    """Vérifie l'addition de deux nombres."""
    response = client.get("/addition?a=10&b=5")
    assert response.status_code == 200
    assert response.json() == {"result": 15.0}


def test_soustraction():
    """Vérifie la soustraction."""
    response = client.get("/soustraction?a=10&b=4")
    assert response.status_code == 200
    assert response.json() == {"resultat": 6.0}


def test_soustraction_zero():
    """Vérifie la soustraction avec zéro."""
    response = client.get("/soustraction?a=0&b=0")
    assert response.status_code == 200
    assert response.json() == {"resultat": 0.0}


def test_soustraction_negative():
    """Vérifie une soustraction avec un résultat négatif."""
    response = client.get("/soustraction?a=2&b=5")
    assert response.status_code == 200
    assert response.json() == {"resultat": -3.0}


def test_soustraction_invalide():
    """Vérifie le rejet des paramètres non numériques."""
    response = client.get("/soustraction?a=abc&b=4")
    assert response.status_code == 422


def test_salutation():
    """Vérifie la route de salutation."""
    response = client.get("/greeting?name=Rawaa")
    assert response.status_code == 200
    assert response.json()["message"] == "Hello, Rawaa"


def test_multiplication():
    """Vérifie la multiplication."""
    response = client.post("/multiply", json={"a": 5, "b": 4})
    assert response.status_code == 200
    assert response.json()["result"] == 20.0


def test_division():
    """Vérifie la division."""
    response = client.post("/divide", json={"a": 10, "b": 2})
    assert response.status_code == 200
    assert response.json()["result"] == 5.0


def test_division_par_zero():
    """Vérifie le rejet d'une division par zéro."""
    response = client.post("/divide", json={"a": 10, "b": 0})
    assert response.status_code == 400


def test_cle_api_invalide():
    """Vérifie le refus d'une clé API incorrecte."""
    response = client.get("/secure", headers={"api-key": "incorrecte"})
    assert response.status_code == 401


def test_cle_api_valide():
    """Vérifie l'acceptation de la clé API de démonstration."""
    response = client.get("/secure", headers={"api-key": "mysecretkey"})
    assert response.status_code == 200


def test_suppression_element():
    """Vérifie la suppression d'un élément."""
    response = client.delete("/remove/1")
    assert response.status_code == 200
    assert response.json() == {"message": "Item 1 removed"}


def test_mise_a_jour_element():
    """Vérifie la mise à jour d'un élément existant."""
    response = client.put(
        "/update/1",
        json={"name": "nouvel_item", "value": 99.9},
    )
    assert response.status_code == 200
    assert response.json()["item"] == {
        "name": "nouvel_item",
        "value": 99.9,
    }


def test_mise_a_jour_element_absent():
    """Vérifie la réponse 404 pour un élément inexistant."""
    response = client.put(
        "/update/999",
        json={"name": "inconnu", "value": 0},
    )
    assert response.status_code == 404