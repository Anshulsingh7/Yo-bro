# todo.py
# Smart To-Do List App by Anshul Singh
# Class 9, Rawal International School
# Built: November 2025

import os

FILE_NAME = "tasks.txt"

def load_tasks():
    """Load tasks from file if exists"""
    tasks = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            for line in f:
                tasks.append(line.strip())
    return tasks

def save_tasks(tasks):
    """Save tasks to file"""
    with open(FILE_NAME, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def add_task(tasks):
    task = input("Enter task: ").strip()
    if task:
        tasks.append(task)
        print(f"✅ Added: {task}")
    else:
        print("❌ Empty task not added.")

def view_tasks(tasks):
    if not tasks:
        print("📭 No tasks yet! Add one.")
        return
    print("\n📋 Your Tasks:")
    for i, task in enumerate(tasks, 1):
        print(f"   {i}. {task}")
    print()

def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Enter task number to delete: ")) - 1
        if 0 <= num < len(tasks):
            removed = tasks.pop(num)
            print(f"🗑️ Deleted: {removed}")
        else:
            print("❌ Invalid number.")
    except ValueError:
        print("❌ Please enter a number.")

# Main Program
def main():
    print("🎯 Smart To-Do List by Anshul Singh")
    tasks = load_tasks()

    while True:
        print("\n" + "="*40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Exit")
        print("="*40)
        
        choice = input("Choose (1-4): ").strip()
        
        if choice == "1":
            add_task(tasks)
            save_tasks(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            delete_task(tasks)
            save_tasks(tasks)
        elif choice == "4":
            print("👋 Bye! Stay productive!")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()
