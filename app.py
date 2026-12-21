import re
from pathlib import Path
from typing import List
from urllib.parse import urlencode
from importlib import import_module

from flask import Flask, render_template, request, jsonify
from backend.data import (
    get_all_games,
    get_pokemon_info_by_name,
    get_locations_by_region,
    get_areas_by_location,
    get_region_by_game,
    EncounterMethods,
    get_encounter_by_area_filtered_methods,
    get_encounter_info_by_pokemon,
    get_pokemon_sprite,
    get_less_pokemon_info_by_name,
    get_move_info,
    get_generation_by_game,
    get_all_pokemon_by_game,
    get_all_usable_items
)
from backend.pokemon import Pokemon

DAMAGE_MODULE_PATH = "backend"
DAMAGE_FILE_PATTERN = re.compile(r"gen(\d+)_damage")
MAX_SUPPORTED_GENERATION = 9  # TODO: update this when new generations are added / make this dynamic

def find_supported_generations() -> list[int]:
    package_dir = Path(__file__).parent / DAMAGE_MODULE_PATH
    supported_generations = sorted(
        int(match.group(1))
        for file in package_dir.glob("gen*_damage.py")
        if (match := DAMAGE_FILE_PATTERN.fullmatch(file.stem))
    )
    if 5 in supported_generations:
        supported_generations.extend(gen for gen in range(6, MAX_SUPPORTED_GENERATION + 1))
    print(f"Supported generations: {supported_generations}")
    return supported_generations

SUPPORTED_GENERATIONS = find_supported_generations()

app = Flask(__name__)


def format_name(value):
    if value is None:
        return ""
    return " ".join(part.capitalize() for part in str(value).replace('-', ' ').split())

def get_damage_function(generation: int):
    try:
        if generation < 5:
            module = import_module(f".gen{generation}_damage", package=DAMAGE_MODULE_PATH)
            return getattr(module, f"damage_gen{generation}")
        elif 5 <= generation <= MAX_SUPPORTED_GENERATION:
            module = import_module(f".gen5_damage", package=DAMAGE_MODULE_PATH)
            return getattr(module, f"damage_gen5")
        else:
            raise ValueError(f"Unsupported generation: {generation}")
    except ModuleNotFoundError:
        raise ValueError(f"Module not found for generation: {generation}")

app.jinja_env.filters['format_name'] = format_name

@app.route('/') 
@app.route('/index')
def index():
    favorites = [
        {'pokemon_name': 'Bisasam', 'reason': 'Goat Pokémon'},
        {'pokemon_name': 'Zorua', 'reason': 'Cute as Fuck'},
    ]
    return render_template('index.html', title='PokeRandom', favorites=favorites)


@app.route('/selection')
def selection():
    games = get_all_games()
    encounter_methods = EncounterMethods
    return render_template('selection.html', games=games, encounter_methods=encounter_methods)


@app.route('/result')
def result():
    # Raw values -- these are exactly what the /api/* endpoints expect,
    # and what we hand back to /selection so it can restore the choice.
    game = request.args.get('game')
    region = request.args.get('region')
    location = request.args.get('location')
    area_number = request.args.get('area_number', type=int)
    methods = request.args.getlist('method')
    min_level = request.args.get('min_level', type=int)
    max_level = request.args.get('max_level', type=int)

    # Display-only text -- only used to render the summary chips on this page.
    region_name = request.args.get('region_name')
    location_name = request.args.get('location_name')
    area_name = request.args.get('area_name')
    pokemon_name = request.args.get('pokemon_name')

    pokemon_data = get_pokemon_info_by_name(game_str = game, pokemon_name = pokemon_name, area_num = area_number)

    if min_level is None or max_level is None:
        encounter_levels = [
            level
            for encounter in pokemon_data.get('encounters', [])
            for level in [encounter.get('min_level'), encounter.get('max_level')]
            if level is not None
        ]
        if encounter_levels:
            min_level = min(encounter_levels)
            max_level = max(encounter_levels)

    # Build the query string for "Back to selection" so the raw
    # game/region/location/area/method choices can be replayed there.
    back_query_params = [
        ('game', game),
        ('region', region),
        ('location', location),
        ('area_number', area_number),
    ]
    back_query_params += [('method', m) for m in methods]
    back_query = urlencode(back_query_params)

    return render_template(
        'result.html',
        game=game,
        region_name=region_name,
        location_name=location_name,
        area_name=area_name,
        pokemon_data=pokemon_data,
        min_level=min_level,
        max_level=max_level,
        back_query=back_query
    )

@app.route('/damage-calculator')
def damage_calculator():
    games = get_all_games()
    supported_games = []
    for game in games:
        generation = get_generation_by_game(game)
        if generation in SUPPORTED_GENERATIONS:
            supported_games.append(game)
    return render_template('damage-calc.html', games=supported_games)


# --- API routes that return Data (JSON) -----------

@app.route('/api/locations')
def api_locations():
    region = request.args.get('region', type=str)
    if region is None:
        return jsonify([])

    locations : list[dict[str, str]] = get_locations_by_region(region)
    return jsonify(locations)


@app.route('/api/areas')
def api_areas():
    location_number = request.args.get('location', type=int)
    if not location_number:
        return jsonify([])

    areas = get_areas_by_location(location_number)
    return jsonify(areas)

@app.route('/api/encounters')
def api_encounters():
    area = request.args.get('area', type=int)
    game_str = request.args.get('game', type=str)
    encounter_methods = request.args.getlist('method')
    if not area:
        return jsonify([])

    encounters = get_encounter_by_area_filtered_methods(area, game_str, encounter_methods)

    for encounter in encounters:
        details = get_encounter_info_by_pokemon(area, game_str, encounter['name'])
        levels = [
            level
            for info in details
            for level in [info.get('min_level'), info.get('max_level')]
            if level is not None
        ]
        if levels:
            encounter['min_level'] = min(levels)
            encounter['max_level'] = max(levels)
        else:
            encounter['min_level'] = None
            encounter['max_level'] = None

    return jsonify(encounters)

@app.route('/api/regions')
def api_regions():
    game_name = request.args.get('game', type=str)
    if not game_name:
        return jsonify([])
    regions : list[str] = get_region_by_game(game_name)
    return regions

@app.route('/api/pokemon_list')
def api_pokemon_list():
    game_name = request.args.get('game', type=str)
    if not game_name:
        return jsonify([])

    pokemon_list = get_all_pokemon_by_game(game_name)
    return jsonify(pokemon_list)

@app.route('/api/pokemon_data')
def api_pokemon_data():
    pokemon_name = request.args.get('name', type=str)
    game_name = request.args.get('game', type=str)
    if not pokemon_name:
        return jsonify({"error": "Pokémon not found"}), 404

    pokemon_data = get_less_pokemon_info_by_name(game_name, pokemon_name)
    if not pokemon_data:
        return jsonify({"error": "Pokémon not found"}), 404
    
    return jsonify(pokemon_data)

@app.route('/api/pokemon_sprite')
def api_pokemon_sprite():
    pokemon_name = request.args.get('name', type=str)
    if not pokemon_name:
        return jsonify({})

    sprite_url = get_pokemon_sprite(pokemon_name)
    return jsonify({"sprite_url": sprite_url})

@app.route('/api/pokemon_card')
def api_pokemon_card():
    pokemon_name = request.args.get('name', type=str)
    game_name = request.args.get('game', type=str)

    pokemon = get_less_pokemon_info_by_name(game_name, pokemon_name)
    pokemon['sprite'] = get_pokemon_sprite(pokemon_name)

    return render_template('pokemon-card.html', pokemon=pokemon)

@app.route('/api/move_card')
def api_move_card():
    move_str = request.args.get('name', type=str)
    game_str = request.args.get('game', type=str)

    move = get_move_info(move_str = move_str, game_str=game_str)
    return render_template('move-card.html', move=move)

@app.route('/api/damage_calc_fight')
def api_damage_calc_fight():

    game_str = request.args.get('game', type=str)
    attacker_name = request.args.get('attacker', type=str)
    defender_name = request.args.get('defender', type=str)
    attacker_move = request.args.get('move', type=str)
    attacker_item = request.args.get('attacker_item', type=str)
    defender_item = request.args.get('defender_item', type=str)

    generation = get_generation_by_game(game_str)

    attacker = Pokemon.get_pokemon(attacker_name, game_str)
    if attacker_item:
        attacker.give_item(attacker_item)
    defender = Pokemon.get_pokemon(defender_name, game_str)
    if defender_item:
        defender.give_item(defender_item)

    damage_range_perc = get_damage_function(generation)(
        attacker=attacker,
        defender=defender,
        move_name=attacker_move,
        game=game_str,
        info={} # TODO: add actual info if needed
        )
    
    return jsonify({"damage_range_percentage": damage_range_perc})

@app.route('/api/pokemon_item_list')
def api_pokemon_item_list():
    game_str = request.args.get('game', type=str)
    generation = get_generation_by_game(game_str)
    item_list = get_all_usable_items(generation)
    return jsonify(sorted(item_list))

if __name__ == '__main__':
    app.run(debug=True)
