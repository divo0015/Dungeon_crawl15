class Item:
    def __init__(self,name,item_type,effect_stat,effect_value,description):
        self.name = name
        self.item_type = item_type
        self.effect_stat = effect_stat
        self.effect_value = effect_value
        self.description = description

    def __str__(self):
        return f"{self.name} [{self.item_type}] +{self.effect_stat} {self.effect_value}"
    
def iron_sword():
    return Item("Iron Sword","weapon","attack",8,"A reliable blade")
def great_axe():
    return Item("Great Axe","weapon","attack",15,"Slow but critical damage")

def leather_armor():
    return Item("Leather Armor","armor","defense",5,"Level 1 armor")
def steel_armor():
    return Item("Steel Armor","armor","defense",10,"High Protection")

def small_portion():
    return Item("Small Portion","portion","health",30,"Restores 30 HP")
def large_portion():
    return Item("Large Portion","portion","health",60,"Restores 60 HP")


