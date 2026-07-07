import os
import platform
import time

player_name = ""


def clear_screen():
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")

def print_line():
     print("========================================================================================")

def game_screen_menu():
    print_line()
    print("============================== Welcome To Russian Roulette =============================")
    print_line()
    print("\n\n\n\n\n\n\n\n")

def game_screen_update(player_name, opponent_name):
    print_line()
    print("============================== Welcome To Russian Roulette =============================")
    print_line()
    print(f"                 {player_name} ----------------------VS--------------------- {opponent_name}   ")
    print("\n\n\n\n\n\n\n")
# Next adding in player models 



#below is my test of the visual assets
# game_screen_update("David", "George")