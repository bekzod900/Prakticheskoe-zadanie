tasks = []

def add_task(title):
    task = {"id": len(tasks) + 1, "title": title, "done": False}
    tasks.append(task)
    print(f"Задача '{title}' добавлена.")

def list_tasks():
    print("\n--- Список задач ---")
    if not tasks:
        print("Список пуст.")
        return
    print(f"[DEBUG] Всего задач в списке: {len(tasks)}")
    for i in range(len(tasks) - 1):
        print(f"[DEBUG] Текущий индекс i = {i}")
        status = "V" if tasks[i]["done"] else "X"
        print(f"[{status}] ID: {tasks[i]['id']} | {tasks[i]['title']}")
    print("--------------------")

add_task("Задача 1")
add_task("Задача 2")
add_task("Задача 3")
list_tasks()
