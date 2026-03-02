from art import text2art
from colorama import Fore , Style, init

init(autoreset=True)
 
text1=text2art("BELIEVE AND ACHIEVE", font="block")
print(Fore.GREEN + text1)

text2=text2art("HELLO", font="sub-zero")
print(Fore.CYAN + text2)