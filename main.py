import sys
import time
import os

def print_welcome():
    print("\033[1;34m#   #  #####  #      #       ###          #   #  #####  #   #  ####    ###   #   #   ####        "
          " #####   ###    ###   #      ####    ###   #   #  \n#   #  #      #      #      #   #         #   #    #   "
          " ##  #  #   #  #   #  #   #  #               #    #   #  #   #  #      #   #  #   #   # #   \n#####  ####  "
          " #      #      #   #         # # #    #    # # #  #   #  #   #  # # #   ###            #    #   #  #   #  "
          "#      ####   #   #    #    \n#   #  #      #      #      #   #         ## ##    #    #  ##  #   #  #   #  "
          "## ##      #           #    #   #  #   #  #      #   #  #   #   # #   \n#   #  #####  #####  #####   ###   "
          "       #   #  #####  #   #  ####    ###   #   #  ####            #     ###    ###   #####  ####    ###   # "
          "  #\033[0m")
    print("-" * 150)

if sys.platform != "win32":
    print("\033[91mError: This program requires Windows.\033[0m")
    sys.exit(1)

time.sleep(0.5)
print_welcome()

while True:
    try:
        print("Please select a language:\n1. Chinese\n2. English\n3. French")
        language = int(input())
        if language not in (1, 2, 3):
            print("\033[91mError: Invalid Input\033[0m")
            time.sleep(1)
            os.system("cls")
            print_welcome()
            continue
        break
    except ValueError:
        print("\033[91mError: Please enter a number\033[0m")
        time.sleep(1)
        os.system("cls")
        print_welcome()

os.system("cls")
print_welcome()
if language == 1:
    print("\033[93m\r已选择中文！\033[0m")
elif language == 2:
    print("\033[93m\rEnglish selected!\033[0m")
else:
    print("\033[93m\rFrançais sélectionné !\033[0m")
time.sleep(1)
os.system("cls")

print_welcome()
