from .result import Result
from pathlib import Path
import pandas as pd


class StataDump:
    path: Path

    def __init__(self, path: Path):
        self.path = Path(path)

    def __call__(self, result: Result):
        df = pd.DataFrame(result.value)
        print("Sanitizing data for Stata export...")
        df.columns = df.columns.str.replace(r'\[|\]', '', regex=True)
        df.columns = df.columns.str.replace(' ', '_', regex=False)

        for col in df.select_dtypes(include=['object']).columns:
            df[col] = df[col].fillna("").astype(str)

        df.to_stata(self.path, write_index=False, version=118)
        return result
