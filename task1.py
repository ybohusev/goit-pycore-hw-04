def total_salary(path: str):
    entries = []
    try:
        with open(path, 'r', encoding='UTF-8') as file:
            entries = file.readlines()
    except FileNotFoundError:
        print(f'Файл {path} не знайдено')
    except Exception as e:
        print(f'Невідома помилка при відкритті файлу {path}')

    salaries = [float(entry.strip().split(',')[1]) for entry in entries]
    return sum(salaries), sum(salaries)/len(salaries)