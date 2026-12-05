
import subprocess
import json

CANON_VID = "VID_04A9"
CANON_PID = "PID_1795"

def detect_canon_g2000():
    """Detect Canon G2000 USB device on Windows."""

    command = [
        "powershell",
        "-NoProfile",
        "-Command",
        "Get-PnpDevice -PresentOnly | "
        "Where-Object { $_.InstanceId -like '*VID_04A9&PID_1795*' } | "
        "Select-Object FriendlyName, Status, InstanceId | "
        "ConvertTo-Json"
    ]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=15
        )

        if result.returncode != 0:
            return {"detected": False, "error": result.stderr}

        output = result.stdout.strip()

        if not output:
            return {"detected": False, "message": "Canon G2000 not found"}

        devices = json.loads(output)

        if isinstance(devices, dict):
            devices = [devices]

        return {
            "detected": True,
            "devices": devices
        }

    except Exception as error:
        return {
            "detected": False,
            "error": str(error)
        }


if __name__ == "__main__":
    print(json.dumps(detect_canon_g2000(), indent=4))
