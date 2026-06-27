from colorama import Fore,init
import random
class Enemy:
    def __init__(self,name,health,attack,defense,xp_reward,gold_reward,max_health):
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense
        self.xp_reward = xp_reward
        self.gold_reward = gold_reward
        self.max_health= max_health
    
    def is_alive (self):
        return self.health>0
    
    def take_damage(self,amount):
        actual = max(0,amount-self.defense)
        self.health = max(0,self.health-actual)
        return actual
    
    def get_attack(self):
        return random.randint(self.attack - 2 ,self.attack+2)#doing random attacks +-2 of the attack which it usually does
    
    def special_ability(self,player):
        pass
    def __str__(self,player):
        return f"{self.name} (HP:{self.health}/{self.max_health})"
    

class Goblin(Enemy):
    def __init__(self):
        super().__init__(
            name="Goblin",health=80,attack=8,defense=2,xp_reward=15,gold_reward=5,max_health=80)
        def special_ability(self,player):
            stolen = min(5,player.gold)
            player.gold-=stolen
            print(Fore.CYAN+f"The goblin stole {stolen} gold from you!")

class Troll(Enemy):
    def __init__(self):
        super().__init__(
            name="Troll",health=60,attack =14,defense=5,xp_reward=30,gold_reward=12,max_health=60)
        self.regen_used= False
    
    def special_ability(self, player):
        if not self.regen_used and self.health<20:
            self.health= min(self.max_health,self.health+20)
            self.regen_used= True
            print(Fore.CYAN+"Troll regenerated 20 HP")

class Skeleton(Enemy):
    def __init__(self):
        super().__init__(
            name="Skeleton",health=25,attack=10,defense=0,xp_reward=20,gold_reward=8,max_health=25
        )
        def get_attack(self):
            dmg = random.randint(self.attack-2,self.attack+2)
            if random.random < 0.35:
                print(Fore.RED+"Skeleton landed a critical attack!")
                return dmg*2
            return dmg

class Dragon(Enemy):
    def __init__(self):
        super().__init__(
            name = "Dragon",health= 120,attack = 20,defense = 8,xp_reward = 100 ,gold_reward = 50,max_health=120
        )
        self.enraged = False
        self.fire_break_used = False
    
    def take_damage(self, amount):
        actual = super().take_damage(amount)
        if not self.enraged and self.health < self.max_health//2:
            self.enraged = True
            self.attack *=2
            print(Fore.LIGHTYELLOW_EX+"\n Dragon is enraged - DOUBLE ATTACK! \n")
        return actual
    def get_attack(self):
        base = super().get_attack()
        return base+(5 if self.enraged else 0)
    def special_ability(self, player):
        if not self.fire_break_used:
            dmg = 25
            player.take_damage(dmg)
            self.fire_break_used = True
            print(Fore.RED+f"Dragon took damage of {dmg} through Fire Breathing")
        else:
            print(Fore.YELLOW+"Dragon roars Fire!")