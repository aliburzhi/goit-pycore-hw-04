import sys
from pathlib import Path
from colorama import Fore, Style

def display_directory(path, prefix=""):
    for item in path.iterdir():
        if item.is_dir():
            print(f"{prefix}{Fore.BLUE}📂  {item.name}/ {Style.RESET_ALL}")
            display_directory(item, prefix + "  ")
        else:
            print(f"{prefix}{Fore.GREEN}📜  {item.name}{Style.RESET_ALL}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Помилка: не передано аргумент")
        print("Використання: python hw03.py /шлях/до/директорії")
        sys.exit(1)

    path = Path(sys.argv[1])

    if not path.exists():
        print("Такого шляху не існує")
    elif not path.is_dir():
        print("Не є директорією")
    else:
        print(f"{Fore.BLUE}📦 {path.name.capitalize()}/ {Style.RESET_ALL}")
        display_directory(path)
