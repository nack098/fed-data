from src import SearchQueryExtractor
from utils import Pipeline


CollectionTagPipeline = Pipeline(
    SearchQueryExtractor(
        name="collection",
        query="&category_730_ItemSet[]=",
        raw_path="raw/collection.raw"),
)

WeaponTagPipeline = Pipeline(
    SearchQueryExtractor(
        name="pistol",
        query="&category_730_Weapon[]=",
        raw_path="raw/pistol.raw"),
    SearchQueryExtractor(
        name="rifle",
        query="&category_730_Weapon[]=",
        raw_path="raw/rifle.raw"),
    SearchQueryExtractor(
        name="shotgun",
        query="&category_730_Weapon[]=",
        raw_path="raw/shotgun.raw"),
    SearchQueryExtractor(
        name="smg",
        query="&category_730_Weapon[]=",
        raw_path="raw/smg.raw"),
    SearchQueryExtractor(
        name="sniper",
        query="&category_730_Weapon[]=",
        raw_path="raw/sniper.raw"),
    SearchQueryExtractor(
        name="machinegun",
        query="&category_730_Weapon[]=",
        raw_path="raw/machinegun.raw"),
    SearchQueryExtractor(
        name="knife",
        query="&category_730_Weapon[]=",
        raw_path="raw/knife.raw"),
    SearchQueryExtractor(
        name="gloves",
        query="&category_730_Type[]=",
        raw_path="raw/gloves.raw"),
)
