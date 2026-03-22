from .result import Result
from time import sleep
import random


class RandomQuery:
    def __call__(self, result: Result):
        random.shuffle(result.value)
        return result
