MINIMUM_STOCK = 5

product_name = "Wireless Mouse"
product_stock = 3

if product_stock < MINIMUM_STOCK:
    print(f"{product_name} perlu restock.")
else:
    print(f"{product_name} stok aman.")