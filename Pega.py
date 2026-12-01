import os
import sys
import time
import random

# Kode warna ANSI
RESET = "\033[0m"
BOLD = "\033[1m"
NEON_GREEN = "\033[38;5;46m"
NEON_CYAN = "\033[38;5;51m"
NEON_RED = "\033[38;5;196m"
WHITE = "\033[97m"
GREY = "\033[90m"

# ASCII Art Naga (Braille) dari user
ASCII_ART = r"""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⣦⣤⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣿⣿⣿⣿⣿⣶⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣴⣶⣿⣦⠄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣠⣄⠀⠀⠀⠀⠀⠀⠀⠀⠹⢿⣿⣿⣿⣿⣿⣷⣤⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⣾⣿⣿⣿⡿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⢾⣿⣿⣿⣶⣦⡀⠀⠀⠀⠀⠀⠀⠉⠙⠿⣿⣿⣿⣿⣿⣷⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣰⣾⣿⣿⣿⠿⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣠⡀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠈⢿⣿⣿⣿⣿⣿⣦⡀⠀⠀⠀⠀⠀⠀⠀⠈⠹⢿⣿⣿⣿⣿⣿⣦⣄⡀⣀⢀⣤⣴⣾⣿⣿⣿⣿⠏⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣴⣿⣿⣿⡗⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠈⠙⠿⣿⣿⣿⣿⣿⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠉⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣴⣾⣿⣿⡿⠋⠁⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⢿⣿⣿⣿⣿⣧⠀⠀⠀⠀⠀⠀⠀⠀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⣼⣿⣿⣿⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢻⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⣰⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢘⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⣸⣿⣿⠿⠿⠻⠟⠛⠛⠛⠛⠿⠿⠿⠿⣿⢿⡿⠃⠀⠀⠀⠀⠀⠀⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢻⣿⣿⣿⣿⣦⣄⣠⣴⣾⣿⣿⣃⣀⣄⣠⡀⠀⠀⠀⠀⣀⣴⣀⣠⢇⣞⣶⣤⣀⣀⠀⣀⣀⣴⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣆⠀⠀⢠⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠛⠿⠿⠟⠿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡧⠂⠄⢺⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠿⠛⠟⠛⠛⠛⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⡁⢈⣹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠄⠀⢺⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡀⣀⣀⣤⣤⣶⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣇⠂⠀⣹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣄⡀⣀⢀⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠸⣿⣷⣦⡀⠀⠀⠀⢀⣠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡧⡀⠄⣹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣤⠀⠀⠀⠀⠀⢠⣼⣷⢆
⠈⢿⣿⣿⣿⣦⣤⣴⣾⣿⣿⣿⡿⠿⠿⢿⠿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡷⡁⠂⣽⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⠿⠿⠿⠿⢿⣿⣿⣿⣦⣄⣠⣾⣿⣿⡟⠊
⠀⠘⠿⣿⣿⣿⣿⣿⣿⣿⠿⠋⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡷⠁⠐⣸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠘⢻⣿⣿⣿⣿⣿⡟⠃⠀⠀
⠀⠀⠀⠈⠹⢿⣿⣿⣿⠋⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣟⠠⠀⢽⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣯⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⠿⠛⠃⠁⠀⠀⠀
⠀⠀⠀⠀⠀⠈⠉⠉⠁⠀⠀⠀⠀⢀⣠⣴⣶⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡗⠂⠈⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣤⣀⣠⣤⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣏⠡⠐⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⡿⠟⠻⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣧⣳⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢨⣿⣿⣿⡇⠀⠀⠀⠙⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠛⠛⠀⠀⢻⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⡇⠀⠀⠀⠀⠘⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠀⠀⠀⠀⠀⢸⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⡷⠀⠀⠀⠀⠀⠙⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠁⠀⠀⠀⠀⠀⢸⣿⣿⣿⡃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣿⣿⣿⣿⡟⠀⠀⠀⠀⠀⠀⠀⠈⠙⠿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⠟⠁⠀⠀⠀⠀⠀⠀⠀⠸⣿⣿⣿⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢠⣴⣾⣿⣿⡿⠟⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠉⠉⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠻⣿⣿⣿⣿⣧⣤⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢀⣴⣿⣿⣿⡿⠏⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⠿⣿⣿⣿⣶⡀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠾⠿⠿⠟⠡⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⠿⣿⠗⠀⠀⠀⠀⠀
"""

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_lolcat_colors():
    # List warna neon terang (256 color ANSI)
    return [
        "\033[38;5;196m", "\033[38;5;202m", "\033[38;5;208m", "\033[38;5;214m",
        "\033[38;5;220m", "\033[38;5;226m", "\033[38;5;190m", "\033[38;5;154m",
        "\033[38;5;118m", "\033[38;5;82m",  "\033[38;5;46m",  "\033[38;5;47m",
        "\033[38;5;51m",  "\033[38;5;45m",  "\033[38;5;39m",  "\033[38;5;33m",
        "\033[38;5;27m",  "\033[38;5;21m",  "\033[38;5;57m",  "\033[38;5;93m",
        "\033[38;5;129m", "\033[38;5;165m", "\033[38;5;201m", "\033[38;5;200m"
    ]

def print_lolcat(art):
    """Print art with randomized Lolcat colors"""
    colors = get_lolcat_colors()
    for line in art.split('\n'):
        colored_line = ""
        for char in line:
            if char == " ":
                colored_line += " "
            else:
                colored_line += random.choice(colors) + char
        print(colored_line + RESET)

def animate_lolcat(art, cycles=4, delay=0.1):
    """Animasi teks berkedip neon"""
    for _ in range(cycles):
        clear_screen()
        print_lolcat(art)
        print(f"{GREY}{' ' * 90}v2.0{RESET}")
        time.sleep(delay)

def print_info():
    # Hanya Author yang tersisa
    print(f"\n{NEON_GREEN}[+]{RESET} {WHITE}Coded By: {BOLD}{NEON_CYAN}MrzoneCipherGhost77{RESET}")
    print(f"{NEON_GREEN}[+]{RESET}{GREY}----------------------------------------------------------------------------{RESET}")

def print_menu():
    menu_items = [
        ("AstraNMap", "Security scanner used to find hosts and services on a computer network"),
        ("EvilURL", "Generate unicode evil domains for IDN Homograph Attack and detect them"),
        ("OSIF", "Open Source Information Facebook"),
        ("Weeman", "HTTP server for phishing in python"),
        ("MaxSubdoFinder", "Tool for Discovering Subdomain"),
        ("Easymap", "Nmap Shortcut"),
        ("Trape", "People tracker on the Internet OSINT"),
        ("Red Hawk", "Information Gathering, Vulnerability Scanning and Crawling"),
        ("LittleBrother", "Information gathering (OSINT) on a person (EU)"),
        ("Seeker", "Accurately Locate Smartphones and GPS"),
        ("ReconDog", "Reconnaissance Swiss Army Knife"),
        ("D-Tech", "Pentesting the Modern Web"),
        ("Exit System", ""),
        ("Back To MainMenu", "")
    ]

    for i, (name, desc) in enumerate(menu_items, 1):
        num = f"[{i:02d}]"
        line = f"{NEON_GREEN}{num}{RESET} >> {NEON_CYAN}{name:<18}{RESET} - {GREY}{desc}{RESET}"
        print(line)

def main():
    clear_screen()
    
    # Jalankan animasi kilau (4 kali putaran)
    animate_lolcat(ASCII_ART, cycles=4, delay=0.15)
    
    # Tampilan final (statis tapi tetap warna-warni)
    clear_screen()
    print_lolcat(ASCII_ART)
    print(f"{GREY}{' ' * 90}v2.0{RESET}")
    
    print_info()
    print_menu()
    
    print(f"\n{NEON_GREEN}Information: {RESET}", end="")
    try:
        choice = input()
        print(f"\n{NEON_GREEN}[*] Selected option: {choice}{RESET}")
    except KeyboardInterrupt:
        print(f"\n{NEON_RED}[!] Exiting...{RESET}")
        sys.exit()

if __name__ == "__main__":
    main()
