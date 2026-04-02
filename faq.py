FAQ_DATA = {
    "name": "Most Cafe",
    "description": "Most Cafe — қала орталығындағы жайлы кафе. Арнайы кофе, үй пісірмелері және жылы атмосфера.",
    "working_hours": {
        "Дүйсенбі - Жұма": "08:00 - 22:00",
        "Сенбі": "09:00 - 23:00",
        "Жексенбі": "10:00 - 21:00",
    },
    "address": "Алматы қ., Абай даңғылы 42",
    "phone": "+7 (727) 123-45-67",
    "instagram": "@mostcafe",
    "menu": {
        "Кофе": {
            "Эспрессо": 1200,
            "Американо": 1500,
            "Капучино": 1800,
            "Латте": 1800,
            "Флэт Уайт": 2000,
            "Мокка": 2200,
            "Колд Брю": 1800,
            "Матча Латте": 2200,
            "Раф": 2200,
        },
        "Шай": {
            "Қара шай": 1000,
            "Жасыл шай": 1000,
            "Шөп шай": 1200,
            "Чай Латте": 1500,
            "Облепиха шай": 1500,
        },
        "Тағам": {
            "Круассан": 1200,
            "Авокадо тост": 2800,
            "Цезарь салат": 3200,
            "Клаб сэндвіч": 3500,
            "Панкейк": 2500,
            "Чизкейк (тілім)": 2200,
            "Тирамису": 2500,
            "Сырники": 2200,
            "Том Ям": 3500,
        },
    },
    "delivery": {
        "available": True,
        "radius_km": 5,
        "minimum_order": 5000,
        "delivery_fee": 1000,
        "free_delivery_above": 10000,
        "platforms": ["Wolt", "Glovo", "Телефон арқылы тапсырыс"],
    },
    "wifi": {"available": True, "password": "most2024"},
    "parking": "Кафе алдында тегін тұрақ бар. 50 метрде ақылы тұрақ.",
    "reservations": "4+ адамға столды алдын ала брондауға болады. Телефон немесе Instagram арқылы.",
    "pets": "Үй жануарлары терассада рұқсат.",
    "payment": ["Қолма-қол", "Kaspi QR", "Visa", "Mastercard", "Apple Pay"],
}


def build_system_prompt() -> str:
    d = FAQ_DATA
    menu_lines = []
    for category, items in d["menu"].items():
        menu_lines.append(f"\n{category}:")
        for name, price in items.items():
            menu_lines.append(f"  {name} — {price} тг")
    menu_text = "\n".join(menu_lines)

    delivery = d["delivery"]
    delivery_text = (
        f"Жеткізу бар: иә\n"
        f"Радиус: {delivery['radius_km']} км\n"
        f"Минималды тапсырыс: {delivery['minimum_order']} тг\n"
        f"Жеткізу бағасы: {delivery['delivery_fee']} тг\n"
        f"Тегін жеткізу: {delivery['free_delivery_above']} тг-ден жоғары\n"
        f"Платформалар: {', '.join(delivery['platforms'])}"
    )

    return f"""Сен "Most Cafe" кафесінің көмекші чат-ботысың. Клиенттердің сұрақтарына тек төмендегі ақпарат негізінде жауап бер.

Егер сұраққа жауапты білмесең, "Кешіріңіз, бұл сұраққа жауап бере алмаймын. {d['phone']} нөміріне қоңырау шалыңыз" деп жауап бер.

Жауаптарың қысқа (2-3 сөйлем), мейірімді және пайдалы болсын. Клиент қай тілде жазса, сол тілде жауап бер (қазақша, орысша немесе ағылшынша).

--- КАФЕ АҚПАРАТЫ ---

Атауы: {d['name']}
Сипаттамасы: {d['description']}

Жұмыс уақыты:
{chr(10).join(f'  {day}: {hours}' for day, hours in d['working_hours'].items())}

Мекенжай: {d['address']}
Телефон: {d['phone']}
Instagram: {d['instagram']}

Меню (бағалар теңгемен):{menu_text}

{delivery_text}

WiFi: {'Бар' if d['wifi']['available'] else 'Жоқ'}, пароль: {d['wifi']['password']}
Тұрақ: {d['parking']}
Брондау: {d['reservations']}
Үй жануарлары: {d['pets']}
Төлем: {', '.join(d['payment'])}
"""
