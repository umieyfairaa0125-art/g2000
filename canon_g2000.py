
"""
Fixma PIXMA - Canon device identification.

USB VID/PID alone must not be treated as
definitive proof of printer model.
"""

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

    observed = product_id in OBSERVED_PRODUCT_IDS

    return {
        "detected": True,
        "candidate_model": (
            "Canon PIXMA G2000" if observed else None
        ),
        "model_verified": False,
        "confidence": "unverified",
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

    for key, value in result.items():
        print(f"{key}: {value}")

