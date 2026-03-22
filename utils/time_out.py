from .result import Result
from time import sleep


class Timeout:
    duration: int

    def __init__(self, duration: int):
        self.duration = duration

    def __call__(self, result: Result):
        sleep(self.duration)
        return result
