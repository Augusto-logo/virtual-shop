# Virtual Shop API

Projeto de estudos para praticar Python com:

- FastAPI para endpoints REST
- Django ORM para models, migrations e interação com banco
- PostgreSQL como banco de dados (infra via Docker será configurada por você)
- UV para gerenciamento de ambiente e dependências

## Stack

- Python 3.12
- FastAPI
- Django
- PostgreSQL driver: `psycopg[binary]`
- Ruff (lint + format)
- Mypy (tipagem estática)
- Pytest
- Pre-commit

## Estrutura do Projeto

```text
virtual_shop/
 app/
  api/
   v1/
    routes/
  core/
  main.py
 apps/
  shop/
 django_project/
 docs/
 tests/
 manage.py
 pyproject.toml
```

## Pré-requisitos

- Python 3.12+
- UV instalado

Instalação do UV (Windows, PowerShell):

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Instalação do Projeto

Criar a venv com UV:

```powershell
uv venv
```

Ativar a venv (Windows PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Instalar dependências:

```powershell
uv sync
```

Instalar hooks de qualidade:

```powershell
uv run pre-commit install
```

## Variáveis de Ambiente

Copie `.env.example` para `.env` e ajuste quando necessário.

```powershell
Copy-Item .env.example .env
```

## Rodando a API

```powershell
uv run uvicorn app.main:app --reload
```

Endpoints de documentação:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
- OpenAPI JSON: `http://127.0.0.1:8000/openapi.json`

## Migrations com Django

Por enquanto você pediu para ignorar detalhes da infraestrutura do banco. Assim que o Postgres no Docker estiver pronto:

```powershell
uv run python manage.py makemigrations
uv run python manage.py migrate
```

## Qualidade de Código

Lint:

```powershell
uv run ruff check .
```

Format:

```powershell
uv run ruff format .
```

Type check:

```powershell
uv run mypy .
```

Testes:

```powershell
uv run pytest
```

## Documentação Funcional

Os documentos de produto e arquitetura estão em `docs/`:

- `docs/contexto-produto.md`
- `docs/regras-de-negocio.md`
- `docs/features-roadmap.md`
- `docs/arquitetura-api.md`

## Próximos Passos Recomendados

1. Implementar schemas Pydantic para requests/responses.
2. Implementar camada de serviços para regras de negócio.
3. Ligar endpoints ao Django ORM.
4. Escrever testes de integração para o fluxo de carrinho e checkout.
