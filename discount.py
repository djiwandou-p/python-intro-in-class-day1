# discount.py - Revo Shop Discount Calculator

customer_name = "Budi"
total_purchase = 750_000

# Test values:
# 750_000 -> Gold, 10%
# 300_000 -> Silver, 5%
# 150_000 -> Standard, 0%

# total_purchase = 501_000 -> Silver padahal harusnya Gold
# if total_purchase > 200_000:
#     discount_rate = 0.05
#     tier_label = "Silver"
# elif total_purchase > 500_000:
#     discount_rate = 0.10
#     tier_label = "Gold"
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

print("===== Revo Shop Receipt =====")
print(f"Customer: {customer_name}")
print(f"Tier: {tier_label}")
print(f"Purchase: Rp {total_purchase:,}")
print(f"Discount ({int(discount_rate * 100)}%): Rp {discount_amount:,}")
print(f"Final Price: Rp {final_price:,}")
print("=============================")
