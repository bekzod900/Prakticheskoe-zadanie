tasks = []

def add_task(title):
    task = {"id": len(tasks) + 1, "title": title, "done": False}
    tasks.append(task)

def list_tasks():
    print("\n--- Список задач ---")
    for i in range(len(tasks)):
        status = "V" if tasks[i]["done"] else "X"
        print(f"[{status}] ID: {tasks[i]['id']} | {tasks[i]['title']}")
    print("--------------------")

def mark_task_done(task_id):
    print(f"[DEBUG] Ищем задачу с task_id = {task_id}")
    print(f"[DEBUG] Но в списке по индексу [{task_id}] находится: {tasks[task_id]}")
    tasks[task_id]["done"] = True
    print(f"Задача с ID {task_id} выполнена.")

add_task("Задача 1")
add_task("Задача 2")
add_task("Задача 3")

mark_task_done(1)
list_tasks()

# Вызовет IndexError:
mark_task_done(3)
