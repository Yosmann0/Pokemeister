import pytest
from backend import Pokemon, damage_gen5
from backend.data import *
import sys

relaxo = Pokemon.get_pokemon("snorlax", "black-2")
mewtwo = Pokemon.get_pokemon("mewtwo", "black-2")
taubsi = Pokemon.get_pokemon("pidgey", "black-2")


def gen_5_double_battle_drop(attacker, defender):
    single_low, single_high = damage_gen5(attacker, defender, "surf", "black-2")
    double_low, double_high = damage_gen5(
        attacker, defender, "surf", "black-2", {"double": True, "enemies": 2}
    )
    return single_low, single_high, double_low, double_high


def test_gen_5_double_battle_drop():
    single_low, single_high, double_low, double_high = gen_5_double_battle_drop(
        relaxo, mewtwo
    )
    assert single_low > double_low and single_high > double_high


def gen_5_type_chart(attacker, defender):
    effective_low, effective_high = damage_gen5(
        attacker, defender, "fire-punch", "black-2"
    )
    supereffective_low, supereffective_high = damage_gen5(
        attacker, defender, "thunder-punch", "black-2"
    )
    return effective_low, effective_high, supereffective_low, supereffective_high


def test_gen_5_type_chart():
    effective_low, effective_high, supereffective_low, supereffective_high = (
        gen_5_type_chart(mewtwo, taubsi)
    )
    assert effective_low < supereffective_low and effective_high < supereffective_high


def gen_5_weather(attacker, defender):
    no_low, no_high = damage_gen5(attacker, defender, "fire-punch", "black-2")
    sun_low, sun_high = damage_gen5(
        attacker, defender, "fire-punch", "black-2", {"weather": "sun"}
    )
    rain_low, rain_high = damage_gen5(
        attacker, defender, "fire-punch", "black-2", {"weather": "rain"}
    )
    return no_low, no_high, sun_low, sun_high, rain_low, rain_high


def test_gen_5_weather():
    no_low, no_high, sun_low, sun_high, rain_low, rain_high = gen_5_weather(
        mewtwo, taubsi
    )
    assert rain_low < no_low < sun_low and rain_high < no_high < sun_high


def gen_5_modifier(attacker, defender):
    single_low, single_high = damage_gen5(attacker, defender, "surf", "black-2")
    double_low, double_high = damage_gen5(
        attacker, defender, "surf", "black-2", {"mod_d": [0, 0, 0, 4, 0]}
    )
    return single_low, single_high, double_low, double_high


def test_gen_5_modifier():
    single_low, single_high, double_low, double_high = gen_5_modifier(relaxo, mewtwo)
    assert single_low > double_low and single_high > double_high


def gen_5_keep_damage_the_same(attacker: Pokemon, defender: Pokemon):
    attacker.give_item("black-belt")
    single_low_first, single_high_first = damage_gen5(
        attacker, defender, "focus-blast", "black-2"
    )
    single_low_second, single_high_second = damage_gen5(
        attacker, defender, "focus-blast", "black-2"
    )
    return single_low_first, single_high_first, single_low_second, single_high_second


def test_gen_5_keep_damage_the_same():
    single_low_first, single_high_first, single_low_second, single_high_second = (
        gen_5_keep_damage_the_same(mewtwo, relaxo)
    )
    assert (
        single_low_first == single_low_second
        and single_high_first == single_high_second
    )
