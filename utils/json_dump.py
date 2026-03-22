import json
from pathlib import Path
from .result import Result


class JSONDump:
    file_path: Path

    def __init__(self, file_path: Path):
        self.file_path = Path(file_path)

    def __call__(self, result: Result):
        dump = result.value
        raw_json = json.dumps(dump)
        self.file_path.parent.mkdir(exist_ok=True, parents=True)
        with open(self.file_path, 'w') as file:
            file.write(raw_json)

        return result
