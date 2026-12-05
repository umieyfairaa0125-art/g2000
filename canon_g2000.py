
class CanonG2000:
    MODEL = "Canon PIXMA G2000"
    USB_VENDOR_ID = "04A9"
    USB_PRODUCT_ID = "1795"

    def __init__(self):
        self.model = self.MODEL
        self.firmware = None
        self.connected = False

    def identify(self):
        return {
            "model": self.model,
            "vendor_id": self.USB_VENDOR_ID,
            "product_id": self.USB_PRODUCT_ID,
            "firmware": self.firmware,
            "connected": self.connected,
            "reset_supported": False,
            "message": (
                "Diagnostic profile only. "
                "No reset commands are implemented."
            )
        }

    def set_connection(self, connected):
        self.connected = bool(connected)

    def set_firmware(self, firmware):
        self.firmware = firmware
