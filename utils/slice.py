from .result import Result


class Slice:
    upper: int
    lower: int

    def __init__(self, lower: int, upper: int):
        self.lower = lower
        self.upper = upper

    def __call__(self, result: Result):
        result.value = result.value[self.lower:self.upper]
        return result
