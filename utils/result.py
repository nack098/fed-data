from typing import Any


class Result:
    value: Any

    def is_none(self):
        return self.value is None

    def __init__(self, result: Any):
        self.value = result

    def __str__(self):
        return str(self.value)

    def __repr__(self):
        return self.__str__()
