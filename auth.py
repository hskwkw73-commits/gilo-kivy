import hashlib
import json
import os
import time
import urllib.error
import urllib.request

SERVER_URL = "https://web-production-84f4db11.up.railway.app"
VERIFY_ENDPOINT = f"{SERVER_URL}/verify"


def get_hwid() -> str:
    try:
        serial = os.popen("getprop ro.serialno 2>/dev/null").read().strip()
        if serial:
            return hashlib.sha256(serial.encode()).hexdigest()[:16]
    except Exception:
        pass
    try:
        name = os.uname().nodename
    except Exception:
        name = "android-device"
    return hashlib.sha256(name.encode()).hexdigest()[:16]


def verify_code(code: str) -> dict:
    """يتصل بالسيرفر عبر urllib (متوافق مع أندرويد بدون الحاجة إلى curl)."""
    try:
        payload = json.dumps({"code": code, "hwid": get_hwid()}).encode("utf-8")
        req = urllib.request.Request(
            VERIFY_ENDPOINT,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = resp.read().decode("utf-8")
            if body:
                return json.loads(body)
        return {"valid": False, "message": "Cannot connect to server"}
    except urllib.error.URLError as e:
        if isinstance(getattr(e, "reason", None), TimeoutError):
            return {"valid": False, "message": "Server timeout"}
        return {"valid": False, "message": "Cannot connect to server"}
    except TimeoutError:
        return {"valid": False, "message": "Server timeout"}
    except Exception as e:
        return {"valid": False, "message": str(e)}


DEMO_CODES = {
    "GILO-VIP-2024-TEST": 3600,
    "GILO-TEST-1234": 300,
}


def verify_code_demo(code: str) -> dict:
    if code in DEMO_CODES:
        return {
            "valid": True,
            "expires_at": int(time.time()) + DEMO_CODES[code],
            "message": "OK (demo)",
        }
    return {"valid": False, "message": "Invalid code"}
