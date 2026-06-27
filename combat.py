from colorama import init,Fore,Style
import random
def do_combat(player,enemy):
    print(f"\n--- A wild {enemy.name} appers! ---")
    print(f"{enemy.name} HP: {enemy.health} | Your health :  {player.health}\n")

    while player.is_alive() and enemy.is_alive() :
        action = input ("[A]ttack [R]un [I]tem [quit]").strip().lower()

        if action == 'a':
            dmg = player.attack + random.randint(-2,2)
            crit = random.random()<0.15
            if(crit):
                dmg = dmg*2
                print("--- CRITICAL HIT ---")
            if crit<0.25:
                enemy.special_ability(player)
            actual = enemy.take_damage(dmg)
            print( Fore.CYAN+f"You did {actual} damage to {enemy.name}")
            print(Fore.YELLOW+f"{enemy.name} HP: {max(0,enemy.health)}")
        
        elif action == "i":
            player.show_inventory()
            if player.inventory:
                choice = input("Use item number or 0 to cancel ").strip()
                if choice.isdigit() and 1 <= int(choice) <= len(player.inventory):
                    item = player.inventory[int(choice)-1]
                    player.use_item(item)
                else:
                    print("Cancelled")
            continue
            

        elif action == 'r':
            if (random.random()<0.5):
                print(Fore.LIGHTMAGENTA_EX+f"You managed to escape the {enemy.name}")
                return "fled"
            else:
                edm = enemy.get_attack()
                player.take_damage(edm)
                print(Fore.LIGHTRED_EX+f"You failed to escape!\n{enemy.name} took damage of {edm} while you were trying to escape!")
        else:
            print("Unknown Action")
            continue
        if enemy.is_alive():
            edm = enemy.get_attack()
            player.take_damage(edm)
            print(Fore.RED+f"{enemy.name} hits with the damage of {edm}")
            print(Fore.YELLOW+f"Your HP : {player.health}\n")
    if player.is_alive():
        print(Fore.GREEN+f"\n {enemy.name} is defeated!")
        player.gain_xp(enemy.xp_reward)
        player.gold += enemy.gold_reward
        print(Fore.CYAN+f"{enemy.xp_reward} XP and +{enemy.gold_reward} GOLD \n")
        return "won"
    else:
        print(Fore.LIGHTRED_EX+f"\n You have been defeated by {enemy.name}")
        return "lost"
    