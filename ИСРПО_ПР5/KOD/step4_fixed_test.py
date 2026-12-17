import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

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
    for i in range(len(tasks)):
        status = "V" if tasks[i]["done"] else "X"
        print(f"[{status}] ID: {tasks[i]['id']} | {tasks[i]['title']}")
    print("--------------------")

def mark_task_done(task_id):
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
            logging.info(f"Задача с ID {task_id} удалена.")
            return
    logging.error(f"Ошибка удаления: задача с ID {task_id} не найдена.")

def delete_completed_tasks():
    print("\nУдаление выполненных задач...")
    for task in tasks[:]:
        if task["done"] == True:
            tasks.remove(task)
    print("Выполненные задачи удалены.")

def safe_process_id(user_input, action):
    try:
        task_id = int(user_input)
        action(task_id)
    except ValueError:
        print(f"Ошибка ввода ('{user_input}'): введите корректное числовое ID.")

add_task("Задача 1")
add_task("Задача 2")
add_task("Задача 3")
list_tasks()

safe_process_id("1", mark_task_done)
safe_process_id("2", mark_task_done)
list_tasks()

delete_completed_tasks()
list_tasks()

safe_process_id("99", delete_task)
safe_process_id("abc", mark_task_done)
safe_process_id("3", delete_task)
