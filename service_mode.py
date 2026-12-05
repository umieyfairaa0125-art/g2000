
import json
import platform
import subprocess


def run_powershell(command):
    try:
        result = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-ExecutionPolicy", "Bypass",
                "-Command", command
            ],
            capture_output=True,
            text=True,
            timeout=20
        )

        if result.returncode != 0:
            print("PowerShell error:", result.stderr.strip())
            return None

        output = result.stdout.strip()
        if not output:
            return []

        data = json.loads(output)
        return data if isinstance(data, list) else [data]

    except Exception as error:
        print("Diagnostic error:", error)
        return None


def check_usb_devices():
    print("\n=== USB DEVICE CHECK ===")

    command = """
    Get-PnpDevice -PresentOnly |
    Where-Object {
        $_.InstanceId -match 'VID_04A9'
    } |
    Select-Object FriendlyName, Class, Status, InstanceId |
    ConvertTo-Json -Depth 3
    """

    devices = run_powershell(command)

    if devices is None:
        return

    if not devices:
        print("No Canon USB device detected.")
        return

    for device in devices:
        print("Name:", device.get("FriendlyName"))
        print("Class:", device.get("Class"))
        print("Status:", device.get("Status"))
        print("ID:", device.get("InstanceId"))
        print("------------------------")


def check_printer_queue():
    print("\n=== WINDOWS PRINTER CHECK ===")

    command = """
    Get-Printer |
    Select-Object Name, PrinterStatus, DriverName, PortName |
    ConvertTo-Json -Depth 3
    """

    printers = run_powershell(command)

    if printers is None:
        return

    for printer in printers:
        name = printer.get("Name", "")

        if "Canon" in name or "G2000" in name:
            print("Printer:", name)
            print("Status:", printer.get("PrinterStatus"))
            print("Driver:", printer.get("DriverName"))
            print("Port:", printer.get("PortName"))
            print("------------------------")


def main():
    print("CANON PIXMA G2000 DIAGNOSTIC")
    print("Operating system:", platform.platform())

    if platform.system() != "Windows":
        print("Please run this program inside Windows.")
        return

    check_usb_devices()
    check_printer_queue()

    print("\nDiagnostic completed.")
    print("This program does not reset the waste ink counter.")
    print("Service Mode cannot be confirmed from USB detection alone.")


if __name__ == "__main__":
    main()
