from math import floor
from .pokemon import *
from .item_check import item_check_attacker_gen5, item_check_defender_gen5
from .item import type_chart_gen5, type_chart_gen6
from .data import (
    get_move_info,
    get_group_id_by_game,
)


def print_damage3_dict():
    return [
        {"key": "burn", "type": bool},
        {"key": "reflect", "type": bool},
        {"key": "light", "type": bool},
        {"key": "double", "type": bool},
        {"key": "flashfire", "type": bool},
        {"key": "weather", "type": str, "options": ["sun", "rain", "sand", "hail"]},
        {"key": "stockpile", "type": int, "options": range(0, 4)},
        {"key": "crit", "type": bool},
        {"key": "doubledamage", "type": bool},
        {"key": "charge", "type": bool},
        {"key": "helpinghand", "type": bool},
        {"key": "enemies", "type": int, "options": [1, 2]},
        {"key": "allies", "type": int, "options": [0, 1]},
        {
            "key": "mod_a",
            "type": [int],
            "options": {"length": 5, "range": range(-6, 7)},
        },
        {
            "key": "mod_d",
            "type": [int],
            "options": {"length": 5, "range": range(-6, 7)},
        },
    ]


def damage_gen3(
    attacker: Pokemon, defender: Pokemon, move_name: str, game: str, info: dict = {}
) -> tuple[float, float] | int:
    """
    Returns the damage range.

    Args:
        attacker (Pokemon): The attacking Pokemon.
        defender (Pokemon): The defending Pokemon.
        move_name (str): Name of the move used.
        game (str): Name of the game.
        info (dict): Battle modifiers. Supported keys:
            burn (bool): Attacker is burned.
            reflect (bool): Reflect is active.
            light (bool): Light Screen is active.
            double (bool): Double battle.
            flashfire (bool): Flash Fire ability is active.
            weather (str): Which weather is active.
            stockpile (int): Number of Stockpile stacks.
            crit (bool): Attack is a critical hit.
            doubledamage (bool): Double damage is active.
            charge (bool): Charge is active.
            helpinghand (bool): Helping Hand is active.
            enemies (int): Number of enemies.
            allies (int): Number of allies.
            mod_a [int]: Number of Stat boosts of the attacker. (atk, def, spatk, spdef, speed) each number between -6 and 6
            mod_d [int]: Number of Stat boosts of the defender. (atk, def, spatk, spdef, speed) each number between -6 and 6
    Returns:
        tuple: Min and Max damage
    """
    attacker.update()
    defender.update()
    move = get_move_info(move_name, get_group_id_by_game(game))
    if move["power"] == None or 0:
        return 0
    if "double" not in info.keys():
        info["double"] = False
    attacker_item = item_check_attacker_gen5(attacker, defender, move)
    defender_item = item_check_defender_gen5(defender, move)
    if info["double"]:
        state_info = get_info_gen_3_doubles(attacker, defender, info, move)
        if move["category"] == "physical":
            damage_high: float = (
                (
                    (
                        (2 * attacker.level / 5 + 2)
                        * move["power"]
                        * attacker.stats[1]
                        / defender.stats[2]
                        / 50
                    )
                    * state_info["burn"]
                    * state_info["reflect"]
                    * state_info["targets"]
                    * state_info["weather"]
                    * state_info["flashfire"]
                    + 2
                )
                * state_info["stockpile"]
                * state_info["crit"]
                * state_info["doubledamage"]
                * state_info["charge"]
                * state_info["helpinghand"]
                * state_info["stab"]
                * type_chart_gen5(move["type"], defender.types)
                * attacker_item
                * defender_item
            )
            damage_low: float = damage_high * 0.85
        else:
            damage_high: float = (
                (
                    (
                        (2 * attacker.level / 5 + 2)
                        * move["power"]
                        * attacker.stats[3]
                        / defender.stats[4]
                        / 50
                    )
                    * state_info["burn"]
                    * state_info["light"]
                    * state_info["targets"]
                    * state_info["weather"]
                    * state_info["flashfire"]
                    + 2
                )
                * state_info["stockpile"]
                * state_info["crit"]
                * state_info["doubledamage"]
                * state_info["charge"]
                * state_info["helpinghand"]
                * state_info["stab"]
                * type_chart_gen5(move["type"], defender.types)
                * attacker_item
                * defender_item
            )
            damage_low: float = damage_high * 0.85
    else:
        state_info = get_info_gen_3(attacker, defender, info, move)
        if move["category"] == "physical":
            damage_high: float = (
                (
                    (
                        (2 * attacker.level / 5 + 2)
                        * move["power"]
                        * attacker.stats[1]
                        / defender.stats[2]
                        / 50
                    )
                    * state_info["burn"]
                    * state_info["reflect"]
                    * state_info["weather"]
                    * state_info["flashfire"]
                    + 2
                )
                * state_info["stockpile"]
                * state_info["crit"]
                * state_info["doubledamage"]
                * state_info["charge"]
                * state_info["stab"]
                * type_chart_gen5(move["type"], defender.types)
                * attacker_item
                * defender_item
            )
            damage_low: float = damage_high * 0.85
        else:
            damage_high: float = (
                (
                    (
                        (2 * attacker.level / 5 + 2)
                        * move["power"]
                        * attacker.stats[3]
                        / defender.stats[4]
                        / 50
                    )
                    * state_info["burn"]
                    * state_info["light"]
                    * state_info["weather"]
                    * state_info["flashfire"]
                    + 2
                )
                * state_info["stockpile"]
                * state_info["crit"]
                * state_info["doubledamage"]
                * state_info["charge"]
                * state_info["stab"]
                * type_chart_gen5(move["type"], defender.types)
                * attacker_item
                * defender_item
            )
            damage_low: float = damage_high * 0.85
    return floor(damage_low / defender.stats[0] * 100), floor(
        damage_high / defender.stats[0] * 100
    )


def get_info_gen_3(attacker: Pokemon, defender: Pokemon, info: dict, move: dict):
    List = [
        "burn",
        "reflect",
        "light",
        "flashfire",
        "weather",
        "stockpile",
        "crit",
        "doubledamage",
        "charge",
        "stab",
        "mod_a",
        "mod_d",
    ]
    for x in List:
        if x not in info.keys():
            info[x] = False
    damage_info: dict = {}
    if info["burn"]:
        if move["category"] == "physical":
            damage_info["burn"] = 0.5
        else:
            damage_info["burn"] = 1
    else:
        damage_info["burn"] = 1
    if info["reflect"]:
        damage_info["reflect"] = 0.5
    else:
        damage_info["reflect"] = 1
    if info["light"]:
        damage_info["light"] = 0.5
    else:
        damage_info["light"] = 1
    if info["flashfire"]:
        if move["type"] == "fire":
            damage_info["flashfire"] = 1.5
        else:
            damage_info["flashfire"] = 1
    else:
        damage_info["flashfire"] = 1
    damage_info["weather"] = weather_calc_gen3(info["weather"], move)
    damage_info["stockpile"] = info["stockpile"]
    if info["stockpile"] == False:
        damage_info["stockpile"] = 1
    if info["crit"]:
        damage_info["crit"] = 2
    else:
        damage_info["crit"] = 1
    if info["doubledamage"]:
        damage_info["doubledamage"] = 2
    else:
        damage_info["doubledamage"] = 1
    if info["charge"]:
        if move["type"] == "electric":
            damage_info["charge"] = 2
        else:
            damage_info["charge"] = 1
    else:
        damage_info["charge"] = 1
    if move["type"] in attacker.types:
        damage_info["stab"] = 1.5
    else:
        damage_info["stab"] = 1
    if info["mod_a"]:
        attacker.apply_modifier(info["mod_a"])
    else:
        attacker.apply_modifier([0, 0, 0, 0, 0])
    if info["mod_d"]:
        defender.apply_modifier(info["mod_d"])
    else:
        defender.apply_modifier([0, 0, 0, 0, 0])
    return damage_info


def get_info_gen_3_doubles(
    attacker: Pokemon, defender: Pokemon, info: dict, move: dict
):
    List = [
        "burn",
        "reflect",
        "light",
        "flashfire",
        "weather",
        "stockpile",
        "crit",
        "doubledamage",
        "charge",
        "stab",
        "enemies",
        "allies",
        "helpinghand",
        "mod_a",
        "mod_d",
    ]
    for x in List:
        if x not in info.keys():
            info[x] = False
    damage_info: dict = {}
    if info["burn"]:
        if move["category"] == "physical":
            damage_info["burn"] = 0.5
        else:
            damage_info["burn"] = 1
    else:
        damage_info["burn"] = 1
    if info["reflect"]:
        if info["crit"]:
            damage_info["reflect"] = 1
        else:
            damage_info["reflect"] = 0.67
    else:
        damage_info["reflect"] = 1
    if info["light"]:
        if info["crit"]:
            damage_info["light"] = 1
        else:
            damage_info["light"] = 0.67
    else:
        damage_info["light"] = 1
    damage_info["targets"] = get_target_mult(move, info)
    if info["flashfire"]:
        if move["type"] == "fire":
            damage_info["flashfire"] = 1.5
        else:
            damage_info["flashfire"] = 1
    else:
        damage_info["flashfire"] = 1
    damage_info["weather"] = weather_calc_gen3(info["weather"], move)
    damage_info["stockpile"] = info["stockpile"]
    if info["stockpile"] == False:
        damage_info["stockpile"] = 1
    if info["crit"]:
        damage_info["crit"] = 2
    else:
        damage_info["crit"] = 1
    if info["doubledamage"]:
        damage_info["doubledamage"] = 2
    else:
        damage_info["doubledamage"] = 1
    if info["charge"]:
        if move["type"] == "electric":
            damage_info["charge"] = 2
        else:
            damage_info["charge"] = 1
    else:
        damage_info["charge"] = 1
    if info["helpinghand"]:
        damage_info["helpinghand"] = 1.5
    else:
        damage_info["helpinghand"] = 1
    if move["type"] in attacker.types:
        damage_info["stab"] = 1.5
    else:
        damage_info["stab"] = 1
    if info["mod_a"]:
        attacker.apply_modifier(info["mod_a"])
    else:
        attacker.apply_modifier([0, 0, 0, 0, 0])
    if info["mod_d"]:
        defender.apply_modifier(info["mod_d"])
    else:
        defender.apply_modifier([0, 0, 0, 0, 0])
    return damage_info


def weather_calc_gen3(weather: str, move: dict) -> int:
    match (weather):
        case "sun":
            if move["type"] == "fire":
                return 1.5
            if move["type"] == "water":
                return 0.5
            return 1
        case "rain":
            if move["type"] == "water":
                return 1.5
            if move["type"] == "fire":
                return 0.5
            return 1
        case _:
            return 1


if __name__ == "__main__":
    # pokemon_1 = Pokemon.get_pokemon('snorlax', 'emerald')
    # pokemon_1.level = 75
    # pokemon_1.update()
    # print(pokemon_1)
    # pokemon_2 = Pokemon.get_pokemon("mewtwo", 'emerald')
    # print(pokemon_2)
    # pokemon_3 = Pokemon.get_pokemon('shiftry', 'emerald')
    # print(pokemon_3)
    # print(damage_gen3(pokemon_2, pokemon_3, 'fire-blast', 'emerald'))
    tester_1 = Pokemon.get_pokemon("snorlax", "emerald")
    tester_2 = Pokemon.get_pokemon("mewtwo", "emerald")
    tester_3 = Pokemon.get_pokemon("pidgey", "emerald")
    tester_4 = Pokemon.get_pokemon("onix", "emerald")
    print(damage_gen3(tester_1, tester_2, "snarl", "emerald"))
    print(
        damage_gen3(
            tester_1, tester_2, "snarl", "emerald", {"double": True, "enemies": 2}
        )
    )
    print(damage_gen3(tester_2, tester_3, "fire-punch", "emerald"))
    print(damage_gen3(tester_2, tester_3, "thunder-punch", "emerald"))
    print(damage_gen3(tester_2, tester_4, "snarl", "emerald"))
    print(damage_gen3(tester_2, tester_4, "snarl", "emerald", {"weather": "sand"}))
