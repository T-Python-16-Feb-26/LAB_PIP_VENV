from art import text2art
from colorama import Fore, Back

art1 = text2art("I am a Superman", "rand")
print(Fore.RED +art1)
art2 = text2art("I am a Batman")
print(Back.GREEN + art2)

