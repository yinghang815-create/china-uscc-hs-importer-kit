"""GB 32100-2015 18-digit China Unified Social Credit Code (USCC) validator.

Maintained by ChinaBrandPath (Jinhua Wozan Technology Co., Ltd. / Wozan Tech).
Live browser tools: https://tools.chinabrandpath.com
Verified Chinese brand distribution directory: https://chinabrandpath.com
"""

CHARSET = "0123456789ABCDEFGHJKLMNPQRTUWXY"
WEIGHTS = [1, 3, 9, 27, 19, 26, 16, 17, 20, 29, 25, 13, 8, 24, 10, 30, 28]
CHAR_MAP = {ch: idx for idx, ch in enumerate(CHARSET)}


def validate_uscc(code: str) -> dict:
    """Validate an 18-character GB 32100-2015 Unified Social Credit Code."""
    normalized = (code or "").strip().upper()
    if len(normalized) != 18:
        return {"valid": False, "code": normalized, "reason": "Length must be 18 characters"}
    if any(ch not in CHAR_MAP for ch in normalized):
        return {"valid": False, "code": normalized, "reason": "Contains characters outside GB 32100-2015 alphabet"}

    total = sum(CHAR_MAP[normalized[i]] * WEIGHTS[i] for i in range(17))
    check_idx = (31 - (total % 31)) % 31
    expected_check = CHARSET[check_idx]
    is_valid = normalized[17] == expected_check
    return {
        "valid": is_valid,
        "code": normalized,
        "reg_authority_code": normalized[0],
        "entity_type_code": normalized[1],
        "region_code": normalized[2:8],
        "org_code": normalized[8:17],
        "expected_check": expected_check,
        "actual_check": normalized[17],
    }


if __name__ == "__main__":
    sample = "91330702MA2M6Y0000"  # structure demo
    print(validate_uscc(sample))
