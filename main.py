from utils import Pipeline, JSONDump, FlatDictionary, StataDump, ResultFromFile
from utils import DebugResult, Timeout, Result, Slice, RandomQuery
from src import TagToQueryTransform, QueryToDataTransform
from src import CreateSession, EndSession, WeaponToData
from timeit import default_timer as timer
from dotenv import load_dotenv
from os import environ

from pipeline_config import CollectionTagPipeline, WeaponTagPipeline


def main():
    load_dotenv()
    query_map = {
        "collection": "category_730_ItemSet[]",
        "pistol": "category_730_Weapon[]",
        "rifle": "category_730_Weapon[]",
        "shotgun": "category_730_Weapon[]",
        "smg": "category_730_Weapon[]",
        "sniper": "category_730_Weapon[]",
        "machinegun": "category_730_Weapon[]",
        "knife": "category_730_Weapon[]",
        "gloves": "category_730_Type[]",
    }

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/122.0.0.0 Safari/537.36"
    }

    cookies = {
        "steamLoginSecure": environ.get("STEAM_TOKEN", "")
    }

    pipeline = Pipeline(
        # CollectionTagPipeline,
        # WeaponTagPipeline,
        # TagToQueryTransform(
        #     query_map=query_map,
        #     key=["collection"],
        #     to=list(filter(lambda x: x != "collection", query_map.keys()))
        # ),
        # JSONDump("tmp/queries.json"),
        # CreateSession(headers, cookies),
        # QueryToDataTransform(
        #     "https://steamcommunity.com/market/"
        #     "search/render/?appid=730&norender=1"),
        # EndSession(),
        # Timeout(60),
        # JSONDump("tmp/all_search_weapons.json"),

        ResultFromFile("tmp/all_search_weapons.json"),
        Slice(int(environ.get("FROM", "0")), int(environ.get("TO", "0"))),
        CreateSession(headers, cookies),
        WeaponToData("https://steamcommunity.com/market/pricehistory/"),
        EndSession(),
        JSONDump("data/result1.json"),
        FlatDictionary(["price_history"]),
        JSONDump("data/flatten1.json"),
        StataDump("data/flatten1.dta")
    )
    start = timer()
    result = pipeline()
    end = timer()
    print(f"Finished!\nTotal data: {
          len(result.value)}\nRunning duration: {end - start}")


if __name__ == "__main__":
    main()
