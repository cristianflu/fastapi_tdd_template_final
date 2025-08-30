from app.db import db
from bson import ObjectId

async def create_product(data):
    result = await db.products.insert_one(data)
    data['_id'] = str(result.inserted_id)
    return data

async def list_products():
    products_cursor = db.products.find()
    products = []
    async for product in products_cursor:
        product['_id'] = str(product['_id'])
        products.append(product)
    return products

async def update_product(product_id, data):
    await db.products.update_one({'_id': ObjectId(product_id)}, {'$set': data})
    product = await db.products.find_one({'_id': ObjectId(product_id)})
    product['_id'] = str(product['_id'])
    return product

async def delete_product(product_id):
    result = await db.products.delete_one({'_id': ObjectId(product_id)})
    return result.deleted_count == 1