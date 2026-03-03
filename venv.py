from art import text2art
from colorama import Fore, Style, init

init(autoreset=True)

def main():
    # REQUIRED
    print(Fore.CYAN + text2art("BELIEVE AND ACHEIVE", font="block"))
    print(Fore.MAGENTA + text2art("HELLO", font="sub-zero"))

    print(Fore.YELLOW + text2art("KEEP GOING", font="slant"))
    print(Fore.GREEN + text2art("YOU CAN DO IT", font="small"))

    print(Style.BRIGHT + Fore.WHITE + "Done ✅")

if __name__ == "__main__":
    main()