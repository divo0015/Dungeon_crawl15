from colorama import Fore,init
class Player:
    def __init__(self,name,char_class):
        self.name = name
        self.health = 100
        self.level = 1
        self.defense = 5
        self.xp = 0
        self.max_health = 100
        self.char_class = char_class or "Warrior"
        self.attack = 10
        self.gold = 0
        self.level = 0
        self.inventory = []
    
    def show_stats(self):
         print(f"""
=== {self.name} the {self.char_class} ===
Level : {self.level} 
XP: {self.xp}
HP    : {self.health} / {self.max_health}
Attack: {self.attack}  Defense: {self.defense}
Gold  : {self.gold}
""")
    
    def take_damage(self,amount):
        actual = max(0,amount-self.defense)
        self.health = max(0, self.health-actual)
        print(Fore.RED+f"{self.name} took damage of {actual}")
    
    def heal(self,amount):
        self.health = min(self.max_health,self.health+amount)
        print(Fore.GREEN+f"{self.name} heals by {amount}")
    def is_alive(self):
        return  self.health > 0
    
    def gain_xp(self,amount):
        self.xp += amount
        if(self.xp >= self.level*20):
            self.level_up()
    def level_up(self):
        self.level += 1
        self.max_health += 20
        self.health = self.max_health
        self.attack +=3
        print(Fore.BLUE+f"LEVEL UP! You are now level {self.level}")    
        
    def pick_up(self,item):
        self.inventory.append(item)
        print(Fore.CYAN+f"Picked up: {item.name}")

    def drop(self,item):
        self.inventory.remove(item)
        print(Fore.LIGHTRED_EX+f"Dropped {item.name}")

    def use_item(self,item):
        if item not in self.inventory:
            print(Fore.RED+"You don't have this item in your inventory")
            return
        
        if item.item_type == "portion":
            self.heal(item.effect_value)
            self.inventory.remove(item)
            print(Fore.GREEN+f"Used {item.name}!")
        
        elif item.item_type in ("armor","weapon"):
            self.equip(item)
    
    def equip(self,item):
        if item.effect_stat == "attack":
            self.attack+=item.effect_value
            print(Fore.GREEN+f"Equiped {item.name}! Attack is increased by {item.effect_value}")
        elif item.effect_stat == "defense":
            self.defense += item.effect_value
            print(Fore.GREEN+f"Equiped {item.name}! Defense is increased by {item.effect_value}")
        self.inventory.remove(item)
    
    def show_inventory(self):
        if not self.inventory:
            print(Fore.RED+"Inventory is empty!")
            return
        print("--INVENTORY--")
        for i,item in enumerate(self.inventory):
            print(Fore.LIGHTBLUE_EX+f" {i+1}. {item}")