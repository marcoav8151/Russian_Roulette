import random
import os
import platform
import time
from visuals import *



def print_opening():
    answer = input("Do you want to play a game? ")
    timer = 0
    if answer.lower() == "no":
        print("Smart Choice")
        time.sleep(3)
        clear_screen()

    elif answer.lower() == "yes":
        clear_screen
        gameplay_loop()       

    else:
        print("Yes or No!")
        time.sleep(3)
        clear_screen()
        print_opening()


def get_opponent():
    opponents = ["David", "George", "Marco", "Crystal", "Ashley"]
    return random.choice(opponents)

# This is not really the game play loop, this is more the start. I want to rename this function game_start() and then create a game_loop function that
# actually handles the game loop
def gameplay_loop():
     game_screen_menu()
     name = input("Enter your name: ")
     time.sleep(1.5)
     clear_screen()
     game_screen_update(name, get_opponent())
     
    