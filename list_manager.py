def add_item(items, new_item):
    items.append(new_item)
    print(f"Додано: {new_item}")


def remove_item(items, item_to_remove):
    if item_to_remove in items:
        items.remove(item_to_remove)
        print(f"Видалено: {item_to_remove}")
    else:
        print(f"Елемент '{item_to_remove}' не знайдено у списку.")


def show_items(items):
    print("\nПоточний список:")
    if not items:
        print("Список порожній.")
    for index, item in enumerate(items, start=1):
        print(f"{index}. {item}")

def count_items(items):
    print(f"Загальна кількість елементів у списку: {len(items)}")
        
def clear_list(items):
    items.clear()
    print("\nСписок повністю очищено.")

if __name__ == "__main__":
    my_list = []
    add_item(my_list, "Вивчити основи Git")
    add_item(my_list, "Створити репозиторій на GitHub")
    add_item(my_list, "Зробити перший push")
    show_items(my_list)
    remove_item(my_list, "Створити репозиторій на GitHub")
    show_items(my_list)
    clear_list(my_list)
    show_items(my_list)