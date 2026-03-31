from fastapi import APIRouter

router = APIRouter()


@router.get("/{cart_id}")
def get_cart(cart_id: int) -> dict[str, int | str]:
    return {
        "cart_id": cart_id,
        "message": "Endpoint inicial. Implemente recuperação de carrinho via ORM do Django.",
    }
