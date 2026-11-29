GOLD_THRESHOLD = 500_000
SILVER_THRESHOLD = 200_000
GOLD_DISCOUNT = 0.10
SILVER_DISCOUNT = 0.05

total_purchase = 750_000

if total_purchase > GOLD_THRESHOLD:
    discount_rate = GOLD_DISCOUNT
    tier_label = "Gold"
elif total_purchase > SILVER_THRESHOLD:
    discount_rate = SILVER_DISCOUNT
    tier_label = "Silver"
else:
    discount_rate = 0
    tier_label = "Standard"

print(f"{tier_label}: diskon {discount_rate:.0%}")