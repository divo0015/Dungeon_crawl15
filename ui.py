from colorama import init, Fore, Style
init(autoreset=True)

def red(text): return Fore.RED + text
def green(text): return Fore.GREEN + text
def yellow(text): return Fore.YELLOW + text
def cyan(text): return Fore.CYAN + text
def magenta(text): return Fore.MAGENTA + text
def bold(text): return Style.BRIGHT + text

def show_title():
    print(Fore.YELLOW + Style.BRIGHT +"""
     ██████╗ ██╗   ██╗███╗   ██╗ ██████╗ ███████╗ ██████╗ ███╗   ██╗
     ██╔══██╗██║   ██║████╗  ██║██╔════╝ ██╔════╝██╔═══██╗████╗  ██║
     ██║  ██║██║   ██║██╔██╗ ██║██║  ███╗█████╗  ██║   ██║██╔██╗ ██║
     ██║  ██║██║   ██║██║╚██╗██║██║   ██║██╔══╝  ██║   ██║██║╚██╗██║
     ██████╔╝╚██████╔╝██║ ╚████║╚██████╔╝███████╗╚██████╔╝██║ ╚████║
     ╚═════╝  ╚═════╝ ╚═╝  ╚═══╝ ╚═════╝ ╚══════╝ ╚═════╝ ╚═╝  ╚═══╝
""")
    print(Fore.WHITE+"             C R A W L E R\n")
def show_main_menu():
    show_title()
    print("  [N]  New Game")
    print("  [L]  Load Game")
    print("  [Q]  Quit\n")
    return input("Choice: ").strip().lower()
def show_hud(player):
    hp_col = Fore.GREEN if player.health>50 else Fore.RED
    print(f"\n {hp_col}HP {player.health}/{player.max_health}"
           f" {Fore.YELLOW}Gold {player.gold}"
           f" {Fore.CYAN}Lv {player.level}"
           f" {Fore.WHITE}XP {player.xp}\n")

def show_win_screen(player):
    print(Fore.YELLOW+Style.BRIGHT+"""
  ██╗   ██╗██╗ ██████╗████████╗ ██████╗ ██████╗ ██╗   ██╗
  ██║   ██║██║██╔════╝╚══██╔══╝██╔═══██╗██╔══██╗╚██╗ ██╔╝
  ██║   ██║██║██║        ██║   ██║   ██║██████╔╝ ╚████╔╝
  ╚██╗ ██╔╝██║██║        ██║   ██║   ██║██╔══██╗  ╚██╔╝
   ╚████╔╝ ██║╚██████╗   ██║   ╚██████╔╝██║  ██║   ██║
    ╚═══╝  ╚═╝ ╚═════╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝   ╚═╝
""")
    print(Fore.WHITE+ f"The dungeon is dead {player.name} emerges victorious \n")
    print(Fore.CYAN + f"Final level: {player.level}\n" )
    print(Fore.YELLOW + f"Gold Earned : {player.gold}")
    print(Fore.GREEN + f"Final XP: {player.xp}")

def show_lose_screen(player):
    print(Fore.RED+Style.BRIGHT+""""
   ██████╗  █████╗ ███╗   ███╗███████╗     ██████╗ ██╗   ██╗███████╗██████╗
  ██╔════╝ ██╔══██╗████╗ ████║██╔════╝    ██╔═══██╗██║   ██║██╔════╝██╔══██╗
  ██║  ███╗███████║██╔████╔██║█████╗      ██║   ██║██║   ██║█████╗  ██████╔╝
  ██║   ██║██╔══██║██║╚██╔╝██║██╔══╝      ██║   ██║╚██╗ ██╔╝██╔══╝  ██╔══██╗
  ╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗    ╚██████╔╝ ╚████╔╝ ███████╗██║  ██║
   ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝     ╚═════╝   ╚═══╝  ╚══════╝╚═╝  ╚═╝
        """)
    print(Fore.RED+f"{player.name} is defeated by the dungeon!")
    print(Fore.CYAN+f"\n Reached level:{player.level}")
    print(Fore.YELLOW+f"\n Gold at death :{player.gold}\n" )