from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI();


@app.get("/teste")
def teste():
    return {"mensagem": "Olá, mundo"}


# Formato 1: número 1 e 2 no caminho da URL (GET /soma/1/2)
@app.get("/soma/{numero1}/{numero2}")
def soma(numero1: int, numero2: int):
    total = numero1 + numero2
    return {"resultado": total}


# Formato 2: número 1 e 2 como parâmetros de query (depois do ? na URL)
@app.post("/soma_formato2")
def soma_formato2(numero1: int, numero2: int):
    total = numero1 + numero2
    return {"resultado": total}


# Formato 3: número 1 e 2 no corpo da requisição, validados por um modelo Pydantic
class Numeros(BaseModel):
    numero1: int
    numero2: int


@app.post("/soma_formato3")
def soma_formato3(numeros: Numeros):
    total = numeros.numero1 + numeros.numero2
    return {"resultado": total}
