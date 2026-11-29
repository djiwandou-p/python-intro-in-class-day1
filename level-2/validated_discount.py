def get_discount(total_purchase):
    if total_purchase < 0:
        raise ValueError("Total pembelian tidak boleh negatif.")

    if total_purchase > 500_000:
        return 0.10, "Gold"

    if total_purchase > 200_000:
        return 0.05, "Silver"

    return 0.00, "Standard"


print(get_discount(750_000))
print(get_discount(300_000))
print(get_discount(150_000))