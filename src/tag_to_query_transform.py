from utils import Result


class TagToQueryTransform:

    query_map: dict
    key: list[str]
    to: list[str]

    def __init__(self, query_map: dict, key: list[str], to: list[str]):
        self.query_map = query_map
        self.key = key
        self.to = to

    def __call__(self, result: Result) -> Result:
        if type(result.value) is not dict:
            raise ValueError(
                "Input is not dictionary. Cannot be generate to Query")

        new_list = list()
        for key in self.key:
            for k in result.value[key]:
                for value in self.to:
                    for v in result.value[value]:
                        new_list.append({self.query_map[value]: v,
                                         self.query_map[key]: k,
                                         "type": value,
                                         "front_name": v,
                                         "collection": k})
        return Result(new_list)
