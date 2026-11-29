def validate_promo_code(promo_code: str | None) -> bool:
    if promo_code is None:
        return False

    return promo_code.strip().upper() == "REVOSHOP10"


print(validate_promo_code("revoshop10"))
print(validate_promo_code(None))