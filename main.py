import sys

if sys.platform != "win32":
    print("\033[91mError: This program requires Windows.\033[0m")
    sys.exit(1)
print("\033[1;34m#   #  #####  #      #       ###          #   #  #####  #   #  ####    ###   #   #   ####         "
      "#####   ###    ###   #      ####    ###   #   #  \n#   #  #      #      #      #   #         #   #    #    ##  "
      "#  #   #  #   #  #   #  #               #    #   #  #   #  #      #   #  #   #   # #   \n#####  ####   #      "
      "#      #   #         # # #    #    # # #  #   #  #   #  # # #   ###            #    #   #  #   #  #      ####  "
      " #   #    #    \n#   #  #      #      #      #   #         ## ##    #    #  ##  #   #  #   #  ## ##      #     "
      "      #    #   #  #   #  #      #   #  #   #   # #   \n#   #  #####  #####  #####   ###          #   #  #####  "
      "#   #  ####    ###   #   #  ####            #     ###    ###   #####  ####    ###   #   #\033[0m")
print("-"*50)
while True:
    try:
        language = int(input("Please select a language:\n1.Chinese\n2.English\n3.French\n"))
        if language not in (1, 2, 3):
            print("\033[91mError: Invalid Input\033[0m")
            continue
        break
    except ValueError:
        print("\033[91mError: Please enter a number\033[0m")
