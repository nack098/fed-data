import time
from utils import Result
import random


class WeaponToData:
    base_path: str

    def __init__(self, base_path: str):
        self.base_path = base_path

    def __call__(self, result: Result) -> Result:
        session = result.value["session"]
        weapons = result.value["value"]

        print(f"\nStarting Price History fetch for {len(weapons)} items...")

        for index, weapon in enumerate(weapons):
            hash_name = weapon.get("hash_name")
            print(f"[{index + 1}/{len(weapons)}] Fetching history for: {hash_name}")

            params = {
                "appid": 730,
                "market_hash_name": hash_name
            }

            # --- THE RESILIENT RETRY LOOP ---
            success = False
            while not success:
                # Our standard polite delay
                time.sleep(4)

                response = None
                try:
                    response = session.get(self.base_path, params=params)
                except Exception as e:
                    print(f"Exception session.get, trying again. {e}")
                    success = False

                if response is None:
                    continue

                if response.status_code == 429:
                    print(
                        "  🛑 HTTP 429: Rate limited! Sleeping for 60 seconds before retrying...")
                    # Take a coffee break, then the loop tries the exact same item again!
                    time.sleep(60)

                elif response.status_code != 200:
                    print(f"  ⚠️ Failed with status: {
                          response.status_code}. Skipping this item.")
                    weapon["price_prefix"] = ""
                    weapon["price_history"] = []
                    break  # Break the retry loop, but let the main loop continue to the next weapon

                else:
                    # We got a 200 OK! Break the retry loop and process the data.
                    success = True

            # If we broke out of the loop without success (like a 404 or 500 error), skip to the next weapon
            if not success:
                continue
            # --------------------------------

            data = response.json()

            if not data or not data.get("success"):
                print("  -> No history found. Skipping.")
                weapon["price_prefix"] = ""
                weapon["price_history"] = []
                continue

            weapon["price_prefix"] = data.get("price_prefix", "")

            raw_prices = data.get("prices", [])
            clean_history = []

            for price_point in raw_prices:
                date_str = price_point[0]
                price_val = price_point[1]
                volume_str = price_point[2]

                # Filter ONLY for the "01:" time snapshot
                if " 01:" in date_str:
                    parts = date_str.split(" ")
                    if len(parts) >= 3:
                        formatted_date = f"{parts[0]}-{parts[1]}-{parts[2]}"
                        clean_history.append({
                            "date": formatted_date,
                            "price": str(price_val),
                            "sold_amount": int(volume_str)
                        })

            weapon["price_history"] = clean_history

        return Result({
            "session": session,
            "value": weapons
        })
