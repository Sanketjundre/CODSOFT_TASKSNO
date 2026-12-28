import json
import os

FILE = "tasks.json"

# File se purane tasks padhna
def load_tasks():
    if os.path.exists(FILE):
        with open(FILE) as f:
            return json.load(f)
    return []

# Tasks ko file mein save karna
def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2)

# Saare tasks dikhana
def show_tasks(tasks):
    if not tasks:
        print("Abhi koi task nahi hai")
    for number, task in enumerate(tasks, 1):
        mark = "x" if task["done"] else " "
        print(f"{number}. [{mark}] {task['title']}")

# User se task number lena
def pick_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return None
    n = input("Task number: ")
    if n.isdecimal() and 1 <= int(n) <= len(tasks):
        return int(n) - 1
    print("Galat number")
    return None

tasks = load_tasks()

while True:
    print("\n1. Add  2. View  3. Update  4. Done  5. Delete  6. Exit")
    choice = input("Choose: ")

    if choice == "1":
        title = input("Naya task: ").strip()
        if title:
            tasks.append({"title": title, "done": False})
            print("Task add ho gaya")
    elif choice == "2":
        show_tasks(tasks)
    elif choice in ("3", "4", "5"):
        index = pick_task(tasks)
        if index is None:
            continue
        if choice == "3":
            new_title = input("Naya naam: ").strip()
            if new_title:
                tasks[index]["title"] = new_title
        elif choice == "4":
            tasks[index]["done"] = True
        else:
            tasks.pop(index)
        print("Ho gaya")
    elif choice == "6":
        break
    else:
        print("Galat choice")

    save_tasks(tasks)