# T4_API

API de exemplo em FastAPI, feita na aula 2 da disciplina de Construção de APIs para IA. Tem rotas de operações matemáticas e uma rota que gera histórias com IA usando a [Groq](https://groq.com/).

## Pré-requisitos

* Python 3.14 ou superior
* [uv](https://docs.astral.sh/uv/getting-started/installation/), o gerenciador de pacotes e ambientes Python
* Uma chave de API da Groq, criada gratuitamente em https://console.groq.com/keys

## 1. Baixar o projeto

```bash
git clone https://github.com/shagefialho-ux/T4_API.git
cd T4_API
```

## 2. Instalar as bibliotecas

```bash
uv sync
```

O comando cria o ambiente virtual `.venv` e instala as dependências do `pyproject.toml`, nas versões travadas no `uv.lock`.

## 3. Criar o arquivo .env

Copie o modelo `.env.example` para `.env`:

```bash
# Linux e macOS
cp .env.example .env

# Windows (PowerShell)
Copy-Item .env.example .env
```

Abra o `.env` e preencha as duas variáveis:

```env
GROQ_API_KEY=sua_chave_da_groq
API_TOKEN=um_token_de_sua_escolha
```

| Variável | Para que serve |
| --- | --- |
| `GROQ_API_KEY` | Chave usada para chamar a Groq na rota de gerar história. |
| `API_TOKEN` | Token que o cliente envia para acessar a API. Se a linha não existir no `.env`, o código usa `123`. |

O `.env` está no `.gitignore` e nunca deve entrar em commit.

## 4. Executar a aplicação

```bash
uv run fastapi dev main.py
```

A API sobe em modo de desenvolvimento, com recarga automática ao salvar o código, em http://127.0.0.1:8000.

## 5. Testar

A documentação interativa (Swagger) fica em http://127.0.0.1:8000/docs e a versão ReDoc em http://127.0.0.1:8000/redoc.

Todas as rotas exigem o parâmetro de consulta `api_token`, com o mesmo valor de `API_TOKEN` no `.env`. Sem o parâmetro a API responde 422; com valor errado, 401. Nos exemplos, troque `SEU_TOKEN` pelo seu valor.

Soma:

```bash
curl -X POST "http://127.0.0.1:8000/soma/v2?numero1=3&numero2=4&api_token=SEU_TOKEN"
```

```json
{"resultado": 7.0}
```

Operação matemática genérica:

```bash
curl -X POST "http://127.0.0.1:8000/operacao_matematica/v1?operacao=multiplicacao&api_token=SEU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"numero1": 6, "numero2": 7}'
```

```json
{"resultado": 42.0}
```

Gerar história:

```bash
curl -X POST "http://127.0.0.1:8000/gerar_historia/v1?api_token=SEU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"tema": "um robô que aprende a cozinhar"}'
```

```json
{"historia": "Era uma vez um robô..."}
```

A história é gerada pelo modelo `openai/gpt-oss-20b` na Groq. O texto muda a cada chamada e a resposta pode levar alguns segundos.

## Rotas

| Método | Rota | Entrada | O que faz |
| --- | --- | --- | --- |
| GET | `/teste` | nenhuma | Devolve "Hello World"; serve para conferir se a API está no ar. |
| POST | `/soma/v1/{numero1}/{numero2}` | números no caminho | Soma dois inteiros. Marcada como obsoleta (`deprecated`). |
| POST | `/soma/v2` | `numero1` e `numero2` na query | Soma dois inteiros. |
| POST | `/soma/v3` | JSON `{"numero1": 1, "numero2": 2}` | Soma dois inteiros. |
| POST | `/divisao/v1` | JSON `{"numero1": 1, "numero2": 2}` | Divide o primeiro pelo segundo. Divisão por zero devolve 400. |
| POST | `/operacao_matematica/v1` | JSON com os números e `operacao` na query | Faz `soma`, `subtracao`, `multiplicacao` ou `divisao`. |
| POST | `/gerar_historia/v1` | JSON `{"tema": "..."}` | Gera uma história sobre o tema com a Groq. |

## Verificar e formatar o código

O projeto usa o [Ruff](https://docs.astral.sh/ruff/). Antes de cada commit, execute:

```bash
uv run ruff check .    # aponta problemas no código
uv run ruff format .   # formata os arquivos
```

Para o Ruff corrigir sozinho o que for possível, use `uv run ruff check --fix .`.

## Arquivos do projeto

| Arquivo | Conteúdo |
| --- | --- |
| `main.py` | A aplicação: modelos, autenticação, logs e rotas. |
| `pyproject.toml` | Nome do projeto, versão do Python e dependências. |
| `uv.lock` | Versões exatas das dependências; é gerado pelo uv e não deve ser editado à mão. |
| `.env.example` | Modelo das variáveis de ambiente, sem valores. |
| `.gitignore` | O que o Git não deve rastrear: `.venv`, `__pycache__/` e `.env`. |
