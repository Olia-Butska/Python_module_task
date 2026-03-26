import json
import os
from utils import check_triangle, get_text

FILENAME = "MyData.json"

def main():
    data = None
    
    # 1. Спроба прочитати дані
    if os.path.exists(FILENAME):
        try:
            with open(FILENAME, 'r', encoding='utf-8') as f:
                data = json.load(f)
                # Перевірка на коректність структури
                if not all(k in data for k in ("a", "b", "c", "lang")):
                    raise ValueError("Некоректні дані")
        except Exception:
            data = None

    # 2. Якщо даних немає або вони некоректні
    if data is None:
        try:
            raw_input = input("Введіть сторони трикутника a, b, c: ").split()
            a, b, c = map(float, raw_input)
            lang = input("Введіть мову інтерфейсу: ").strip().lower()
            
            data = {"a": a, "b": b, "c": c, "lang": lang}
            
            with open(FILENAME, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
            
            print(f"{get_text('saved', lang)} {FILENAME}")
            return # Припиняємо роботу за умовою
        except ValueError:
            print("Помилка введення даних.")
            return

    # 3. Якщо дані успішно прочитані
    lang = data['lang']
    a, b, c = data['a'], data['b'], data['c']
    
    print(f"Мова: {get_text('lang_name', lang)}")
    
    exists, is_right, c1, c2, h = check_triangle(a, b, c)
    
    if exists:
        print(get_text('exists', lang).format(a, b, c))
        if is_right:
            print(get_text('is_right', lang))
            print(f"{get_text('hypo', lang)}: {h}")
            print(f"{get_text('cathet', lang)}1: {c1}")
            print(f"{get_text('cathet', lang)}2: {c2}")
        else:
            print(get_text('not_right', lang))
    else:
        print(get_text('not_exists', lang))

if __name__ == "__main__":
    main()