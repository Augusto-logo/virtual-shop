# Arquitetura da API

## Principio Geral

Separar claramente responsabilidades:

- FastAPI: camada HTTP (roteamento, validacao de entrada, resposta, status code)
- Services: regras de negocio
- Repositories/ORM: acesso ao banco via Django ORM

## Organizacao Sugerida

```text
app/
  api/
    v1/
      routes/
      schemas/
  core/
    config.py
    django_setup.py
  services/
  repositories/
apps/
  shop/
    models.py
```

## Convencoes REST

- Prefixo versionado: `/api/v1`
- Recursos no plural: `/products`, `/carts`, `/orders`
- Metodos:
  - GET para leitura
  - POST para criacao
  - PATCH para atualizacao parcial
  - DELETE para remocao

## Status Codes Recomendados

- 200 OK
- 201 Created
- 204 No Content
- 400 Bad Request
- 401 Unauthorized
- 403 Forbidden
- 404 Not Found
- 409 Conflict
- 422 Unprocessable Entity

## Documentacao da API

FastAPI ja expone OpenAPI por padrao:

- `/docs` (Swagger UI)
- `/redoc` (ReDoc)
- `/openapi.json` (especificacao)

## Observacao Sobre Outro Prompt

Quando voce enviar a resposta do outro prompt, integramos as ideias sem quebrar este plano:

1. Revisamos conflitos entre regras.
2. Ajustamos o roadmap.
3. Marcamos o que entra em v1 e o que fica para v2.
