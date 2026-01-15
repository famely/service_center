import json
import os

FILE = "requests.json"


def load_requests():
    if os.path.exists(FILE):
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_requests(data):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def add_request(data):
    name = input("Имя клиента: ")
    device = input("Устройство: ")
    problem = input("Проблема: ")

    request = {
        "name": name,
        "device": device,
        "problem": problem,
        "status": "Новая"
    }

    data.append(request)
    save_requests(data)
    print("✅ Заявка добавлена")


def show_requests(data):
    if not data:
        print("Заявок нет")
        return

    for i, r in enumerate(data, 1):
        print(f"{i}. {r['name']} — {r['device']} — {r['problem']} — Статус: {r['status']}")


def change_status(data):
    show_requests(data)
    if not data:
        return

    index = int(input("Введите номер заявки: ")) - 1
    if 0 <= index < len(data):
        new_status = input("Новый статус (Новая / В работе / Готово): ")
        data[index]["status"] = new_status
        save_requests(data)
        print("✅ Статус обновлён")
    else:
        print("❌ Неверный номер")


def main():
    data = load_requests()

    while True:
        print("\n1 — Добавить заявку")
        print("2 — Показать заявки")
        print("3 — Изменить статус")
        print("4 — Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            add_request(data)
        elif choice == "2":
            show_requests(data)
        elif choice == "3":
            change_status(data)
        elif choice == "4":
            break
        else:
            print("❌ Неверный выбор")


if __name__ == "__main__":
    main()