
import subprocess
import sys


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
