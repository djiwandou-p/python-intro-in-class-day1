PROMO_RULES = {
    "REVOSHOP10": {"minimum_purchase": 200_000, "discount_rate": 0.10},
    "NEWUSER5": {"minimum_purchase": 100_000, "discount_rate": 0.05},
}


def validate_promo(promo_code: str, total_purchase: int) -> tuple[bool, str]:
    promo = PROMO_RULES.get(promo_code.upper())

    if promo is None:
        return False, "Kode promo tidak valid."

    if total_purchase < promo["minimum_purchase"]:
        return False, "Total pembelian belum memenuhi syarat."

    return True, f"Diskon {promo['discount_rate']:.0%} diterapkan."


print(validate_promo("revoshop10", 250_000))
print(validate_promo("newuser5", 150_000))
print(validate_promo("UNKNOWN", 250_000))