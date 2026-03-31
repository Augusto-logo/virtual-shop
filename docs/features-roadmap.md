# Roadmap de Features (Ordem de Implementacao)

## Fase 1 - Fundacao

1. Configurar estrutura base FastAPI + Django ORM.
2. Configurar settings por ambiente (`.env`).
3. Criar modelos iniciais e gerar migrations.
4. Criar healthchecks da API e do app Django.

## Fase 2 - Catalogo

1. CRUD de categorias.
2. CRUD de produtos.
3. Filtros e paginacao de produtos.
4. Regras de ativacao/inativacao de produtos.

## Fase 3 - Cliente e Autenticacao

1. Cadastro de cliente.
2. Login com JWT.
3. Controle de autorizacao (cliente/admin).

## Fase 4 - Carrinho

1. Criar ou recuperar carrinho do cliente.
2. Adicionar item ao carrinho.
3. Alterar quantidade de item.
4. Remover item do carrinho.
5. Validar estoque em todas as operacoes de carrinho.

## Fase 5 - Pedido

1. Checkout (carrinho -> pedido).
2. Congelar preco no momento da compra.
3. Calcular total do pedido.
4. Listar pedidos do cliente.
5. Detalhar pedido por id.

## Fase 6 - Fluxo Operacional

1. Atualizacao de status de pedido pelo admin.
2. Cancelamento com regras de elegibilidade.
3. Reposicao de estoque no cancelamento.

## Fase 7 - Qualidade e Observabilidade

1. Padronizar respostas e erros da API.
2. Testes unitarios de regras de negocio.
3. Testes de integracao dos endpoints criticos.
4. Logs estruturados para eventos principais.

## Fase 8 - Evolucao

1. Soft delete para entidades sensiveis.
2. Versionamento adicional de API (`/api/v2`) quando houver quebrar contrato.
3. Cache para listagem de catalogo (opcional).
4. Pipeline CI com lint, type-check e testes.
