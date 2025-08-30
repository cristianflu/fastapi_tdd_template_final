from fastapi import APIRouter
from app.usecases import create_product, list_products, update_product, delete_product

router = APIRouter()

@router.post('/products')
async def create_product_route(product: dict):
    return await create_product(product)

@router.get('/products')
async def list_products_route():
    return await list_products()

@router.put('/products/{product_id}')
async def update_product_route(product_id: str, data: dict):
    return await update_product(product_id, data)

@router.delete('/products/{product_id}')
async def delete_product_route(product_id: str):
    return await delete_product(product_id)