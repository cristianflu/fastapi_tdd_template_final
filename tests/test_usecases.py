import pytest
from app.usecases import create_product, list_products, update_product, delete_product

@pytest.mark.asyncio
async def test_create_product():
    product_data = {'name': 'Calça', 'price': 120.0}
    product = await create_product(product_data)
    assert product['name'] == 'Calça'

@pytest.mark.asyncio
async def test_list_products():
    await create_product({'name': 'Boné', 'price': 50})
    products = await list_products()
    assert any(p['name'] == 'Boné' for p in products)

@pytest.mark.asyncio
async def test_update_product():
    product = await create_product({'name': 'Camisa', 'price': 80})
    updated = await update_product(product['_id'], {'price': 100})
    assert updated['price'] == 100

@pytest.mark.asyncio
async def test_delete_product():
    product = await create_product({'name': 'Jaqueta', 'price': 200})
    result = await delete_product(product['_id'])
    assert result is True
    remaining = await list_products()
    assert all(p['_id'] != product['_id'] for p in remaining)