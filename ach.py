
import os
import sys
import re
from urllib.parse import urlparse

RED = "\033[1;91m"
WHITE = "\033[1;97m"
CYAN = "\033[1;96m"
GREEN = "\033[1;92m"
RESET = "\033[0m"

PLATFORMS = {
    "1": ("Facebook", ["facebook.com", "fb.com"]),
    "2": ("Instagram", ["instagram.com"]),
    "3": ("TikTok", ["tiktok.com"]),
    "4": ("Telegram", ["t.me", "telegram.me"]),
    "5": ("Threat", [])
}


def clear():
    os.system("clear")


def banner():
    print(RED + r"""
    ██████╗ ███████╗██████╗
    ██╔══██╗██╔════╝██╔══██╗
    ██████╔╝█████╗  ██║  ██║
    ██╔══██╗██╔══╝  ██║  ██║
    ██║  ██║███████╗██████╔╝
    ╚═╝  ╚═╝╚══════╝╚═════╝

           RED TEAM
""" + RESET)

    print(WHITE + "   DEVELOPER : Its nayem shiekh" + RESET)
    print(RED + "   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" + RESET)


def check_url(url, domains):
    try:
        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https"):
            return False, "Invalid URL protocol"

        host = (parsed.hostname or "").lower()

        if not host:
            return False, "Invalid hostname"

        if domains and not any(
            host == d or host.endswith("." + d)
            for d in domains
        ):
            return False, "Wrong platform URL"

        return True, host

    except Exception:
        return False, "Invalid URL"


def inspect():
    while True:
        clear()
        banner()

        print(WHITE + """
       [1] FACEBOOK
       [2] INSTAGRAM
       [3] TIKTOK
       [4] TELEGRAM
       [5] THREAT
       [0] EXIT
""" + RESET)

        choice = input(RED + "  SELECT OPTION >> " + RESET).strip()

        if choice == "0":
            print(GREEN + "\n  EXIT SUCCESS\n" + RESET)
            sys.exit()

        if choice not in PLATFORMS:
            input("\n  Invalid choice. Enter to retry...")
            continue

        name, domains = PLATFORMS[choice]

        print(CYAN + f"\n  TARGET PLATFORM: {name}" + RESET)
        url = input(WHITE + "  ENTER LINK >> " + RESET).strip()

        valid, result = check_url(url, domains)

        print(RED + "\n  ━━━━━ INSPECTION RESULT ━━━━━" + RESET)

        if valid:
            print(GREEN + "  [+] Valid URL format" + RESET)
            print(WHITE + f"  [+] Host: {result}" + RESET)
            print(WHITE + f"  [+] Platform: {name}" + RESET)
            print(CYAN + "  [+] URL inspection completed" + RESET)
            print(WHITE + "  [!] No account or channel status changed." + RESET)
        else:
            print(RED + f"  [-] {result}" + RESET)

        input(WHITE + "\n  Press ENTER to continue..." + RESET)


if __name__ == "__main__":
    try:
        inspect()
    except KeyboardInterrupt:
        print(RED + "\n  Tool stopped." + RESET)
0

