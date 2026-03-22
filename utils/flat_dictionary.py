from .result import Result


class FlatDictionary:
    thing_to_explode: list[str]

    def __init__(self, thing_to_explode: list[str]):
        self.thing_to_explode = thing_to_explode

    def __call__(self, result: Result):
        raw_items = result.value
        field_to_flatten = self.thing_to_explode[0]

        flat_data = []
        print("Flatting")

        for item in raw_items:
            history_list = item.get(field_to_flatten, [])

            if not history_list:
                continue

            for history_point in history_list:
                row = item.copy()

                if field_to_flatten in row:
                    del row[field_to_flatten]

                row.update(history_point)
                flat_data.append(row)

        result.value = flat_data
        return result
