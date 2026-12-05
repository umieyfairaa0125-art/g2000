

"""
Canon PIXMA G2000 USB identification profile.
USB identifiers are observations, not definitive
proof of printer model.
"""

MODEL = "Canon PIXMA G2000"

USB_VENDOR_ID = 0x04A9
OBSERVED_PRODUCT_IDS = {
    0x12FE,
    0x1795,
}


def identify_device(vendor_id, product_id, friendly_name=""):
    if vendor_id != USB_VENDOR_ID:
        return {
            "detected": False,
            "model": None,
            "confidence": "none",
        }

    known_product = product_id in OBSERVED_PRODUCT_IDS

    return {
        "detected": True,
        "model": MODEL if known_product else None,
        "confidence": (
            "provisional"
            if known_product else "vendor_only"
        ),
        "vendor_id": f"{vendor_id:04X}",
        "product_id": f"{product_id:04X}",
        "friendly_name": friendly_name,
        "reset_supported": False,
    }


if __name__ == "__main__":
    result = identify_device(
        0x04A9,
        0x12FE,
        "Canon Device"
    )

    print(result)

