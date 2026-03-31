# Contexto do Produto

## Tema

Loja virtual B2C para venda de produtos fisicos (eletronicos, livros e acessorios).

## Objetivo do Projeto de Estudos

Praticar desenvolvimento de API REST usando:

- FastAPI na camada HTTP
- Django ORM na camada de dados
- PostgreSQL como banco relacional

## Papéis do Sistema

- Cliente: navega no catalogo, gerencia carrinho e pedidos.
- Admin: gerencia produtos, categorias, estoque e atualiza status de pedidos.

## Fluxo Principal

1. Cliente consulta produtos ativos.
2. Cliente adiciona itens ao carrinho.
3. Sistema valida estoque.
4. Cliente faz checkout.
5. Sistema cria pedido e baixa estoque.
6. Pedido segue ciclo de vida ate entrega ou cancelamento.

## Entidades Principais

- Category
- Product
- Customer
- Cart
- CartItem
- Order
- OrderItem
