from colorama import Fore, Back, Style
import time


class styles():

    def loading_location():
        print()
        print("Loading location...",end="")
        time.sleep(2)
        print("\r                   ",end="")
        for i in range(1,11):
            print(f"{Fore.LIGHTRED_EX}\r{i*10}% Complete{Style.RESET_ALL}",end="")
            time.sleep(0.4)
        print("\r                      \n")


    def border():
        print()
        print(Back.LIGHTWHITE_EX,"-----"*28,Style.RESET_ALL)
        print("\n")

    def loading_data():
        print(Back.LIGHTWHITE_EX,"-----"*28,Style.RESET_ALL)
        print("\n")

        for i in range(1,4):
            print("\r                           ",end="")
            print(Fore.LIGHTYELLOW_EX + "\r Fetching weather data." + Style.RESET_ALL, end="")
            time.sleep(1)
            print(Fore.LIGHTRED_EX +"\r Fetching weather data.." + Style.RESET_ALL, end="")
            time.sleep(1)
            print(Fore.LIGHTGREEN_EX +"\r Fetching weather data..." + Style.RESET_ALL, end="")
            time.sleep(1)