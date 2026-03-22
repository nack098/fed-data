from pprint import pprint
from .result import Result


class DebugResult:
    def __call__(self, result: Result):
        if result.is_none():
            pprint("Previous Operation has no result")
        pprint(result.value)

        return result
