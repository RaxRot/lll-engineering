from typing import TypedDict

class Product(TypedDict):
    name:str
    price:float
    stock:int

product=Product(name="Laptop",price=999.99,stock=2)
print(product["name"])
print(type(product))

def calculate_total(product)->float:
    return product["price"]*product["stock"]

print(calculate_total(product))
