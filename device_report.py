
import json
import subprocess
import platform
from usb_probe import get_canon_devices


def get_printer_queue():
    if platform.system() != "Windows":
        return []

    command = (
        "Get-Printer | "
        "Select-Object Name, PrinterStatus, "
        "DriverName, PortName | ConvertTo-Json -Compress"
    )

    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command", command],
            capture_output=True,
            text=True,
            timeout=20
        )

        if result.returncode != 0 or not result.stdout.strip():
            return []

        data = json.loads(result.stdout)
        return data if isinstance(data, list) else [data]

    except Exception as error:
        print("Printer queue error:", error)
        return []


def main():
    print("=== FIXMA PIXMA DEVICE REPORT ===")

    devices = get_canon_devices()
    printers = get_printer_queue()

    print("\nUSB DEVICES")

    if not devices:
        print("No Canon USB device detected.")

    for device in devices:
        print("Name:", device.get("Name"))
        print("Status:", device.get("Status"))
        print("ID:", device.get("PNPDeviceID"))

    print("\nWINDOWS PRINTER QUEUE")

    for printer in printers:
        if "Canon" in printer.get("Name", ""):
            print("Name:", printer.get("Name"))
            print("Status:", printer.get("PrinterStatus"))
            print("Driver:", printer.get("DriverName"))
            print("Port:", printer.get("PortName"))

    print("\nReport completed.")
    print("No reset commands were sent.")


if __name__ == "__main__":
    main()
