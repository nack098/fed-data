from pathlib import Path
from utils import Result


class SearchQueryExtractor:
    raw_path: Path
    query: str
    name: str

    def __init__(self, name: str, query: str, raw_path: Path):
        self.raw_path = Path(raw_path)
        self.query = query
        self.name = name

    def __call__(self, result: Result) -> Result:
        raw = str()
        with open(self.raw_path) as file:
            raw = file.read()
            if result.is_none():
                return Result({self.name:
                               [weap.strip() for weap in raw.split(self.query)
                                if len(weap) > 0]})

            result.value[self.name] = [weap.strip()
                                       for weap in raw.split(self.query)
                                       if len(weap) > 0]
            return result
