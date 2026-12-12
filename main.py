from fastapi import FastAPI, status
from pydantic import BaseModel

# Metadados exibidos no topo do Swagger (/docs)
app = FastAPI(
    title="API da aula",
    summary="API desenvolvida na disciplina de Construção de APIs para IA",
    version="0.1",
    contact={
        "name": "Rogério Rodrigues Carvalho",
        "url": "https://github.com/rogerior/",
        "email": "rogerior@ufg.br",
    },
    license_info={
        "name": "Apache 2.0",
        "url": "https://www.apache.org/licenses/LICENSE-2.0.html",
    },
)


@app.get("/teste")
def teste():
    return {"mensagem": "Olá, mundo"}


# Formato dos dados recebidos no corpo da requisição (usado no formato 3)
class Numeros(BaseModel):
    numero1: int
    numero2: int


# Formato da resposta: informa (e valida) o tipo do dado retornado pelos endpoints
class Resultado(BaseModel):
    resultado: int


# Soma - Formato 1
# http://localhost:8000/soma/v1/4/3
@app.post("/soma/v1/{numero1}/{numero2}",
          response_model=Resultado,
          summary="Soma de dois números",
          description="Esta rota realiza a soma de dois números inteiros passados como parâmetros na URL.",
          tags=["Operações Matemáticas", "v1"],
          status_code=status.HTTP_200_OK)
def soma(numero1: int, numero2: int):
    total = numero1 + numero2
    return {"resultado": total}


# Soma - Formato 2
# http://localhost:8000/soma/v2?numero1=4&numero2=3
@app.post("/soma/v2", tags=["Operações Matemáticas", "v1"], status_code=status.HTTP_200_OK)
def soma_formato2(numero1: int, numero2: int) -> Resultado:
    total = numero1 + numero2
    return {"resultado": total}


# Soma - Formato 3
@app.post("/soma/v3", response_model=Resultado, tags=["Operações Matemáticas"], status_code=status.HTTP_200_OK)
def soma_formato3(numeros: Numeros):
    total = numeros.numero1 + numeros.numero2
    return {"resultado": total}
