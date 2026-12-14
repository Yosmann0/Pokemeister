import json
from math import floor
from enum import Enum
from .data import (
    get_less_pokemon_info_by_name,
)


class Natures(Enum):
    HARDY = [1, 1, 1, 1, 1]
    LONELY = [1.1, 0.9, 1, 1, 1]
    ADAMANT = [1.1, 1, 0.9, 1, 1]
    NAUGHTY = [1.1, 1, 1, 0.9, 1]
    BRAVE = [1.1, 1, 1, 1, 0.9]
    BOLD = [0.9, 1.1, 1, 1, 1]
    DOCILE = [1, 1, 1, 1, 1]
    IMPISH = [1, 1.1, 0.9, 1, 1]
    LAX = [1, 1.1, 1, 0.9, 1]
    RELAXED = [1, 1.1, 1, 1, 0.9]
    MODEST = [0.9, 1, 1.1, 1, 1]
    MILD = [1, 0.9, 1.1, 1, 1]
    BASHFUL = [1, 1, 1, 1, 1]
    RASH = [1, 1, 1.1, 0.9, 1]
    QUIET = [1, 1, 1.1, 1, 0.9]
    CALM = [0.9, 1, 1, 1.1, 1]
    GENTLE = [1, 0.9, 1, 1.1, 1]
    CAREFUL = [1, 1, 0.9, 1.1, 1]
    QUIRKY = [1, 1, 1, 1, 1]
    SASSY = [1, 1, 1, 1.1, 0.9]
    TIMID = [0.9, 1, 1, 1, 1.1]
    HASTY = [1, 0.9, 1, 1, 1.1]
    JOLLY = [1, 1, 0.9, 1, 1.1]
    NAIVE = [1, 1, 1, 0.9, 1.1]
    SERIOUS = [1, 1, 1, 1, 1]


class Pokemon:
    def __init__(
        self,
        name: str,
        dex: int = None,
        abilities: list = None,
        moves: list = None,
        types: list = None,
        basestats: list = None,
    ):
        self.dex = dex
        self.name = name
        self.abilities = abilities
        self.level = 50
        self.moves = moves
        self.types = types
        self.basestats = basestats
        self.ivs: list = [0, 0, 0, 0, 0, 0]
        self.evs: list = [0, 0, 0, 0, 0, 0]
        self.gender: str = "Genderless"
        self.nature: Natures = Natures.HARDY
        self.item: str = "none"
        self.status: str = "none"
        self.stats: list = [1, 1, 1, 1, 1, 1]
        self.update()

    def __str__(self):
        return f"------------------------------\nName:\t\t{self.name}\nDex:\t\t{self.dex}\nLevel:\t\t{self.level}\nAbilities:\t{self.abilities}\nMoves:\t\t{self.moves}\nTyping:\t\t{self.types}\nStats:\t\t{self.stats}\nItem:\t\t{self.item}\n------------------------------"

    def update(self, changes: dict = {}):
        for x, y in changes.items():
            match (x):
                case "level":
                    self.level = y
                case "ivs":
                    self.ivs = y
                case "evs":
                    self.evs = y
                case "gender":
                    self.gender = y
                case "nature":
                    self.nature = y
                case "item":
                    self.item = y
                case "status":
                    self.status = y
        if self.basestats == None:
            return
        if self.name != "shedinja":
            self.stats[0] = (
                floor(
                    (2 * self.basestats[0] + self.ivs[0] + floor(self.evs[0] / 4))
                    * self.level
                    / 100
                )
                + self.level
                + 10
            )  # HP
        else:
            self.stats[0] = 1
        self.stats[1] = floor(
            (
                floor(
                    (2 * self.basestats[1] + self.ivs[1] + floor(self.evs[1] / 4))
                    * self.level
                    / 100
                )
                + 5
            )
            * self.nature.value[0]
        )  # attack
        self.stats[2] = floor(
            (
                floor(
                    (2 * self.basestats[2] + self.ivs[2] + floor(self.evs[2] / 4))
                    * self.level
                    / 100
                )
                + 5
            )
            * self.nature.value[1]
        )  # defense
        self.stats[3] = floor(
            (
                floor(
                    (2 * self.basestats[3] + self.ivs[3] + floor(self.evs[3] / 4))
                    * self.level
                    / 100
                )
                + 5
            )
            * self.nature.value[2]
        )  # special attack
        self.stats[4] = floor(
            (
                floor(
                    (2 * self.basestats[4] + self.ivs[4] + floor(self.evs[4] / 4))
                    * self.level
                    / 100
                )
                + 5
            )
            * self.nature.value[3]
        )  # special defense
        self.stats[5] = floor(
            (
                floor(
                    (2 * self.basestats[5] + self.ivs[5] + floor(self.evs[5] / 4))
                    * self.level
                    / 100
                )
                + 5
            )
            * self.nature.value[4]
        )  # speed

    def apply_modifier(self, modifier: list):
        x = range(1, 6)
        for y in x:
            if modifier[y - 1] > 0:
                self.stats[y] = round(self.stats[y] * ((2 + modifier[y - 1]) / 2))
            if modifier[y - 1] < 0:
                self.stats[y] = round(self.stats[y] * (2 / (2 - modifier[y - 1])))

    @classmethod
    def get_pokemon(cls, name, game):
        info = get_less_pokemon_info_by_name(game, name)
        stats = [j for j in info["stats"].values()]
        return cls(
            name, info["id"], info["abilities"], info["moves"], info["typing"], stats
        )


def get_target_mult(move: dict, info: dict) -> int:
    match (move["target"]):
        case "all-other-pokemon":
            if (info["enemies"] + info["allies"]) > 1:
                return 0.5
        case "all-opponents":
            if info["enemies"] > 1:
                return 0.5
    return 1


def type_chart_gen5(att_type: str, def_types: list[str]) -> float:
    with open("files/type_chart_5.json", "r") as file:
        type_data = json.load(file)
    row = type_data[att_type]
    if len(def_types) < 2:
        multiplier = row.get(def_types[0], 1)
    else:
        multiplier = row.get(def_types[0], 1)
        multiplier *= row.get(def_types[1], 1)
    return multiplier


def type_chart_gen6(att_type: str, def_types: list[str]) -> float:
    with open("files/type_chart_6.json", "r") as file:
        type_data = json.load(file)
    row = type_data[att_type]
    if len(def_types) < 2:
        multiplier = row.get(def_types[0], 1)
    else:
        multiplier = row.get(def_types[0], 1)
        multiplier *= row.get(def_types[1], 1)
    return multiplier


def weather_damage(defender: Pokemon, weather: str) -> bool:
    pairs = {"sand": ["rock", "ground", "steel"], "hail": ["ice"]}
    if weather in pairs.keys():
        for type in defender.types:
            if type not in pairs[weather]:
                return True
    return False


def item_check_attacker_gen5(attacker: Pokemon, defender: Pokemon = None, move=None):
    match (attacker.item):
        case "life-orb":
            return 1.3
        case "expert-belt":
            if (defender and move) and type_chart_gen5(
                move["type"], defender.types
            ) > 1:
                return 1.2
            return 1
        case "muscle-band":
            if move["category"] == "physical":
                move["power"] *= 1.1
                return 1
        case _:
            return 1


def item_check_defender_gen5(defender: Pokemon, move=None):
    match (defender.item):
        case "babiri-berry":
            if (
                (defender and move)
                and move["type"] == "steel"
                and type_chart_gen5(move["type"], defender.types) > 1
            ):
                return 0.5
            return 1
        case "charti-berry":
            if (
                (defender and move)
                and move["type"] == "rock"
                and type_chart_gen5(move["type"], defender.types) > 1
            ):
                return 0.5
            return 1
        case "chilan-berry":
            if (defender and move) and move["type"] == "normal":
                return 0.5
            return 1
        case "chople-berry":
            if (
                (defender and move)
                and move["type"] == "fighting"
                and type_chart_gen5(move["type"], defender.types) > 1
            ):
                return 0.5
            return 1
        case "coba-berry":
            if (
                (defender and move)
                and move["type"] == "flying"
                and type_chart_gen5(move["type"], defender.types) > 1
            ):
                return 0.5
            return 1
        case "colbur-berry":
            if (
                (defender and move)
                and move["type"] == "dark"
                and type_chart_gen5(move["type"], defender.types) > 1
            ):
                return 0.5
            return 1
        case "haban-berry":
            if (
                (defender and move)
                and move["type"] == "dragon"
                and type_chart_gen5(move["type"], defender.types) > 1
            ):
                return 0.5
            return 1
        case "kasib-berry":
            if (
                (defender and move)
                and move["type"] == "ghost"
                and type_chart_gen5(move["type"], defender.types) > 1
            ):
                return 0.5
            return 1
        case "kebia-berry":
            if (
                (defender and move)
                and move["type"] == "poison"
                and type_chart_gen5(move["type"], defender.types) > 1
            ):
                return 0.5
            return 1
        case "occa-berry":
            if (
                (defender and move)
                and move["type"] == "fire"
                and type_chart_gen5(move["type"], defender.types) > 1
            ):
                return 0.5
            return 1
        case "passho-berry":
            if (
                (defender and move)
                and move["type"] == "water"
                and type_chart_gen5(move["type"], defender.types) > 1
            ):
                return 0.5
            return 1
        case "payapa-berry":
            if (
                (defender and move)
                and move["type"] == "psychic"
                and type_chart_gen5(move["type"], defender.types) > 1
            ):
                return 0.5
            return 1
        case "rindo-berry":
            if (
                (defender and move)
                and move["type"] == "grass"
                and type_chart_gen5(move["type"], defender.types) > 1
            ):
                return 0.5
            return 1
        case "shuca-berry":
            if (
                (defender and move)
                and move["type"] == "ground"
                and type_chart_gen5(move["type"], defender.types) > 1
            ):
                return 0.5
            return 1
        case "tanga-berry":
            if (
                (defender and move)
                and move["type"] == "bug"
                and type_chart_gen5(move["type"], defender.types) > 1
            ):
                return 0.5
            return 1
        case "wacan-berry":
            if (
                (defender and move)
                and move["type"] == "electric"
                and type_chart_gen5(move["type"], defender.types) > 1
            ):
                return 0.5
            return 1
        case "yache-berry":
            if (
                (defender and move)
                and move["type"] == "ice"
                and type_chart_gen5(move["type"], defender.types) > 1
            ):
                return 0.5
            return 1
        case "assault-vest":
            defender.stats[4] *= 1.5
            return 1
        case _:
            return 1
