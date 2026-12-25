import subprocess
import json
import hashlib
import os

SERVER_URL = "https://web-production-84f4db11.up.railway.app"
VERIFY_ENDPOINT = f"{SERVER_URL}/verify"


def get_hwid() -> str:
    try:
        serial = os.popen("getprop ro.serialno 2>/dev/null").read().strip()
        if serial:
            return hashlib.sha256(serial.encode()).hexdigest()[:16]
    except Exception:
        pass
    name = os.uname().nodename
    return hashlib.sha256(name.encode()).hexdigest()[:16]


def verify_code(code: str) -> dict:
    """يستخدم curl للاتصال بالسيرفر (يعمل بشكل موثوق في Termux/Ubuntu)."""
    try:
        payload = json.dumps({"code": code, "hwid": get_hwid()})
        cmd = [
            "curl", "-s", "-m", "20",
            "-X", "POST", VERIFY_ENDPOINT,
            "-H", "Content-Type: application/json",
            "-d", payload,
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=25)
        if result.returncode == 0 and result.stdout:
            return json.loads(result.stdout)
        return {"valid": False, "message": "Cannot connect to server"}
    except subprocess.TimeoutExpired:
        return {"valid": False, "message": "Server timeout"}
    except Exception as e:
        return {"valid": False, "message": str(e)}


DEMO_CODES = {
    "GILO-VIP-2024-TEST": 3600,
    "GILO-TEST-1234": 300,
}

def verify_code_demo(code: str) -> dict:
    import time
    if code in DEMO_CODES:
        return {
            "valid": True,
            "expires_at": int(time.time()) + DEMO_CODES[code],
            "message": "OK (demo)",
        }
    return {"valid": False, "message": "Invalid code"}
