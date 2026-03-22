from collections.abc import Callable
from .result import Result


class Pipeline:
    pipeline: list[Callable]

    def __init__(self, *execs: Callable[Result]):
        self.pipeline = [func for func in execs]

    def __call__(self, result: Result = Result(None)) -> Result:
        for func in self.pipeline:
            result = func(result)
        return result
