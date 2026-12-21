from .data import get_item_info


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
