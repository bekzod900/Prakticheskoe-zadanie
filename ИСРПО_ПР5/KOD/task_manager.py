import logging

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

tasks = []

def add_task(title):
    if not title:
        print("Ошибка: название задачи не может быть пустым.")
        return
    task = {"id": len(tasks) + 1, "title": title, "done": False}
    tasks.append(task)
    print(f"Задача '{title}' добавлена.")

def list_tasks():
    print("\n--- Список задач ---")
    if not tasks:
        print("Список пуст.")
        return
    # Исправлена ошибка №1: убрано "- 1" из range(len(tasks))
    for i in range(len(tasks)):
        status = "V" if tasks[i]["done"] else "X"
        print(f"[{status}] ID: {tasks[i]['id']} | {tasks[i]['title']}")
    print("--------------------")

def mark_task_done(task_id):
    # Исправлена ошибка №2: поиск задачи по ключу 'id' вместо индекса
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            print(f"Задача с ID {task_id} выполнена.")
            return
    print("Задача с таким ID не найдена.")

def delete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            # Замена print на logging.info
            logging.info(f"Задача с ID {task_id} удалена.")
            return
    # Замена print на logging.error
    logging.error(f"Ошибка удаления: задача с ID {task_id} не найдена.")

def delete_completed_tasks():
    print("\nУдаление выполненных задач...")
    # Исправлена ошибка №3: итерация по копии списка tasks[:]
    for task in tasks[:]:
        if task["done"] == True:
            tasks.remove(task)
    print("Выполненные задачи удалены.")

def main():
    while True:
        print("\nМеню:")
        print("1. Добавить задачу")
        print("2. Показать задачи")
        print("3. Отметить задачу как выполненную")
        print("4. Удалить задачу по ID")
        print("5. Удалить все выполненные задачи")
        print("6. Выход")
        
        choice = input("Выберите действие: ")
        
        if choice == '1':
            title = input("Введите название задачи: ")
            add_task(title)
        elif choice == '2':
            list_tasks()
        elif choice == '3':
            # Исправлена ошибка №4: обработка исключения ValueError
            try:
                task_id = int(input("Введите ID задачи: "))
                mark_task_done(task_id)
            except ValueError:
                print("Ошибка: введите корректное числовое значение для ID.")
        elif choice == '4':
            # Исправлена ошибка №4: обработка исключения ValueError
            try:
                task_id = int(input("Введите ID задачи: "))
                delete_task(task_id)
            except ValueError:
                print("Ошибка: введите корректное числовое значение для ID.")
        elif choice == '5':
            delete_completed_tasks()
        elif choice == '6':
            print("Выход.")
            break
        else:
            print("Неверный ввод.")

if __name__ == "__main__":
    main()
