def get_cats_info(path: str):
    entries = []
    try:
        with open(path, 'r', encoding='UTF-8') as file:
            entries = file.readlines()
    except FileNotFoundError:
        print(f'Файл {path} не знайдено')
    except Exception as e:
        print(f'Невідома помилка при відкритті файлу {path}')

    cats = []
    for entry in entries:
        cat = entry.strip().split(',')
        cats.append({'id': cat[0], 'name': cat[1], 'age': cat[2]})

    return cats