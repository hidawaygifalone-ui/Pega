import os
import sys
import time
import random

# Coba import colorama untuk warna di Windows
try:
    from colorama import init, Fore, Style
    init()
except ImportError:
    print("[-] Library 'colorama' belum diinstall. Jalankan: pip install colorama")
    sys.exit()

# Warna Custom
C_GREEN = Fore.GREEN
C_CYAN = Fore.CYAN
C_RED = Fore.RED
C_YELLOW = Fore.YELLOW
C_BLUE = Fore.BLUE
C_RESET = Style.RESET_ALL

# ASCII Art dari lu
ASCII_ART = """
⠀⠀⠀⠀⠘⢌⢆⢡⠀⢡⠀⠀⠀⠀⢸⠀⢸⠀⠀⠀⠰⡘⣅⡆⢡⢸⠸⣰⠀⠇⠈⠜⡌⠊⢆⠀⠀⠀⡆⠇⢠⠃⠈⡄⠁⡇⠇⢱⢸⡀⡆⡅⢈⢠⠃⠎⢰⢙⡜⢡⠊⢠⡸⠀⠀⠀⠀⠀⠀⣠⠞⣡⠚⠀⠀⡠⠀⠡
⠀⠀⠀⠀⠀⠈⢎⠖⡄⠀⡆⠀⠀⠀⠀⡇⠸⡄⠀⠀⠀⢣⢱⠸⢰⠀⡇⠋⣆⠱⡀⠰⠘⡘⡌⠆⠀⠀⠁⢰⣹⢸⠀⡇⠀⡆⡇⢸⢸⢁⠄⡇⢸⡌⡸⠠⢣⡏⢠⠃⠀⡄⠃⠀⠀⠀⠀⠀⡔⡡⠊⢸⠀⡠⢊⠄⠊⡠
⠀⠀⠀⠀⠀⠀⠈⠶⡱⡀⠸⡀⠀⠀⠀⢹⠀⢧⠀⠀⠀⠀⡎⡇⢟⢿⠁⠀⠘⡄⠱⡀⢣⠁⢰⢘⠀⠀⢸⠸⡅⡎⢠⠁⣄⢣⠁⡎⣸⢸⢀⠀⣾⢠⡧⡱⡻⠀⡎⠀⡰⠘⠀⠀⠀⠀⢀⠞⡜⠀⠀⣰⠋⠰⠃⠤⢊⡠
⡱⡀⠀⠀⠀⠀⠀⢠⢣⢃⠀⢃⠀⠀⠀⠀⡆⠈⡆⠀⠀⠀⢁⡾⡘⢸⠀⠀⢸⠘⢄⢡⡈⡴⠈⡦⠀⠀⡀⢸⣰⢹⠈⢰⡌⠎⠰⢡⡓⡎⡨⢰⠹⢸⠔⢀⠇⠸⠀⠠⢁⠃⠀⠀⠀⠀⠎⡜⠀⢀⠔⣡⢊⠴⠋⠴⠋⠀
⡑⡜⢄⠀⠀⠀⠀⠈⡜⡌⡀⠘⡀⠀⠀⠀⡹⡄⠘⢄⠀⠀⠠⢃⠇⡎⡄⠀⠈⢢⠈⡆⢣⢟⠀⡗⠀⠀⡇⢸⡍⣎⢂⡟⡌⢀⠆⣮⠣⢠⠃⡧⡇⡏⠀⡜⠀⡆⠠⢣⠃⠀⠀⠀⠀⡸⡸⠀⢠⠎⠜⡸⢋⡠⠊⠀⠀⠀
⡌⢎⢦⠢⡀⠀⠀⠀⢱⢁⢳⠀⠣⡀⠀⠀⢰⢹⢆⠈⢲⡄⢠⢸⠘⢱⡘⣣⠀⠀⢣⠠⣨⢘⢰⢈⠀⠀⠁⡄⡾⡌⠸⡰⢠⠎⣔⢃⠆⠎⣰⢡⡇⣇⠞⢀⠞⡐⡡⠃⠀⠀⠀⠀⢰⠃⠃⢀⢂⣎⢊⣴⠃⠀⠀⢀⠤⠚
⠈⡌⢆⠑⢌⠢⡀⠀⠀⠣⢌⣆⠀⠑⡄⠀⠀⢣⢂⢷⡘⠘⣤⡈⡆⡌⡷⠈⠣⡀⣸⠀⢸⢘⡎⡀⠀⢠⠀⠇⣽⠀⡇⡧⠆⡜⣆⢎⠰⢠⡏⢣⢁⠁⡠⢃⢎⠌⠀⠀⠀⠀⠀⠀⡎⡸⢀⠎⡜⣡⠂⡘⡀⢀⡔⠁⢀⡤
⠀⠈⢆⢢⡀⠑⢌⠒⢄⠀⢎⢎⢆⠀⠈⢯⢂⠀⠣⠪⣏⠢⡀⢣⢡⣰⡘⣧⣠⣹⡇⠉⢹⠰⢡⠉⠉⠉⠼⢠⠭⠮⠭⡝⢰⡝⡀⢸⠣⢎⡧⢋⣩⢌⡱⡲⠁⠀⠀⠀⠀⠀⠀⢀⢁⡇⡜⡸⡰⠁⢀⢃⢧⠋⠀⡴⠃⠀
⡢⣀⠀⠳⣍⢄⠀⠙⠢⣉⠚⠲⢿⡓⠒⠁⡘⣄⠀⠑⠜⢕⣌⢺⡦⢇⠱⢹⠒⠁⠙⢢⠈⡁⡎⠀⠀⠰⡇⡸⣀⣀⠸⣑⡺⡰⢠⠎⡠⠙⣰⠇⡎⢄⠽⢱⡔⠉⠁⠆⠀⠀⠀⢸⢸⢀⢠⢳⠁⠀⠈⣼⠇⢀⡞⠀⠀⠀
⠈⠓⣕⣄⠈⠣⣕⠢⡀⠀⠉⠀⠲⡛⡁⢣⠀⠈⠢⡀⠀⠑⢝⣍⡣⣢⡑⠡⠱⡀⠀⢨⠀⠄⡁⠰⠁⣿⠀⡇⡇⢸⠰⢾⠳⠃⣿⠉⠤⢼⢳⢜⠕⢹⣸⠎⠑⢤⡤⠆⠀⠀⠀⡆⡆⡎⢎⡇⠀⢠⢓⡏⠀⡞⠀⠀⠀⠀
⠀⠀⠈⠓⢕⠠⣈⠓⢍⡢⣄⠀⠀⠈⠪⡂⢝⢄⠀⠈⠳⣄⠀⢰⢝⣾⠳⣸⢡⢃⠀⠰⢰⢁⠏⣰⠀⣏⠒⠓⡇⢸⠌⠇⠘⡄⡷⢤⢞⠿⠛⣇⢂⠎⠁⠑⢢⠎⡇⠀⠀⠀⠀⡇⠟⡔⡜⠀⠠⢣⢺⠁⢸⠁⠀⠀⠀⠀
⠵⣂⢤⡀⠀⠉⠐⠩⠔⣓⢦⣑⢦⡀⠀⠈⠐⢩⣗⢄⡀⠀⠁⢸⠈⡮⡡⡎⢿⡘⣧⡞⢄⠐⠂⠐⠀⠋⢄⡠⠃⠜⠃⠭⠴⠑⠜⢧⡇⠀⠂⢰⠁⠀⠀⡔⡇⠀⡧⠤⣀⠀⡰⢋⣌⠜⠀⡔⡡⠁⡎⠀⡆⠀⠀⠀⠀⠀
⠀⠈⠑⢮⡢⡀⠀⠀⠀⠀⠑⠨⠢⡙⢦⡀⢠⠏⢸⡛⢽⠀⣀⡎⠀⠈⠓⠀⣽⠯⠥⠃⠀⢱⠤⠚⣉⣉⣉⣉⣉⣉⡙⠒⢄⠀⠀⢀⠊⠀⠁⠈⠓⠀⢺⢆⠇⢸⡇⠀⡼⢪⢴⠏⡇⡠⢊⠔⠀⡼⠀⣰⠁⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠙⠔⣄⠀⠀⠀⠀⠀⠑⠨⡢⣙⢬⣟⠀⣧⠀⢀⡤⢿⠉⠉⠉⣉⣉⣉⣉⡉⠉⢹⠜⠒⠚⠙⠛⠛⠛⠛⠋⠛⠒⠻⣍⠋⠙⠉⠋⡛⠙⣋⢋⠉⠛⢦⡿⡀⣸⠞⣡⢾⡁⠯⠂⠁⠀⡜⠁⢰⠃⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠈⢎⢆⠀⠀⠀⠀⠀⠀⠉⢪⠏⠈⣗⣚⠲⡎⡤⠘⠛⠛⠟⠚⠛⠛⢛⠋⠉⠋⠍⣉⣉⣉⣉⣉⣉⣉⣉⣉⡩⠝⠉⡏⠉⠉⢉⣏⣉⣯⣭⡉⡗⠚⡗⠋⠣⣞⠕⢺⠠⠀⠀⡠⠊⠀⡠⠃⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠈⢪⠢⡀⠀⠀⠀⠀⠀⣸⣾⢼⡃⣤⠀⡇⡅⠀⠀⠀⠀⠐⠷⠂⠀⠈⠒⠀⣀⠀⠀⠀⢰⡆⠀⠀⠀⡀⠄⠊⠀⠀⠀⠈⠉⠉⠉⠉⠀⡇⠀⡇⠀⢰⠈⡧⣼⡀⠖⠋⠀⣠⠞⠁⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠑⠬⣢⠄⠀⣀⢼⢹⣿⠏⡆⠿⠀⡷⠧⠤⠤⢤⣄⢰⡇⢸⡆⣿⠀⡇⠀⠁⠢⣄⢸⡇⢀⠄⠈⠀⠰⣷⣄⠀⠀⢀⣴⠟⠀⠀⠀⡁⠀⡇⠀⢸⠀⡇⣿⠀⡄⠤⠊⠁⠀⠀⠀⠀⠀⠀⠀⢀⡠⠊
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠉⢹⡸⡀⠀⡇⠀⠀⣇⠀⠀⠀⠀⢸⢸⡇⣸⡇⣿⣀⡇⢀⡀⢈⣷⢸⡇⢸⠀⠀⠀⠀⠈⠻⣷⣴⡟⠁⠀⠀⠀⠀⡄⠀⣇⠀⢘⡆⡧⡿⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠊⢀⠔
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡇⡄⠀⡆⠀⠀⣿⠀⠀⠀⠀⢸⢸⡟⢻⡟⢿⠛⡇⠘⠋⢨⡷⢀⡀⢸⠀⠀⠀⠀⢀⣴⠟⠻⣷⣄⠀⠀⠀⠀⡅⠀⡏⢃⢨⡟⡵⡓⠳⡀⠀⠀⠀⠀⠀⠀⠀⠀⡴⠃⢠⠎⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠳⡇⠀⡦⠤⣀⣏⡟⢄⠀⠁⠀⢸⡇⢸⡇⢸⠀⣿⠀⠀⡠⠛⢸⣧⠸⡀⠀⠀⠸⠟⠁⠀⠀⠈⠻⠗⢀⣴⠟⢹⢹⡃⢼⠾⠒⣡⣧⠀⣷⣠⠤⣄⠀⢀⡠⠔⠋⠀⡠⠃⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣄⡇⠀⠀⣿⡇⠀⠳⣆⠀⠈⠃⠈⠁⠈⠀⠉⠀⠀⡇⢀⣘⣧⡀⠀⢄⠀⠀⠀⡆⠀⠀⠀⢀⡴⠟⠀⠀⢸⢸⡅⣮⡷⠬⢧⡞⠀⡏⡇⠀⢸⠁⠀⠀⣀⠤⠊⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡴⢳⠒⢲⣿⣇⠀⠀⠈⢦⣀⣸⢀⣀⣸⣀⣲⣤⡤⣿⠗⠒⠒⠚⣿⢤⣵⡀⠀⡇⠀⣠⡪⠋⠀⡖⠚⠒⣻⢸⠆⢻⢱⣬⡔⡇⠀⡗⠧⠤⠼⠒⠉⠉⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢦⢧⠢⢏⣻⡄⠨⣍⡙⠛⠒⡟⡲⠶⢖⠁⠈⣿⣡⠞⠁⢘⠀⠀⠂⠈⠢⣑⣍⠉⠉⢹⡆⠉⡉⠉⠉⢽⣹⠿⠞⠁⣎⣡⣀⡋⠁⣼⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡟⠈⠀⠀⠀⠉⡷⣶⢷⣖⠚⠚⠓⡒⠈⠉⠉⠁⠄⠰⣀⠀⡀⠀⠀⣀⡒⢄⠈⠉⠉⠉⡉⠛⠻⢿⡿⣏⡉⠀⠐⢟⣆⠀⠈⠉⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣷⠀⠀⢀⡠⣺⢶⠃⠀⢹⠀⠀⠠⠀⠄⠀⢀⠀⠀⠈⠉⠙⠂⠐⠋⠉⠁⠀⠀⠀⢠⠋⠈⢁⠒⢼⠁⠀⠉⠳⢢⢌⡪⣂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢑⣷⢶⣋⡠⢊⡌⠀⢀⠘⣇⠀⠀⡀⠀⠀⠀⡀⡠⠀⠆⠀⠁⠀⠄⢀⠀⠀⠀⢀⠀⢑⠢⢆⡀⣸⡀⠀⠀⠀⠀⠀⠙⢏⢦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡠⠔⠋⠈⠉⠒⠚⠁⢀⠐⠁⠀⢹⣀⠀⠐⡀⠀⠀⢈⣠⠤⢦⣀⣂⣐⣀⣀⣀⡁⠀⠀⠂⡌⠀⠀⣸⡁⠈⠂⢄⠀⠀⠀⠀⠈⡜⡊⢒⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠖⠉⠈⠀⠀⠀⠀⠀⠀⡰⠁⠀⠀⡠⢺⠓⣅⠀⠃⠀⣠⠔⣉⠶⢁⣀⣀⣀⣀⣀⠀⠈⠉⠁⠀⠰⠀⠀⡴⢻⠈⠒⢄⠀⠁⡀⠀⠀⠀⢇⠁⠘⢄⠑⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠜⠁⠀⠀⠀⠀⠀⠀⠀⠀⡘⠀⠀⢀⠜⠀⣼⠀⠈⢣⡠⠊⡠⠘⠁⠀⠀⠀⠉⠈⠀⠀⠀⠀⠀⠀⠀⣰⠜⠀⢸⡄⠀⠀⠑⡀⠘⠄⠀⠸⡜⠀⠀⠀⠉⠁⠙⢆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣀⠎⠊⠀⠀⠀⠀⠀⠀⠀⠀⢠⠁⡠⠂⡎⠀⣽⠹⠀⠀⣾⡦⢎⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⠜⠁⢠⢋⣿⢹⡄⠀⠀⠐⠀⡈⢖⡝⠀⠀⠀⠀⠀⠀⠀⠑⢱⡀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⢀⡠⠔⢺⠋⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⡐⠀⠐⠀⢬⠹⡀⠣⡀⠀⠄⠈⠳⣄⠐⠨⠄⠃⠂⠀⠀⠁⠘⢚⠔⠁⠀⠁⡆⣳⢭⢟⣟⣒⠒⡒⠭⠒⠁⠘⢄⠀⠀⠀⠀⠀⠀⠀⠐⡹⡓⢤⣀⠀⠀⠀⠀⠀
⢀⠤⠤⠚⠁⠔⣨⠇⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡰⠁⠀⠀⡘⡾⠀⢳⢄⠈⠢⣔⡀⠀⠀⠙⠲⠦⢦⡥⣤⠤⠵⠊⠁⠀⠀⣀⡤⠚⡠⠊⠎⢸⢇⠀⠀⠀⠀⠀⠀⠀⠡⡀⠀⠀⠀⠀⠀⠀⠀⠹⡂⠭⡙⠲⢤⣀⠀
⠕⠀⠉⠀⠀⡰⠣⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⠁⠀⠀⠀⣼⠁⡇⠀⢢⡑⠄⠀⠈⡏⠒⠢⠤⣄⣀⣀⣀⡠⠤⠤⠖⠚⠉⢀⠔⠊⢀⠞⠂⡎⢸⡀⠀⠀⠀⠀⠀⠀⠀⠈⠄⠀⠀⠀⠀⠀⠀⠐⠝⡄⠱⡀⠊⠆⠙
⠀⠀⠀⠀⣰⠓⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡠⠁⠀⠀⠀⢐⡇⠐⢳⠀⢀⠈⠢⣀⠀⡁⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⠤⠔⠊⠀⠀⠐⣡⠊⡼⠁⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠺⡄⠀⠀⠈⠀
⠀⠀⠀⢰⠣⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⢁⡄⡀⠀⠀⣾⠀⠀⢊⢧⠀⠱⡀⠀⠉⢃⠒⠒⠤⠤⣀⣀⠁⠀⠀⠀⠀⠀⠀⠀⢀⠔⠁⡰⡑⠀⠀⢻⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡘⡄⠀⠀⢂
⠀⠀⢠⠣⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⡠⣀⠴⠋⠈⢮⣀⠀⢘⠀⠀⠀⠠⠳⡀⠈⠐⢄⡎⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠔⠁⢀⠜⡁⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⡱⠀⠀⠈
⠀⠀⠘⣄⣂⠤⠤⠤⠤⢀⣀⣠⠤⠗⠊⠁⠀⠀⠀⠀⣹⠝⡦⠀⠀⠀⠀⠀⠙⢆⠀⠀⠉⠁⠢⠤⣀⣀⣀⡀⠀⢀⡠⠐⠈⠁⣠⢔⠁⠈⠀⠀⠀⠀⢸⡀⠀⢀⠠⣠⠴⠓⠒⠒⠛⠛⠓⠲⠦⠤⣤⣀⣐⣠⣌⡇⠀⠀
⠀⠀⠀⠀⠈⠉⠉⠉⠉⠉⠁⠀⠀⠀⠀⠀⢀⡠⠔⠞⠁⠈⠰⠀⠀⠀⠀⠀⠀⠀⠠⡑⢆⠀⠀⠀⠀⠀⠀⠀⠀⠈⠁⠀⢠⠖⠍⠀⠁⠀⠀⠀⠀⠀⠀⢸⠋⢄⢷⡉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⠔⠪⠁⠊⠀⠀⠀⠀⠐⠀⠀⠀⠀⠀⠀⠀⠈⢠⠑⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠁⠀⠀⠈⠓⢤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
"""

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def loading_fake(text):
    print(f"\n{C_YELLOW}[*] {text}{C_RESET}")
    for _ in range(3):
        for char in "|/-\\":
            sys.stdout.write(f"\r{C_CYAN}[{char}] Menghubungkan ke server...{C_RESET}")
            sys.stdout.flush()
            time.sleep(0.1)
    print(f"\n{C_RED}[!] Akses Ditolak. Firewall mendeteksi aktivitas mencurigakan!{C_RESET}")
    time.sleep(1.5)

def main_menu():
    clear_screen()
    
    # Header Banner
    print(f"\n{C_YELLOW}====================================================={C_RESET}")
    print(f"{C_RED}             [!] HIDDEN CONTENT / SPOILER [!]{C_RESET}")
    print(f"{C_YELLOW}====================================================={C_RESET}\n")
    
    print(f"{C_CYAN}? ADSPHISHING - ULTIMATE PHISHING TOOLKIT ?{C_RESET}\n")
    
    # ASCII Art
    print(f"{C_CYAN}{ASCII_ART}{C_RESET}")
    
    # Title & Author
    print(f"{C_GREEN}  OTP BYPASS PHISHING TOOL  {C_RED}[v 2.0]{C_RESET}")
    print(f"{C_YELLOW}  [ Follow on github : https://github.com/MrzoneCipherGhost77 ]{C_RESET}\n")
    
    # Fake Loading Bar
    print(f"{C_CYAN}[{C_YELLOW}===================={C_RED}>>{C_CYAN}]{C_RESET}")
    print(f"        {C_GREEN}Author : MrzoneCipherGhost77{C_RESET}")
    print(f"{C_CYAN}[{C_YELLOW}===================={C_RED}>>{C_CYAN}]{C_RESET}\n")
    
    print(f"{C_RED}Oke Jont Select Any Option :{C_RESET}\n")

    # Menu Options (Pajangan)
    menus = [
        "[01] Tiktok", "[02] Facebook-TFQ", "[03] Instagram-TFQ", "[04] Twitter-TFQ", 
        "[05] OLA-TFQ", "[06] Google-TFQ", "[07] Apple-TFQ", "[08] Microsoft-TFQ", 
        "[09] 3D-Secure", "[10] IndoHome-Followers", "[11] IndoHome-TFQ", "[12] WhatsApp-TFQ",
        "[13] Telegram-TFQ", "[14] PayPal-TFQ", "[15] Netflix-TFQ", "[16] Steam-TFQ", 
        "[17] Twitter-TFQ", "[18] Flipkart-TFQ", "[19] WordPress", "[20] SnapChat-TFQ", 
        "[21] ProtonMail-TFQ", "[22] StackOverflow", "[23] Twitch-TFQ", "[24] Ajio-TFQ", 
        "[25] CryptoCurrency", "[26] Bank-TFQ", "[27] Pinterest", "[99] Exit"
    ]

    # Print menu in 4 columns
    for i in range(0, len(menus), 4):
        row = menus[i:i+4]
        print(f"  {C_CYAN}".join(f"{item:<25}" for item in row))
    
    print(f"\n{C_RED}[ + ]==================================================[ + ]{C_RESET}")

def run_tool():
    while True:
        main_menu()
        pilihan = input(f"{C_YELLOW}  [ ? ] What You Want to Choose : {C_RESET}")
        
        if pilihan == '99':
            print(f"\n{C_RED}[!] Keluar dari sistem... Sampai jumpa, Ghost!{C_RESET}")
            time.sleep(1)
            sys.exit()
        elif pilihan in [str(i).zfill(2) for i in range(1, 28)]:
            # Simulasi Fake Hacking
            clear_screen()
            print(f"\n{C_RED}=== MEMULAI MODUL EKSPLOITASI ==={C_RESET}")
            
            if pilihan == '01':
                loading_fake("Membuka celah keamanan TikTok")
                print(f"{C_GREEN}[+] Server TikTok berhasil di-bypass!{C_RESET}")
                time.sleep(0.5)
                print(f"{C_CYAN}[*] Live Cyber: Memantau CCTV publik... (Fake){C_RESET}")
            elif pilihan == '02':
                loading_fake("Mencuri session token Facebook")
                print(f"{C_GREEN}[+] Token ditemukan: FAKE_TOKEN_12345XYZ{C_RESET}")
                time.sleep(0.5)
            elif pilihan == '26':
                loading_fake("Menyusup ke sistem Bank")
                print(f"{C_RED}[!] ACCESS DENIED! Sistem Bank terlalu aman.{C_RESET}")
            else:
                loading_fake("Menjalankan script Python")
                print(f"{C_CYAN}[*] Live CCTV: Menghubungkan ke kamera jalan raya...{C_RESET}")
                print(f"{C_GREEN}[+] Gambar berhasil dimuat (Simulasi){C_RESET}")
            
            input(f"\n{C_YELLOW}Tekan Enter untuk kembali ke menu...{C_RESET}")
        else:
            print(f"\n{C_RED}[!] Pilihan tidak valid! Pilih angka yang ada di menu.{C_RESET}")
            time.sleep(1)

if __name__ == "__main__":
    try:
        run_tool()
    except KeyboardInterrupt:
        print(f"\n\n{C_RED}[!] Program dihentikan paksa oleh user.{C_RESET}")
        sys.exit()
