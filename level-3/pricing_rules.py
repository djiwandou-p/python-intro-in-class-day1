def calculate_discount(total_purchase: int) -> tuple[float, str]:
    if total_purchase > 500_000:
        return 0.10, "Gold"

    if total_purchase > 200_000:
        return 0.05, "Silver"

    return 0.00, "Standard"


discount_rate, tier = calculate_discount(750_000)
print(tier, discount_rate)