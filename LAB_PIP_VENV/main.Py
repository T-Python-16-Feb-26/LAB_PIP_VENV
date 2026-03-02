from art import text2art
from colorama import init, Fore, Style

# تفعيل اللون
init()

# المطلوب الأساسي
print(Fore.CYAN + text2art("BELIEVE AND ACHEIVE", font="block"))
print(Fore.YELLOW + text2art("HELLO", font="sub-zero"))

# BONUS phrases
print(Fore.GREEN + text2art("STAY STRONG", font="block"))
print(Fore.MAGENTA + text2art("WORK HARD", font="sub-zero"))
print(Fore.BLUE + text2art("DREAM BIG", font="block"))
print(Fore.RED + text2art("NEVER GIVE UP", font="sub-zero"))

print(Style.RESET_ALL)