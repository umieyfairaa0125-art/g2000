
import json
from usb_detection import detect_canon_g2000
from canon_g2000 import CanonG2000


def main():
    printer = CanonG2000()
    result = detect_canon_g2000()

    printer.set_connection(result.get("detected", False))

    report = printer.identify()
    report["usb_detection"] = result

    print(json.dumps(report, indent=4))


if __name__ == "__main__":
    main()
