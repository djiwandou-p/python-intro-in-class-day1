DISCOUNT_RULES = [
    (500_000, 0.10, "Gold"),
    (200_000, 0.05, "Silver"),
]


def get_discount(total_purchase: int) -> tuple[float, str]:
    for threshold, discount_rate, tier in DISCOUNT_RULES:
        if total_purchase > threshold:
            return discount_rate, tier

    return 0.00, "Standard"


print(get_discount(750_000))
print(get_discount(300_000))
print(get_discount(150_000))