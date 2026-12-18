
import os
import logging
from getpass import getpass
from dotenv import load_dotenv

# Suppress SDK logs for this initial test:
# some error logs may contain credentials.
logging.disable(logging.CRITICAL)

from SmartApi import SmartConnect

load_dotenv()

api_key = os.getenv("SMARTAPI_API_KEY")
client_code = os.getenv("SMARTAPI_CLIENT_CODE")

if not api_key or not client_code:
    raise SystemExit("SmartAPI configuration is missing in .env")

try:
    smart_api = SmartConnect(api_key=api_key)

    pin = getpass("Enter Angel One PIN: ")
    totp = getpass("Enter current 6-digit TOTP: ")

    session = smart_api.generateSession(client_code, pin, totp)

    if not isinstance(session, dict):
        raise SystemExit("Unexpected login response")

    if not session.get("status"):
        print("Status:", session.get("status"))
        print("Error code:", session.get("errorcode") or session.get("errorCode"))
        print("Message:", session.get("message"))
        raise SystemExit("Login failed")

    print("SmartAPI login successful")

    params = {
        "exchange": "NSE",
        "symboltoken": "3045",
        "interval": "FIVE_MINUTE",
        "fromdate": "2026-12-15 09:15",
        "todate": "2026-12-15 15:29"
    }

    response = smart_api.getCandleData(params)

    if not response or not response.get("status"):
        code = (response or {}).get("errorcode")
        raise SystemExit(f"Historical data request failed: {code}")

    candles = response.get("data") or []

    print("Total candles:", len(candles))
    print("First 5 candles:")

    for candle in candles[:5]:
        print(candle)

except Exception as error:
    print("Error type:", type(error).__name__)
    print("Error details:", str(error))