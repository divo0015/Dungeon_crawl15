import random
from enemy import Goblin, Dragon,Troll, Skeleton
from item import small_portion,large_portion, iron_sword ,great_axe, leather_armor,steel_armor
# from player import pick_up
CHEST_LOOT = [small_portion,large_portion,iron_sword,leather_armor,steel_armor,great_axe]
DIRECTIONS = {"w": (-1, 0), "s": (1, 0), "d": (0, 1), "a": (0, -1)}


def make_room(room_type="empty", visited=False):
    return {
        "type": room_type,
        "visited": visited,
        "enemy": None,
        "loot": None,
        "description": ""
    }


def generate_dungeon(rows=4, cols=4):
    dungeon = []
    for r in range(rows):
        row = []
        for c in range(cols):
            roll = random.random()
            if roll < 0.35:
                room = make_room("enemy")
                enemy = random.choice([
    Goblin(),
    Troll(),
    Skeleton()
])
                room["enemy"]= enemy
            elif roll < 0.50:
                room = make_room("chest")
                if random.random()<0.5:
                    room["loot"] = random.randint(5, 20)
                else:
                    factory = random.choice(CHEST_LOOT)
                    room["loot"] = factory()

            else:
                room = make_room("empty")
            row.append(room)
        dungeon.append(row)
    dungeon[0][0] = make_room("start")
    dungeon[0][0]["visited"] = True
    # the "boss is the clear checkpoint"
    dungeon[rows-1][cols-1] = make_room("boss")
    dungeon[rows-1][cols-1]["enemy"] = Dragon()  # enemy at the last room
    return dungeon


def print_map(dungeon, pr, pc):
    SYM = {"start": " S ", "empty": " . ","enemy":" E ", "chest": " C ", "boss": " B "}
    print("---MAP---")
    for r, row in enumerate(dungeon):
        line = ""
        for c, room in enumerate(row):
            if r == pr and c == pc:
                line += " @ "
            elif not room["visited"]:
                if room['type']!="boss":
                    line += " ? "
                else:
                    line += f"{SYM[room['type']]}"    
                
            else:
                if (abs(r-pr) + abs(c-pc)) == 1 :
                    line += f"{SYM[room['type']]}"
                else:
                    line += " ? "
        print(line)


def move_player(dungeon, row, col, direction):
    if direction not in DIRECTIONS:
        return row, col
    dr, dc = DIRECTIONS[direction]
    nr, nc = row+dr, col+dc
    if 0 <= nr < len(dungeon) and 0 <= nc < len(dungeon[0]):
        return nr, nc
    print("There is a wall there.")
    return row, col


def enter_room(dungeon, player, row, col, do_combat):
    room = dungeon[row][col]
    room["visited"] = True
    if room["type"] == "enemy" and room["enemy"].health>0:
        do_combat(player, room["enemy"])
    elif room["type"] == "chest" and room["loot"]:
        loot = room["loot"]
        if isinstance(loot,int):
            print(f"You find {loot} gold!")
        else:
            print(f"You find a {loot.name}!")
            player.pick_up(loot)
        room["loot"]= None

    elif room["type"] == "boss" and room["enemy"].is_alive():
        print("---THE BOSS IS HERE---")
        result = do_combat(player, room["enemy"])
        if result == "won":
            return "boss_defeated"

    return None
