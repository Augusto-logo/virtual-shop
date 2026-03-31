from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def list_products() -> dict[str, list[dict[str, str]]]:
    return {
        "items": [
            {
                "message": "Endpoint inicial. Implemente listagem via ORM do Django.",
            }
        ]
    }
