import pytest
from backend import Pokemon, damage_gen4
from backend.data import *
import sys

relaxo = Pokemon.get_pokemon("snorlax", "platinum")
mewtwo = Pokemon.get_pokemon("mewtwo", "platinum")
taubsi = Pokemon.get_pokemon("pidgey", "platinum")


def gen_4_double_battle_drop(attacker, defender):
    single_low, single_high = damage_gen4(attacker, defender, "surf", "platinum")
    double_low, double_high = damage_gen4(
        attacker, defender, "surf", "platinum", {"double": True, "enemies": 2}
    )
    return single_low, single_high, double_low, double_high


def test_gen_4_double_battle_drop():
    single_low, single_high, double_low, double_high = gen_4_double_battle_drop(
        relaxo, mewtwo
    )
    assert single_low > double_low and single_high > double_high


def gen_4_type_chart(attacker, defender):
    effective_low, effective_high = damage_gen4(
        attacker, defender, "fire-punch", "platinum"
    )
    supereffective_low, supereffective_high = damage_gen4(
        attacker, defender, "thunder-punch", "platinum"
    )
    return effective_low, effective_high, supereffective_low, supereffective_high


def test_gen_4_type_chart():
    effective_low, effective_high, supereffective_low, supereffective_high = (
        gen_4_type_chart(mewtwo, taubsi)
    )
    assert effective_low < supereffective_low and effective_high < supereffective_high


def gen_4_weather(attacker, defender):
    no_low, no_high = damage_gen4(attacker, defender, "fire-punch", "platinum")
    sun_low, sun_high = damage_gen4(
        attacker, defender, "fire-punch", "platinum", {"weather": "sun"}
    )
    rain_low, rain_high = damage_gen4(
        attacker, defender, "fire-punch", "platinum", {"weather": "rain"}
    )
    return no_low, no_high, sun_low, sun_high, rain_low, rain_high


def test_gen_4_weather():
    no_low, no_high, sun_low, sun_high, rain_low, rain_high = gen_4_weather(
        mewtwo, taubsi
    )
    assert rain_low < no_low < sun_low and rain_high < no_high < sun_high


def gen_4_modifier(attacker, defender):
    single_low, single_high = damage_gen4(attacker, defender, "surf", "platinum")
    double_low, double_high = damage_gen4(
        attacker, defender, "surf", "platinum", {"mod_d": [0, 0, 0, 4, 0]}
    )
    return single_low, single_high, double_low, double_high


def test_gen_4_modifier():
    single_low, single_high, double_low, double_high = gen_4_modifier(relaxo, mewtwo)
    assert single_low > double_low and single_high > double_high
