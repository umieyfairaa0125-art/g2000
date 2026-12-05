
import json
import re
import subprocess
import platform

from canon_g2000 import identify_device


def get_canon_devices():
    if platform.system() != "Windows":
        print("Run this program inside Windows.")
        return []

    command = (
        "Get-CimInstance Win32_PnPEntity | "
        "Where-Object { $_.PNPDeviceID -like '*VID_04A9*' } | "
        "Select-Object Name, Status, PNPDeviceID | "
        "ConvertTo-Json -Compress"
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
        print("USB scan error:", error)
        return []


def main():
    print("=== FIXMA PIXMA USB PROBE ===")

    devices = get_canon_devices()

    if not devices:
        print("No Canon USB device found.")
        return

    for device in devices:
        instance_id = device.get("PNPDeviceID", "")
        match = re.search(
            r"VID_([0-9A-F]{4})&PID_([0-9A-F]{4})",
            instance_id,
            re.IGNORECASE
        )

        if not match:
            continue

        vendor_id = int(match.group(1), 16)
        product_id = int(match.group(2), 16)

        profile = identify_device(
            vendor_id,
            product_id,
            device.get("Name", "")
        )

        print("\nDevice:", device.get("Name"))
        print("Windows status:", device.get("Status"))
        print("Profile:", profile)

    print("\nUSB probe completed.")
    print("No printer memory was modified.")


if __name__ == "__main__":
    main()
