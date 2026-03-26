def check_triangle(a, b, c):
    """Перевіряє існування та тип трикутника."""
    # Сортуємо сторони, щоб c завжди була найбільшою (потенційна гіпотенуза)
    sides = sorted([a, b, c])
    a_min, b_mid, c_max = sides[0], sides[1], sides[2]
    
    exists = (a_min + b_mid) > c_max
    is_right = False
    
    if exists:
        # Перевірка теореми Піфагора: a^2 + b^2 = c^2
        if abs(a_min**2 + b_mid**2 - c_max**2) < 1e-9:
            is_right = True
            
    return exists, is_right, a_min, b_mid, c_max

def get_text(key, lang):
    """Функція для перекладу тексту."""
    translations = {
        'uk': {
            'lang_name': 'Українська',
            'exists': 'Трикутник з сторонами {}, {}, {} існує.',
            'not_exists': 'Трикутник з такими сторонами не існує.',
            'is_right': 'Трикутник є прямокутним',
            'not_right': 'Трикутник не є прямокутним',
            'hypo': 'Гіпотенуза',
            'cathet': 'Катет',
            'saved': 'Дані збережено в файл',
            'input_sides': 'Введіть сторони трикутника a, b, c: ',
            'input_lang': 'Введіть мову інтерфейсу (uk/en): '
        },
        'en': {
            'lang_name': 'English',
            'exists': 'Triangle with sides {}, {}, {} exists.',
            'not_exists': 'Triangle with such sides does not exist.',
            'is_right': 'The triangle is right-angled',
            'not_right': 'The triangle is not right-angled',
            'hypo': 'Hypotenuse',
            'cathet': 'Leg',
            'saved': 'Data saved to file',
            'input_sides': 'Enter triangle sides a, b, c: ',
            'input_lang': 'Enter interface language (uk/en): '
        }
    }
    # Якщо мова некоректна, використовуємо 'uk'
    selected_lang = lang if lang in translations else 'uk'
    return translations[selected_lang].get(key, key)