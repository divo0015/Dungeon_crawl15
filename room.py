def make_room(room_type= "empty",visited = False):
    return {
        "type": room_type,
        "visited": visited,
        "enemy":None,
        "loot":None,
        "description":""
    }
