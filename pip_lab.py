from art import *
from colorama import Fore, Back, Style, init

init(autoreset=True)

# Q1:
print(Fore.CYAN + text2art("BELIEVE", font='block'))
print(Fore.WHITE + text2art("AND", font='block'))
print(Fore.BLUE + text2art("ACHIEVE", font='block'))

# Q2: 
print(Fore.BLUE + Style.BRIGHT + text2art("HELLO", font='sub-zero'))

# Bonus:
print(Fore.GREEN + text2art("I Love Python", font='tarty1'))


print(Fore.YELLOW + text2art("I Like making pretty texts", font='tarty2'))



line1 = text2art("CHEER TO", font='tarty3')
line2 = text2art("TUWAIQ", font='tarty3')
line3 = text2art("PYTHON CAMP", font='tarty3')
print(Fore.MAGENTA + Style.BRIGHT + line1)
print(Fore.CYAN + line2)
print(Fore.GREEN + line3)
print(Fore.WHITE + Style.DIM + "             ... TO ALL THE STUDENTS!")