import os
import platform
import time


def clear_screen():
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")




def print_opening():
    answer = input("Do you want to play a game? ")
    timer = 0
    if answer.lower() == "no":
        print("Smart Choice")
        time.sleep(3)
        clear_screen()

    elif answer.lower() == "yes":
        clear_screen
        game_screen()

    else:
        print("Yes or No!")
        time.sleep(3)
        clear_screen()
        print_opening()


def game_screen_menu():
    print("========================================================================================")
    print("============================== Welcome To Russian Roulette =============================")
    print("========================================================================================\n\n\n\n\n\n\n")

    

