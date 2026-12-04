"""Module principal de l'API de calculatrice."""

import socket

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI(telemetry={"tracing": False, "metrics": False, "logs": False})


@app.get("/")
def read_root():
    """Retourne un message de bienvenue."""
    return {"message": "it works!"}


@app.get("/addition")
def addition(a: float, b: float):
    """Additionne deux nombres."""
    return {"result": a + b}


def home():
    """Retourne un message pour la page d'accueil."""
    return {"message": "it works!"}


@app.get("/greeting")
def greeting(name: str):
    """Retourne une salutation avec les informations du serveur."""
    hostname = socket.gethostname()
    ip = "Unavailable"
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:
        sock.connect(("8.8.8.8", 80))
        ip = sock.getsockname()[0]
    except OSError:
        pass
    finally:
        sock.close()

    return {
        "message": f"Hello, {name}",
        "developer": "Dev2",
        "hostname": hostname,
        "IP": ip,
    }


class Numbers(BaseModel):
    """Modèle pour la multiplication."""

    a: float
    b: float


@app.post("/multiply")
def multiply(numbers: Numbers):
    """Multiplie deux nombres."""
    return {"result": numbers.a * numbers.b, "developper": "Dev1"}


class DivideRequest(BaseModel):
    """Modèle pour la division."""

    a: float
    b: float


@app.post("/divide")
def divide(payload: DivideRequest):
    """Divise deux nombres avec gestion de la division par zéro."""
    if payload.b == 0:
        raise HTTPException(
            status_code=400,
            detail="Division by zero is not allowed",
        )
    return {"result": payload.a / payload.b}


@app.delete("/remove/{id}")
def remove_item(id: int):  # pylint: disable=redefined-builtin
    """Supprime un élément par son ID."""
    return {"message": f"Item {id} removed"}


class UpdateRequest(BaseModel):
    """Modèle pour la mise à jour."""

    name: str
    value: float


items_db: dict[int, dict] = {
    1: {"name": "item1", "value": 10.0},
    2: {"name": "item2", "value": 20.0},
}


@app.put("/update/{id}")
def update_item(id: int, payload: UpdateRequest):  # pylint: disable=redefined-builtin
    """Met à jour un élément existant."""
    if id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")

    items_db[id] = {"name": payload.name, "value": payload.value}
    return {"id": id, "item": items_db[id]}


@app.get("/soustraction")
def soustraction(a: float, b: float):
    """Soustrait b de a."""
    return {"resultat": a - b}


@app.get("/secure")
async def secure_endpoint(api_key: str = Header(...)):
    """Endpoint de démonstration nécessitant une clé API."""
    if api_key != "mysecretkey":
        raise HTTPException(status_code=401, detail="Unauthorized")
    return {"message": "Welcome to the secure endpoint!"}
