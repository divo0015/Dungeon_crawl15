import json
from player import Player
from item import Item
from dungeon import generate_dungeon

SAVE_FILE = "savegame.json"
def save_game(player,dungeon,row,col):
    data = {
        "player" : serialize_player(player),
        "dungeon": serialize_dungeon(dungeon),
        "row": row,
        "col":col
    }
    with open(SAVE_FILE,"w") as f:
        json.dump(data,f,indent=2)
        print("Gave saved!")

def load_game():
    try:
        with open(SAVE_FILE,"r") as f:
            data = json.load(f)
        player = deserialize_player(data["player"])
        dungeon = generate_dungeon()
        dungeon = deserialize_dungeon(dungeon,data["dungeon"])
        row  = data["row"]
        col = data["col"]
        print ("Saved file loaded!")
        return player,dungeon,row ,col
    except FileNotFoundError:
        print ("No saved file found!")
        return None
    except (json.JSONDecodeError,KeyError) as e:
        print(f"Sved file corrupted : {e}")
        return None
    




def serialize_player(player):
    return {
        "name": player.name,
        "char_class": player.char_class,
        "level" : player.level,
        "health" : player.health,
        "max_health" : player.max_health,
        "attack" : player.attack,
        "defense": player.defense,
        "gold": player.gold,
        "xp" : player.xp,
        "inventory": [serialize_item(i) for i in player.inventory],

    }
def serialize_item(item):
    return{
        "name": item.name,
        "item_type": item.item_type,
        "effect_stat":item.effect_stat,
        "effect_value":item.effect_value,
        "description": item.description,
    }
def serialize_dungeon(dungeon):
    result = []
    for row in dungeon:
        serial_row = []
        for room in row:
            serial_room = {
                "type": room["type"],
                "visited" : room["visited"],
                "loot": room["loot"] if isinstance(room["loot"],int) else None,
                "enemy_alive": room["enemy"].is_alive() if room["enemy"] else None,
            }
            serial_row.append(serial_room)
        result.append(serial_row)
    return result


def deserialize_player(data):
    p = Player(data["name"], data["char_class"])
    p.level = data["level"]
    p.health = data["health"]
    p.max_health = data["max_health"]
    p.attack = data["attack"]
    p.defense = data["defense"]
    p.gold = data["gold"]
    p.xp = data["xp"]
    p.inventory = [deserialize_item(i) for i in data["inventory"]]
    return p
 
def deserialize_item(data):
    return Item(
        data["name"],
        data["item_type"],
        data["effect_stat"],
        data["effect_value"],
        data["description"]
    )

def deserialize_dungeon(dungeon, saved_dungeon):
    for r,row in enumerate(saved_dungeon):
        for c,saved_room in enumerate(row):
            dungeon[r][c]["visited"] = saved_room["visited"]
            if saved_room["enemy_alive"]== False and dungeon[r][c]["enemy"]:dungeon[r][c]["enemy"].health = 0
        return dungeon