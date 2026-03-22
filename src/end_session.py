from utils import Result


class EndSession:
    def __call__(self, result: Result):
        result.value["session"].close()
        return Result(result.value["value"])
