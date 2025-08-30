import pytest
from app.schemas import ProductCreate

def test_product_schema_valid():
    product = ProductCreate(name="Camiseta", price=59.9)
    assert product.name == "Camiseta"
    assert product.price == 59.9

def test_product_schema_invalid_price():
    with pytest.raises(ValueError):
        ProductCreate(name="Camiseta", price=-10)