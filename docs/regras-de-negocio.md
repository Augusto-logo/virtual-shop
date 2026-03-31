# Regras de Negocio

## Catalogo e Produto

1. Produto inativo nao pode ser adicionado ao carrinho.
2. SKU do produto deve ser unico.
3. Produto com estoque zero pode ser exibido, mas nao pode ser comprado.
4. Apenas admin pode criar, editar ou inativar produto.

## Carrinho

1. Carrinho pertence a um unico cliente.
2. Quantidade de item no carrinho deve ser maior que zero.
3. Quantidade no carrinho nao pode ultrapassar o estoque disponivel.
4. Carrinho vazio nao pode seguir para checkout.

## Pedido

1. No checkout, o preco unitario deve ser congelado no item do pedido.
2. Total do pedido deve ser a soma dos itens.
3. Um cliente so pode consultar os proprios pedidos.
4. Apenas admin pode listar todos os pedidos.

## Estoque e Status

1. Criacao do pedido reduz estoque.
2. Cancelamento elegivel devolve estoque.
3. Pedido enviado nao pode ser cancelado.
4. Cancelamento permitido apenas nos status `created` e `paid`.
5. Fluxo de status recomendado:
   - `created` -> `paid`
   - `paid` -> `shipped`
   - `shipped` -> `delivered`
   - `created`/`paid` -> `canceled`

## Seguranca e Auditoria

1. Operacoes administrativas exigem perfil admin.
2. Alteracoes de status devem ser registradas com timestamp.
3. Eventos criticos (checkout, cancelamento, ajuste de estoque) devem ser logados.
