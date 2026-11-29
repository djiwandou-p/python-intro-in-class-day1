customer_name = "Budi"
total_purchase = 750_000

if total_purchase > 500_000:
    discount_rate = 0.10
    tier_label = "Gold"
elif total_purchase > 200_000:
    discount_rate = 0.05
    tier_label = "Silver"
else:
    discount_rate = 0.00
    tier_label = "Standard"

discount_amount = total_purchase * discount_rate
final_price = total_purchase - discount_amount

print(f"Customer: {customer_name}")
print(f"Tier: {tier_label}")
print(f"Purchase: Rp {total_purchase:,}")
print(f"Discount: Rp {discount_amount:,}")
print(f"Final Price: Rp {final_price:,}")