import sys
from pathlib import Path
from colorama import Fore

def print_usage():
    print('usage: python task3.py path/to/dir')

def print_entry(name: str, is_file: bool, level: int):
    tabs = level*'   '
    if is_file:
        print(f'{Fore.GREEN}{tabs}{name}{Fore.RESET}')
    else:
        print(f'{Fore.BLUE}{tabs}{name}/{Fore.RESET}')

def walk(path: Path, level=0):
    if path.is_file():
        print_entry(path.name, True, level)
    
    for entry in path.iterdir():
        if entry.is_dir():
            print_entry(entry.name, False, level)
            walk(entry, level+1)
        elif entry.is_file():
            print_entry(entry.name, True, level)


def main():
    if len(sys.argv) != 2:
        print_usage()
        sys.exit(1)

    path = Path(sys.argv[1])
    if not path.exists():
        print(f'Path {path} not exists')
        sys.exit(1)
    
    walk(path)

if __name__ == '__main__':
    main()