import colorama

colorama.init()
def bannerMonolit(outdef):
    def banner():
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
    banner()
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

def ask_name():
    name = input('Enter a name: ').strip()
    return name

def ask_ip():
    ip = input('Enter a ip address: ').strip()
    return ip

def ask_port():
    port = input('Enter a port: ').strip()
    if port == '' or port == ' ' or port == None:
        port = 22
    return port

def ask_argument():
    argument = input('Enter a argument: ').strip()
    return argument

def ask_login():
    login = input('Enter a login ssh: ').strip()
    return login

def ask_password():
    password = input('Enter a password ssh: ').strip()
    return password

def ask_number():
    number = input('Enter a phone number (E.164 format, e.g. +79991234567): ').strip()
    return number

def ask_choice():
    choice = input("Enter your choice: ").strip()
    try:
        choice = int(choice)
    except ValueError:
        print("Please enter a valid number")
    return choice