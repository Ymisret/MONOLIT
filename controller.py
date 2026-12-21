import view
import start_scans

@view.bannerMonolit
def main():
    try:
        view.show_choices()
        choice = view.ask_choice()
        if choice == 1:
            ip = view.ask_ip()
            port = view.ask_port()
            argument = view.ask_argument()
            start_scans.nmap_search_start(ip=ip,ports=port,argument=argument)
        elif choice == 2:
            ip = view.ask_ip()
            start_scans.sql_search_start(url=ip)
        elif choice == 3:
            url = view.ask_site()
            start_scans.xss_search_start(url=url)
        elif choice == 4:
            url = view.ask_site()
            start_scans.sql_search_start(url=url)
        elif choice == 5:
            url = view.ask_site()
            start_scans.whois_search_start(url=url)
        elif choice == 6:
            url = view.ask_site()
            start_scans.dirsearch_search_start(url=url)
        elif choice == 7:
            ip = view.ask_ip()
            port = view.ask_port()
            start_scans.ssh_bruteforce_start(ip=ip, port=port)
        elif choice == 8:
            ip = view.ask_ip()
            port = view.ask_port()
            login = view.ask_login()
            password = view.ask_password()
            start_scans.ssh_connect_using_password_start(ip=ip, port=port, login=login, password=password)
        elif choice == 9:
            username = view.ask_name()
            start_scans.maigret_search_start(username=username)
        elif choice == 10:
            phone = view.ask_number()
            start_scans.phone_search_start(phone=phone)
    except KeyboardInterrupt:
        pass
