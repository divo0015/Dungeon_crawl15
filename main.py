import random
from ui import show_main_menu,show_win_screen,show_lose_screen,show_hud
from score import calculate_score,save_scores,show_leaderboard
from save_load import save_game,load_game
from player import Player
from enemy import Enemy,Goblin,Troll,Skeleton,Dragon
from combat import do_combat
from dungeon import generate_dungeon,print_map,move_player,enter_room
from save_load import save_game, load_game

def main():
    turns = 0
    choice = show_main_menu()
    if choice =="l":
        result = load_game()
        if result:player,dungeon,row,col = result
        else: choice = "n"

    if choice =="n":

        name = input("Your name: ")
        player = Player(name,"Warrior")
        dungeon  = generate_dungeon()
        row , col = 0,0
        print_map(dungeon,0,0)
    
    boss_defeated = False
    while player.is_alive() and not boss_defeated:
        turns+=1
        direction = input("W/A/S/D save quit inv stat scores  :??").strip().lower()

        if direction == "scores": show_leaderboard(); continue
        if direction == "save": save_game(player,dungeon,row,col); continue
        if direction == "quit": save_game(player,dungeon,row,col); break
        if direction == "inv": player.show_inventory(); continue
        if direction == "stat": player.show_stats(); continue

        row , col = move_player(dungeon,row,col,direction)
        result = enter_room(dungeon,player,row,col,do_combat)
        print_map(dungeon,row,col)
        show_hud(player)
        if result == "boss_defeated": boss_defeated= True
    if boss_defeated:
        show_win_screen(player)
        score = calculate_score(player,turns)
        save_scores(player.name,score)
        print(f"Your score: {score}")
        show_leaderboard()
    elif not player.is_alive():
        show_lose_screen(player)

if __name__ == "__main__":
    main()
