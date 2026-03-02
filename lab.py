from art import *
from colorama import Fore, Back, Style

text1 = text2art ("BELIVE AND ACHIVE" , font = "block")
print (Fore.GREEN + text1)

text2 = text2art ("HELLO", font = "sub-zero")
print (Fore.BLUE + text2)

text3 = text2art ("PYTHON", font = "doom")
print(Fore.CYAN + text3)

text4 = text2art ("Lab", font = "random" )
print (Back.WHITE + text4)
