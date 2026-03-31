from fastapi import APIRouter

router = APIRouter()


@router.get("/{order_id}")
def get_order(order_id: int) -> dict[str, int | str]:
    return {
        "order_id": order_id,
        "message": "Endpoint inicial. Implemente recuperação de pedido via ORM do Django.",
    }
