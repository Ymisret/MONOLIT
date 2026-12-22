# MONOLIT

### Network Security & OSINT Toolkit

**Monolit** — консольное приложение на Python, объединяющее инструменты сетевого сканирования, анализа веб-уязвимостей и OSINT-поиска в одном интерфейсе.

## Возможности

- **Nmap** — сканирование сетевых портов.
- **SQLMap** — проверка SQL Injection.
- **XSS** — поиск потенциальных XSS-уязвимостей.
- **LFI** — проверка Local File Inclusion.
- **WHOIS** — получение информации о доменах.
- **Dirsearch** — поиск директорий и файлов.
- **SSH** — подключение к удалённым серверам.
- **SSH Authentication Testing** — проверка SSH-аутентификации.
- **Maigret** — поиск аккаунтов по username.
- **PhoneInfoga** — анализ телефонных номеров.

## Структура проекта

```text
Monolit/
│
├── main.py
├── controller.py
├── view.py
├── start_scans.py
├── config.py
│
├── Nmap/
├── sqlmap.py
├── lfi_test.py
├── Maigret.exe
├── rockyou.txt
│
├── requirements.txt
└── README.md
```

## Установка

**1. Клонирование проекта**

```bash
git clone https://github.com/USERNAME/Monolit.git
cd Monolit
```

**2. Установка зависимостей**

```bash
pip install -r requirements.txt
```

**3. Загрузка rockyou.txt**

Для работы модуля SSH Authentication Testing необходимо скачать словарь `rockyou.txt` и поместить его в корневую директорию проекта.

Важно: файл должен находиться рядом с `start_scans.py`.

**4. Запуск**

```bash
python main.py
```

## Пример запуска

После выполнения команды:

```bash
python main.py
```

В консоли появится главное меню:

```text
       MONOLIT
      BY Ymisret <3

(1) NMAP PORTS CHECK

(2) SQL CHECK

(3) XSS CHECK

(4) LFI CHECK

(5) Whois Search

(6) Parsing Site

(7) SSH connect with using password

(8) SSH connect with password bruteforce

(9) Maigret SearchName

(10) PhoneInfoga Search_Phone

Enter your choice:
```

### Пример выбора инструмента

```text
Enter your choice: 1
Enter a ip address: 192.168.1.10
Enter a port: 80,443
Enter a argument: -sV
```

После ввода параметров приложение запускает выбранный инструмент.

*Результаты зависят от выбранного инструмента и целевой системы.*

## Описание модулей

| Файл | Назначение |
|---|---|
| `main.py` | Главный файл запуска |
| `controller.py` | Управление логикой приложения |
| `view.py` | Консольный интерфейс |
| `start_scans.py` | Реализация инструментов |
| `config.py` | Настройки и API-ключи |

## Используемые технологии

Python, Nmap, SQLMap, Paramiko, Requests, BeautifulSoup4, WHOIS, Dirsearch, Maigret, PhoneInfoga, Colorama.

## Безопасность

Monolit предназначен для образовательных целей, сетевой диагностики и авторизованного тестирования.

Используйте инструменты только на собственных системах или с разрешения их владельцев.

Не публикуйте API-ключи, пароли и конфиденциальные данные в открытом репозитории.

## Автор

**Ymisret**

*Monolit — всё необходимое для сетевого анализа и OSINT в одном месте.*