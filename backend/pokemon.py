import json
from math import floor
from enum import Enum
from .data import get_less_pokemon_info_by_name, get_eviolite_validness
from .item import Item

punch_list = [
    "comet-punch",
    "mega-punch",
    "fire-punch",
    "ice-punch",
    "thunder-punch",
    "dizzy-punch",
    "mach-punch",
    "dynamic-punch",
    "focus-punch",
    "meteor-mash",
    "shadow-punch",
    "sky-uppercut",
    "hammer-arm",
    "drain-punch",
    "bullet-punch",
    "power-up-punch",
    "ice-hammer",
    "plasma-fists",
    "double-iron-bash",
    "wicked-blow",
    "surging-strikes",
    "headlong-rush",
    "jet-punch",
    "rage-fist",
    "double-shock",
]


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
        self.item: Item = Item("master-ball")
        self.status: str = "none"
        self.stats: list = [1, 1, 1, 1, 1, 1]
        self.statmods: list = [0, 0, 0, 0, 0]
        self.update()
        self.currenthp: int = self.stats[0]

    def __str__(self):
        return f"------------------------------\nName:\t\t{self.name}\nDex:\t\t{self.dex}\nLevel:\t\t{self.level}\nAbilities:\t{self.abilities}\nMoves:\t\t{self.moves}\nTyping:\t\t{self.types}\nStats:\t\t{self.stats}\nCurrent HP:\t{self.currenthp}/{self.stats[0]}\nItem:\t\t{self.item.name}\n------------------------------"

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
        self.statmods = modifier
        x = range(1, 6)
        for y in x:
            if self.statmods[y - 1] > 0:
                self.stats[y] = round(self.stats[y] * ((2 + self.statmods[y - 1]) / 2))
            if self.statmods[y - 1] < 0:
                self.stats[y] = round(self.stats[y] * (2 / (2 - self.statmods[y - 1])))

    @classmethod
    def get_pokemon(cls, name, game):
        info = get_less_pokemon_info_by_name(game, name)
        stats = [j for j in info["stats"].values()]
        return cls(
            name, info["id"], info["abilities"], info["moves"], info["typing"], stats
        )

    def reset_hp(self):
        self.currenthp = self.stats[0]

    def give_item(self, name):
        self.item = Item(name)


def get_target_mult(move: dict, info: dict) -> int:
    match (move["target"]):
        case "all-other-pokemon":
            if (info["enemies"] + info["allies"]) > 1:
                return 0.5
        case "all-opponents":
            if info["enemies"] > 1:
                return 0.5
    return 1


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


def weather_damage(defender: Pokemon, weather: str) -> bool:
    pairs = {"sand": ["rock", "ground", "steel"], "hail": ["ice"]}
    if weather in pairs.keys():
        for type in defender.types:
            if type not in pairs[weather]:
                return True
    return False


def item_check_attacker_gen5(
    attacker: Pokemon,
    defender: Pokemon = None,
    move: dict = None,
    version_id: int = None,
):
    match (attacker.item.name):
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
                move["power"] = round(move["power"] * 1.1)
            return 1
        case "wise-glasses":
            if move["category"] == "special":
                move["power"] = round(move["power"] * 1.1)
            return 1
        case "punching-glove":
            if move["name"] in punch_list:
                move["power"] = round(move["power"] * 1.1)
            return 1
        case "wellspring-mask":
            if attacker.name == "ogerpon":
                attacker.types = ["grass", "water"]
            return 1
        case "hearthflame-mask":
            if attacker.name == "ogerpon":
                attacker.types = ["grass", "fire"]
            return 1
        case "cornerstone-mask":
            if attacker.name == "ogerpon":
                attacker.types = ["grass", "rock"]
            return 1
        case "teal-mask":
            if attacker.name == "ogerpon":
                attacker.types = ["grass"]
            return 1
        case "choice_band":
            attacker.stats[1] = round(attacker.stats[1] * 1.5)
            return 1
        case "choice_scarf":
            attacker.stats[5] = round(attacker.stats[5] * 1.5)
            return 1
        case "choice_specs":
            attacker.stats[3] = round(attacker.stats[3] * 1.5)
            return 1
        case "iron-ball":
            attacker.stats[5] = round(attacker.stats[5] * 0.5)
            return 1
        case "flame-plate":
            if attacker.name == "arceus":
                attacker.types = ["fire"]
            if move["name"] == "judgement":
                move["type"] == ["fire"]
            if move["type"] == "fire":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "zap-plate":
            if attacker.name == "arceus":
                attacker.types = ["electric"]
            if move["name"] == "judgement":
                move["type"] == ["electric"]
            if move["type"] == "electric":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "meadow-plate":
            if attacker.name == "arceus":
                attacker.types = ["grass"]
            if move["name"] == "judgement":
                move["type"] == ["grass"]
            if move["type"] == "grass":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "icicle-plate":
            if attacker.name == "arceus":
                attacker.types = ["ice"]
            if move["name"] == "judgement":
                move["type"] == ["ice"]
            if move["type"] == "ice":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "fist-plate":
            if attacker.name == "arceus":
                attacker.types = ["fighting"]
            if move["name"] == "judgement":
                move["type"] == ["fighting"]
            if move["type"] == "fighting":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "toxic-plate":
            if attacker.name == "arceus":
                attacker.types = ["poison"]
            if move["name"] == "judgement":
                move["type"] == ["poison"]
            if move["type"] == "poison":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "earth-plate":
            if attacker.name == "arceus":
                attacker.types = ["ground"]
            if move["name"] == "judgement":
                move["type"] == ["ground"]
            if move["type"] == "ground":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "sky-plate":
            if attacker.name == "arceus":
                attacker.types = ["flying"]
            if move["name"] == "judgement":
                move["type"] == ["flying"]
            if move["type"] == "flying":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "mind-plate":
            if attacker.name == "arceus":
                attacker.types = ["psychic"]
            if move["name"] == "judgement":
                move["type"] == ["psychic"]
            if move["type"] == "psychic":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "insect-plate":
            if attacker.name == "arceus":
                attacker.types = ["bug"]
            if move["name"] == "judgement":
                move["type"] == ["bug"]
            if move["type"] == "bug":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "stone-plate":
            if attacker.name == "arceus":
                attacker.types = ["rock"]
            if move["name"] == "judgement":
                move["type"] == ["rock"]
            if move["type"] == "rock":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "spooky-plate":
            if attacker.name == "arceus":
                attacker.types = ["ghost"]
            if move["name"] == "judgement":
                move["type"] == ["ghost"]
            if move["type"] == "ghost":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "draco-plate":
            if attacker.name == "arceus":
                attacker.types = ["dragon"]
            if move["name"] == "judgement":
                move["type"] == ["dragon"]
            if move["type"] == "dragon":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "dread-plate":
            if attacker.name == "arceus":
                attacker.types = ["dark"]
            if move["name"] == "judgement":
                move["type"] == ["dark"]
            if move["type"] == "dark":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "iron-plate":
            if attacker.name == "arceus":
                attacker.types = ["steel"]
            if move["name"] == "judgement":
                move["type"] == ["steel"]
            if move["type"] == "steel":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "pixie-plate":
            if attacker.name == "arceus":
                attacker.types = ["fairy"]
            if move["name"] == "judgement":
                move["type"] == ["fairy"]
            if move["type"] == "fairy":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "blank-plate":
            if attacker.name == "arceus":
                attacker.types = ["normal"]
            if move["name"] == "judgement":
                move["type"] == ["normal"]
            if move["type"] == "normal":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "adamant-orb":
            if attacker.name == "dialga" and (move["type"] == "dragon" or "steel"):
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "lustrous-orb":
            if attacker.name == "palkia" and (move["type"] == "dragon" or "water"):
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "soul-dew":
            if attacker.name == "latias" or "latios":
                if version_id < 27:
                    attacker.stats[1] = round(attacker.stats[1] * 1.5)
                    attacker.stats[3] = round(attacker.stats[3] * 1.5)
                else:
                    if move["type"] == "dragon" or "psychic":
                        move["power"] = round(move["power"] * 1.2)
            return 1
        case "deep-sea-tooth":
            if attacker.name == "clamperl":
                attacker.stats[3] = round(attacker.stats[3] * 2)
            return 1
        case "light-ball":
            if attacker.name == "pikachu":
                attacker.stats[1] = round(attacker.stats[1] * 2)
                attacker.stats[3] = round(attacker.stats[3] * 2)
            return 1
        case "thick-club":
            if attacker.name == "cubone" or "marowak":
                attacker.stats[1] = round(attacker.stats[1] * 2)
            return 1
        case "griseous-orb":
            if attacker.name == "giratina" and move["type"] == "dragon" or "ghost":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "douse-drive":
            if attacker.name == "genesect" and move["name"] == "techno-blast":
                move["type"] = "water"
            return 1
        case "shock-drive":
            if attacker.name == "genesect" and move["name"] == "techno-blast":
                move["type"] = "electric"
            return 1
        case "burn-drive":
            if attacker.name == "genesect" and move["name"] == "techno-blast":
                move["type"] = "fire"
            return 1
        case "chill-drive":
            if attacker.name == "genesect" and move["name"] == "techno-blast":
                move["type"] = "ice"
            return 1
        case "silver-powder":
            if move["type"] == "bug":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "metal-coat":
            if move["type"] == "steel":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "soft-sand":
            if move["type"] == "ground":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "hard-stone":
            if move["type"] == "rock":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "miracle-seed":
            if move["type"] == "grass":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "black-glasses":
            if move["type"] == "dark":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "black-belt":
            if move["type"] == "fighting":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "magnet":
            if move["type"] == "electric":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "mystic-water":
            if move["type"] == "water":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "sharp-beak":
            if move["type"] == "flying":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "poison-barb":
            if move["type"] == "poison":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "never-melt-ice":
            if move["type"] == "ice":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "spell-tag":
            if move["type"] == "ghost":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "twisted-spoon":
            if move["type"] == "psychic":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "charcoal":
            if move["type"] == "fire":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "dragon-fang":
            if move["type"] == "dragon":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "silk-scarf":
            if move["type"] == "normal":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "fairy-feather":
            if move["type"] == "fairy":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "sea-incense":
            if move["type"] == "water":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "wave-incense":
            if move["type"] == "water":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "odd-incense":
            if move["type"] == "psychic":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "rock-incense":
            if move["type"] == "rock":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "rose-incense":
            if move["type"] == "grass":
                move["power"] = round(move["power"] * 1.2)
            return 1
        case "fire-gem":
            if move["type"] == "fire":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "water-gem":
            if move["type"] == "water":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "electric-gem":
            if move["type"] == "electric":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "grass-gem":
            if move["type"] == "grass":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "ice-gem":
            if move["type"] == "ice":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "fighting-gem":
            if move["type"] == "fighting":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "poison-gem":
            if move["type"] == "poison":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "ground-gem":
            if move["type"] == "ground":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "flying-gem":
            if move["type"] == "flying":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "psychic-gem":
            if move["type"] == "psychic":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "bug-gem":
            if move["type"] == "bug":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "rock-gem":
            if move["type"] == "rock":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "ghost-gem":
            if move["type"] == "ghost":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "dark-gem":
            if move["type"] == "dark":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "steel-gem":
            if move["type"] == "steel":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "dragon-gem":
            if move["type"] == "dragon":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "normal-gem":
            if move["type"] == "normal":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "fairy-gem":
            if move["type"] == "fairy":
                if version_id < 23:
                    move["power"] = round(move["power"] * 1.5)
                else:
                    move["power"] = round(move["power"] * 1.3)
            return 1
        case "fighting-memory":
            if attacker.name == "silvally":
                attacker.types = ["fighting"]
            if move["name"] == "multi-attack":
                move["type"] = "fighting"
            return 1
        case "flying-memory":
            if attacker.name == "silvally":
                attacker.types = ["flying"]
            if move["name"] == "multi-attack":
                move["type"] = "flying"
            return 1
        case "poison-memory":
            if attacker.name == "silvally":
                attacker.types = ["poison"]
            if move["name"] == "multi-attack":
                move["type"] = "poison"
            return 1
        case "ground-memory":
            if attacker.name == "silvally":
                attacker.types = ["ground"]
            if move["name"] == "multi-attack":
                move["type"] = "ground"
            return 1
        case "rock-memory":
            if attacker.name == "silvally":
                attacker.types = ["rock"]
            if move["name"] == "multi-attack":
                move["type"] = "rock"
            return 1
        case "bug-memory":
            if attacker.name == "silvally":
                attacker.types = ["bug"]
            if move["name"] == "multi-attack":
                move["type"] = "bug"
            return 1
        case "ghost-memory":
            if attacker.name == "silvally":
                attacker.types = ["ghost"]
            if move["name"] == "multi-attack":
                move["type"] = "ghost"
            return 1
        case "steel-memory":
            if attacker.name == "silvally":
                attacker.types = ["steel"]
            if move["name"] == "multi-attack":
                move["type"] = "steel"
            return 1
        case "fire-memory":
            if attacker.name == "silvally":
                attacker.types = ["fire"]
            if move["name"] == "multi-attack":
                move["type"] = "fire"
            return 1
        case "water-memory":
            if attacker.name == "silvally":
                attacker.types = ["water"]
            if move["name"] == "multi-attack":
                move["type"] = "water"
            return 1
        case "grass-memory":
            if attacker.name == "silvally":
                attacker.types = ["grass"]
            if move["name"] == "multi-attack":
                move["type"] = "grass"
            return 1
        case "electric-memory":
            if attacker.name == "silvally":
                attacker.types = ["electric"]
            if move["name"] == "multi-attack":
                move["type"] = "electric"
            return 1
        case "psychic-memory":
            if attacker.name == "silvally":
                attacker.types = ["psychic"]
            if move["name"] == "multi-attack":
                move["type"] = "psychic"
            return 1
        case "ice-memory":
            if attacker.name == "silvally":
                attacker.types = ["ice"]
            if move["name"] == "multi-attack":
                move["type"] = "ice"
            return 1
        case "dragon-memory":
            if attacker.name == "silvally":
                attacker.types = ["dragon"]
            if move["name"] == "multi-attack":
                move["type"] = "dragon"
            return 1
        case "dark-memory":
            if attacker.name == "silvally":
                attacker.types = ["dark"]
            if move["name"] == "multi-attack":
                move["type"] = "dark"
            return 1
        case "fairy-memory":
            if attacker.name == "silvally":
                attacker.types = ["fairy"]
            if move["name"] == "multi-attack":
                move["type"] = "fairy"
            return 1
        case _:
            return 1


def item_check_defender_gen5(defender: Pokemon, move=None, version=None):
    match (defender.item.name):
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
        case "roseli-berry":
            if (
                (defender and move)
                and move["type"] == "fairy"
                and type_chart_gen5(move["type"], defender.types) > 1
            ):
                return 0.5
            return 1
        case "assault-vest":
            defender.stats[4] = round(defender.stats[4] * 1.5)
            return 1
        case "eviolite":
            if get_eviolite_validness(defender.name):
                defender.stats[2] = round(defender.stats[2] * 1.5)
                defender.stats[4] = round(defender.stats[4] * 1.5)
            return 1
        case "air-balloon":
            if move["type"] == "ground":
                return 0
        case "ring-target":
            for type in defender.types:
                if type_chart_gen5(move["type"], list(type)) == 0:
                    defender.types.remove(type)
            return 1
        case "wellspring-mask":
            if defender.name == "ogerpon":
                defender.types = ["grass", "water"]
            return 1
        case "hearthflame-mask":
            if defender.name == "ogerpon":
                defender.types = ["grass", "fire"]
            return 1
        case "cornerstone-mask":
            if defender.name == "ogerpon":
                defender.types = ["grass", "rock"]
            return 1
        case "teal-mask":
            if defender.name == "ogerpon":
                defender.types = ["grass"]
            return 1
        case "iron-ball":
            defender.stats[5] = round(defender.stats[5] * 0.5)
            return 1
        case "choice_scarf":
            defender.stats[5] = round(defender.stats[5] * 1.5)
            return 1
        case "choice_band":
            defender.stats[1] = round(defender.stats[1] * 1.5)
            return 1
        case "choice_specs":
            defender.stats[3] = round(defender.stats[3] * 1.5)
            return 1
        case "flame-plate":
            if defender.name == "arceus":
                defender.types = ["fire"]
            return 1
        case "zap-plate":
            if defender.name == "arceus":
                defender.types = ["electric"]
            return 1
        case "meadow-plate":
            if defender.name == "arceus":
                defender.types = ["grass"]
            return 1
        case "icicle-plate":
            if defender.name == "arceus":
                defender.types = ["ice"]
            return 1
        case "fist-plate":
            if defender.name == "arceus":
                defender.types = ["fighting"]
            return 1
        case "toxic-plate":
            if defender.name == "arceus":
                defender.types = ["poison"]
            return 1
        case "earth-plate":
            if defender.name == "arceus":
                defender.types = ["ground"]
            return 1
        case "sky-plate":
            if defender.name == "arceus":
                defender.types = ["flying"]
            return 1
        case "mind-plate":
            if defender.name == "arceus":
                defender.types = ["psychic"]
            return 1
        case "insect-plate":
            if defender.name == "arceus":
                defender.types = ["bug"]
            return 1
        case "stone-plate":
            if defender.name == "arceus":
                defender.types = ["rock"]
            return 1
        case "spooky-plate":
            if defender.name == "arceus":
                defender.types = ["ghost"]
            return 1
        case "draco-plate":
            if defender.name == "arceus":
                defender.types = ["dragon"]
            return 1
        case "dread-plate":
            if defender.name == "arceus":
                defender.types = ["dark"]
            return 1
        case "iron-plate":
            if defender.name == "arceus":
                defender.types = ["steel"]
            return 1
        case "pixie-plate":
            if defender.name == "arceus":
                defender.types = ["fairy"]
            return 1
        case "blank-plate":
            if defender.name == "arceus":
                defender.types = ["normal"]
            return 1
        case "deep-sea-scale":
            if defender.name == "clamperl":
                defender.stats[4] = round(defender.stats[4] * 2)
        case _:
            return 1
