import json
from pathlib import Path

from .result import Result


class ResultFromFile:

    path: Path

    def __init__(self, path: Path):
        self.path = Path(path)

    def __call__(self, result: Result):
        with open(self.path) as file:
            result.value = json.load(file)
        return result
