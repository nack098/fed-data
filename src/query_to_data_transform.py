import time
from utils import Result


class QueryToDataTransform:
    base_path: str

    def __init__(self, base_path: str):
        self.base_path = base_path

    def __call__(self, result: Result) -> Result:
        session = result.value["session"]
        queries = result.value["value"]

        # This will hold our perfectly cleaned, flat list of items
        all_market_items = []

        print(f"Total unique queries to run: {len(queries)}")
        print("Starting session-based data fetch...\n")

        quality_map = {
            "Contraband": 8,
            "Covert": 6, "Extraordinary": 6,
            "Classified": 5, "Exotic": 5,
            "Restricted": 4, "Remarkable": 4,
            "Mil-Spec": 3, "High Grade": 3,
            "Industrial Grade": 2,
            "Consumer Grade": 1, "Base Grade": 1
        }

        for index, query_params in enumerate(queries):
            print(f"Fetching query {index + 1}/{len(queries)}...")
            start = 0

            while True:
                query_params["start"] = start
                query_params["count"] = 10

                response = session.get(self.base_path, params=query_params)

                if response.status_code == 429:
                    print("🛑 HTTP 429: Rate limited by Steam! Halting.")
                    break
                elif response.status_code != 200:
                    print(f"⚠️ Failed with status: {
                          response.status_code}. Skipping.")
                    break

                data = response.json()
                items = data.get("results", [])
                total_count = data.get("total_count", 0)

                if not items:
                    break

                for item in items:
                    hash_name = item.get("hash_name", "")
                    asset_description = item.get("asset_description", dict())

                    clean_item = query_params.copy()
                    clean_item["hash_name"] = hash_name

                    no_prefix_name = asset_description.get(
                        "market_bucket_group_name", "").replace("★ ", "")
                    if " (" in hash_name:
                        clean_item["name"] = no_prefix_name.split(" (")[0]
                        clean_item["exterior"] = hash_name.split(
                            " (")[-1].strip(")")
                    else:
                        clean_item["name"] = no_prefix_name
                        clean_item["exterior"] = "Vanilla"

                    clean_item["stat_trak"] = 1 if "StatTrak" in hash_name else 0
                    clean_item["souvenir"] = 1 if "Souvenir" in hash_name else 0

                    raw_type = asset_description.get("type", "")

                    clean_item["quality"] = 0

                    if "Knife" in raw_type or "Gloves" in raw_type:
                        clean_item["quality"] = 7
                    else:
                        for key, value in quality_map.items():
                            if key in raw_type:
                                clean_item["quality"] = value
                                break
                    all_market_items.append(clean_item)

                start += len(items)

                if start >= total_count:
                    break

                print(
                    f"  -> Fetching next page (start={start}/{total_count})...")
                time.sleep(2)

            if response.status_code == 429:
                break

            time.sleep(4)

        # Return the extracted list of ITEMS, not the original queries!
        return Result({
            "session": session,
            "value": all_market_items
        })
