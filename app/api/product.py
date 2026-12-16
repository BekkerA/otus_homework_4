from typing import Optional

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/products", tags=["products"])


class ProductIn(BaseModel):
    title: str = Field(..., min_length=1, description="Название товара")
    url_product: str = Field(..., min_length=1, description="Автор")
    periodicity: Optional[int] = Field(None, ge=1, le=150, description="Периодичность опроса сайта (в часах)")
    price: float = Field(..., ge=0, description=":Желаемая цена")


class Product(ProductIn):
    id: int


_products: list[Product] = [
    Product(id=1, title="Омега-3 Масло криля", url_product="https://zdravcity.ru/p_norvegian-fish-oil-omega-3-maslo-krilja-kaps-1450mg-n60-0093127.html", periodicity=2, price=4800.0),
    Product(id=2, title="Бак-Сет Форте", url_product="https://zdravcity.ru/p_bak-set-forte-kaps-n20-0014935.html", periodicity=1, price=500.0),
    Product(id=3, title="Cliny Паста", url_product="https://zdravcity.ru/p_cliny-pasta-dlja-vyvoda-shersti-75ml-0157789.html", periodicity=48, price=450.0),
]
_next_id = 4


@router.get("/", response_model=list[Product], summary="Список товаров")
async def list_products():
    return _products


@router.get("/{product_id}", response_model=Product, summary="Товар по id")
async def get_product(product_id: int):
    for product in _products:
        if product.id == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")


@router.post("/", response_model=Product, status_code=201, summary="Создать товар")
async def create_product(payload: ProductIn):
    global _next_id
    product = Product(id=_next_id, **payload.model_dump())
    _products.append(product)
    _next_id += 1
    return product