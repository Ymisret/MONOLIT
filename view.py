import colorama


def bannerMonolit(outdef):
    art = '''
      ▄▄▄    ▄▄     ▄▄▄▄▄▄▄   ▄▄▄▄   ▄▄▄▄   ▄▄▄▄▄▄▄   ▄▄▄▄▄       ▄▄▄▄▄ ▄▄▄▄▄▄▄▄▄▄▄
    ▄▀▒▓█▄▄▄▀▓▒▀▄ ▄▀▒▓███▓▒▀▄ █▒▓▒▀▄ █▒▓█ ▄▀▒▓███▓▒▀▄ █▒▓██       █ ▒▓█ █░▒▓█████▒░
    █░▒░▀▄█▓██▒░░ █░▒░▄▀▀▄▒░░ █░▒▓▒░▀█░▒░ █░▒░▄▀▀▄▒░░ █░▒░█       █░▒░█ ▀▀▀█░▒░▄▀▀▀
    █░▒░██▀▀██░░▒ █░▒░█  █░░▒ █░▒▒▒▒▒▒▒░▒ █░▒░█  █░░▒ █░▒▒█       █░▒░█    █░▒▒█   
    █ ░ █    █░ ▓ █ ░ ▀▄▄▀░ ▓ █ ░ █▄ ░░ ▓ █ ░ ▀▄▄▀░ ▓ █ ░ █▄▄▄▄▄▄ ▄ ░ █    █ ░ █   
    █ ■·█    █  █ ▀▄■·-    ▄▀ █■·-░ ▀▄  █ ▀▄■·-    ▄▀ █■·-      ▒ █■·-░    █■·-█   
    ▀▀▀▀▀    ▀▀▀▀   ▀▀▀▀▀▀▀   ▀▀▀▀▀   ▀▀▀   ▀▀▀▀▀▀▀   ▀▀▀▀▀▀▀▀▀▀▀ ▀▀▀▀▀    ▀▀▀▀▀   
     BY Ymisret <3
    '''
    print(colorama.Fore.MAGENTA + art + colorama.Style.RESET_ALL)
    return outdef

def show_choices():
    print(f'''
(1) NMAP PORTS CHECK \n
(2) SQL CHECK \n
(3) XSS CHECK \n
(4) LFI CHECK \n 
(5) Whois Search \n
(6) Parsing Site \n
(7) ssh connect with using password \n
(8) ssh connect with password bruteforce \n
(9) Maigret SearchName \n
(10) PhoneInfoga Search_Phone \n
''')

def ask_site():
    site = input('Enter a site: ').strip()
    return site

