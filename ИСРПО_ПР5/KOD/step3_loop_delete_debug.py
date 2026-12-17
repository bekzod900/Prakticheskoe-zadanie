tasks = [
    {"id": 1, "title": "Задача 1", "done": True},
    {"id": 2, "title": "Задача 2", "done": True},
    {"id": 3, "title": "Задача 3", "done": False}
]

def list_tasks():
    print("\n--- Список задач ---")
    for task in tasks:
        status = "V" if task["done"] else "X"
        print(f"[{status}] ID: {task['id']} | {task['title']}")
    print("--------------------")

def delete_completed_tasks():
    print("\nУдаление выполненных задач...")
    for task in tasks:
        print(f"[DEBUG] Проверяем: {task}")
        if task["done"] == True:
            tasks.remove(task)
            print(f"[DEBUG] Удалили: {task['title']}. Осталось в списке: {[t['title'] for t in tasks]}")

print("До удаления:")
list_tasks()

delete_completed_tasks()

print("\nПосле удаления:")
list_tasks()
