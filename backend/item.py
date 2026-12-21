import json
from .data import get_item_info, get_eviolite_validness


class Item:
    def __init__(self, name: str):
        info = get_item_info(name)
        self.name: str = name
        self.id: int = info["id"]
        self.sprite: str = info["sprite"]
        self.flingp: int = info[
            "fling_power"
        ]  # power of the move fling when used with the item
        self.effect: int = 1


def type_chart_gen5(att_type: str, def_types: list[str] = []) -> float:
    if def_types == []:
        return 1.0
    with open("files/type_chart_5.json", "r") as file:
        type_data = json.load(file)
    row = type_data[att_type]
    if len(def_types) < 2:
        multiplier = row.get(def_types[0], 1)
    else:
        multiplier = row.get(def_types[0], 1)
        multiplier *= row.get(def_types[1], 1)
    return multiplier


def type_chart_gen6(att_type: str, def_types: list[str] = []) -> float:
    if def_types == []:
        return 1.0
    with open("files/type_chart_6.json", "r") as file:
        type_data = json.load(file)
    row = type_data[att_type]
    if len(def_types) < 2:
        multiplier = row.get(def_types[0], 1)
    else:
        multiplier = row.get(def_types[0], 1)
        multiplier *= row.get(def_types[1], 1)
    return multiplier
