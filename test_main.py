"""Tests unitaires pour l'API de calculatrice."""
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_root():
    """Vérifie l'endpoint racine."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "it works!"}


def test_addition():
    """Vérifie l'endpoint d'addition."""
    response = client.get("/addition?a=10&b=5")
    assert response.status_code == 200
    assert response.json() == {"result": 15.0}


def test_soustraction():
    """Vérifie l'endpoint de soustraction."""
    response = client.get("/soustraction?a=10&b=4")
    assert response.status_code == 200
    assert response.json() == {"resultat": 6.0}


def test_soustraction_zero():
    """Vérifie la soustraction avec zéro."""
    response = client.get("/soustraction?a=0&b=0")
    assert response.status_code == 200
    assert response.json() == {"resultat": 0.0}


def test_soustraction_negative():
    """Vérifie la soustraction avec un résultat négatif."""
    response = client.get("/soustraction?a=2&b=5")
    assert response.status_code == 200
    assert response.json() == {"resultat": -3.0}


def test_soustraction_invalide():
    """Vérifie le rejet des paramètres non numériques."""
    response = client.get("/soustraction?a=abc&b=4")
    assert response.status_code == 422


def test_greeting():
    """Vérifie l'endpoint de salutation."""
    response = client.get("/greeting?name=Rawaa")
    assert response.status_code == 200
    data = response.json()
    assert "Hello, Rawaa" in data["message"]


def test_multiply():
    """Vérifie l'endpoint de multiplication."""
    payload = {"a": 5, "b": 4}
    response = client.post("/multiply", json=payload)
    assert response.status_code == 200
    assert response.json() == {"result": 20.0, "developper": "Dev1"}


def test_divide():
    """Vérifie l'endpoint de division."""
    payload = {"a": 10, "b": 2}
    response = client.post("/divide", json=payload)
    assert response.status_code == 200
    assert response.json() == {"result": 5.0}


def test_divide_by_zero():
    """Vérifie la gestion de la division par zéro."""
    payload = {"a": 10, "b": 0}
    response = client.post("/divide", json=payload)
    assert response.status_code == 400
    assert response.json() == {"detail": "Division by zero is not allowed"}


def test_remove_item():
    """Vérifie la suppression d'un élément."""
    response = client.delete("/remove/1")
    assert response.status_code == 200
    assert response.json() == {"message": "Item 1 removed"}


def test_update_item_success():
    """Vérifie la mise à jour réussie d'un élément."""
    payload = {"name": "nouvel_item", "value": 99.9}
    response = client.put("/update/1", json=payload)
    assert response.status_code == 200
    assert response.json()["item"]["name"] == "nouvel_item"


def test_update_item_not_found():
    """Vérifie le cas où l'élément à mettre à jour n'existe pas."""
    payload = {"name": "item_inconnu", "value": 0}
    response = client.put("/update/999", json=payload)
    assert response.status_code == 404
    assert response.json() == {"detail": "Item not found"}
