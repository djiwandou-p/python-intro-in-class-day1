# variables.py - Revo Shop Product Modeller

product_name = "Laptop Pro X"
product_price = 15_000_000
product_stock = 42
is_available = True

print("--- Data Types ---")
print(type(product_name))
print(type(product_price))
print(type(product_stock))
print(type(is_available))

print("--- String Operations ---")
print(f"Product: {product_name}")
print(f"In stock: {is_available}")
print(f"Stock count: {product_stock} units")

print("--- Pricing ---")
discount_amount = product_price * 0.10
discount_price = product_price - discount_amount

print(f"Original price: Rp {product_price:,}")
print(f"Discount (10%): Rp {discount_amount:,}")
print(f"Final price: Rp {discount_price:,}")

name = "Budi"
age = 25
price = 99.99
in_stock = True

print(type(name))
print(type(age))
print(type(price))
print(type(in_stock))