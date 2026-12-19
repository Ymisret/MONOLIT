
import subprocess
import sys
import whois
import requests
from bs4 import BeautifulSoup
import dirsearch


def nmap_search_start(ip,ports,argument):
    command = ['Nmap/nmap.exe', ip]

    if ports.lower() == 'all':
        command.append('-p-')
    elif ports:
        command.extend(['-p', ports])
    if argument:
        command.append(argument)
    subprocess.run(command)

def sql_search_start(ip):
    command = [
        sys.executable,
        r"sqlmap.py",
        "-u", ip,
        "--level", "3",
        "--risk", "3",
        "--batch",
        "--crawl=2",
    ]

    subprocess.run(command)

def xss_search_start(url):

    js_script = "<Script>alert('XSS_TEST')</Script>"

    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.content, "html.parser")
    except requests.RequestException as e:
        print(f"[!] Ошибка при запросе: {e}")
        return False

    forms = soup.find_all("form")
    print(f"[+] Найдено форм: {len(forms)}")

    for form in forms:
        action = form.get("action") or url
        method = (form.get("method") or "get").lower()

        inputs = []
        for field in form.find_all("input"):
            field_type = field.get("type", "text")
            if field_type in ("text", "search") and field.get("name"):
                inputs.append({
                    "name": field.get("name"),
                    "value": js_script
                })

        if not inputs:
            continue
        for inp in inputs:
            payload = {inp["name"]: inp["value"]}

            try:
                if method == "post":
                    resp = requests.post(action, data=payload, timeout=10)
                else:
                    resp = requests.get(action, params=payload, timeout=10)

                if js_script in resp.text:
                    print(f"[+] XSS обнаружена в форме: action={action}, поле={inp['name']}")
            except requests.RequestException as e:
                print(f"[!] Ошибка отправки формы: {e}")

def lfi_search_start():
    command = [
        sys.executable,
        r"lfi_test.py"

    ]

    subprocess.run(command)

def whois_search(url):
    try:

        data = whois.whois(url)

        with open('whois_search_log.txt','w') as f:
            f.write(str(data))
            print('Вывод был сохранен в whois_search_log.txt')
        print(data)

    except Exception as e:
        print(f'Ошибка: {e}')

def dirsearch_search(url):
    command = [f"python -m dirsearch -u {url}"]
    subprocess.run(command)

