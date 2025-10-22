"""
To-Do List CLI Application
Features: Add, view, delete, and mark tasks complete
Storage: Tasks are saved to tasks.txt file
"""

import os


def load_tasks(filename):
    """
    Load tasks from file and return list of task dictionaries.
    Each task has: id (int), text (str), done (bool)
    """
    tasks = []

    # Create file if it doesn't exist
    if not os.path.exists(filename):
        with open(filename, "w") as file:
            pass
        return tasks

    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if line:  # Skip empty lines
                    parts = line.split("|")
                    if len(parts) == 3:
                        task = {
                            "id": int(parts[0]),
                            "text": parts[1],
                            "done": parts[2] == "1",
                        }
                        tasks.append(task)
    except FileNotFoundError:
        pass
    except Exception as e:
        print(f"Error loading tasks: {e}")

    return tasks


def save_tasks(filename, tasks):
    """
    Write tasks list to file.
    Format: id|text|done (0 or 1)
    """
    try:
        with open(filename, "w") as file:
            for task in tasks:
                done_flag = "1" if task["done"] else "0"
                file.write(f"{task['id']}|{task['text']}|{done_flag}\n")
    except Exception as e:
        print(f"Error saving tasks: {e}")


def get_next_id(tasks):
    """
    Return next unused task ID.
    """
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def add_task(tasks, text):
    """
    Append a new task with the given text.
    """
    new_task = {"id": get_next_id(tasks), "text": text, "done": False}
    tasks.append(new_task)
    print(f"✓ Task added successfully with ID: {new_task['id']}")


def view_tasks(tasks):
    """
    Display all tasks with their ID, status, and text.
    """
    if not tasks:
        print("\n📋 No tasks found. Your to-do list is empty!")
        return

    print("\n" + "=" * 60)
    print("📋 YOUR TO-DO LIST")
    print("=" * 60)

    for task in tasks:
        status = "✓" if task["done"] else "✗"
        status_text = "DONE" if task["done"] else "TODO"
        print(f"{task['id']:3d}. [{status}] {task['text']:40s} [{status_text}]")

    print("=" * 60)
    print(
        f"Total tasks: {len(tasks)} | Completed: {sum(1 for t in tasks if t['done'])} | Pending: {sum(1 for t in tasks if not t['done'])}"
    )
    print("=" * 60)


def mark_complete(tasks, task_id):
    """
    Mark the task with given ID as complete.
    """
    for task in tasks:
        if task["id"] == task_id:
            if task["done"]:
                print(f"ℹ Task {task_id} is already marked as complete.")
            else:
                task["done"] = True
                print(f"✓ Task {task_id} marked as complete!")
            return True

    print(f"✗ Task with ID {task_id} not found.")
    return False


def delete_task(tasks, task_id):
    """
    Remove the task with given ID from the list.
    """
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            deleted_task = tasks.pop(i)
            print(f"✓ Task {task_id} deleted: '{deleted_task['text']}'")
            return True

    print(f"✗ Task with ID {task_id} not found.")
    return False


def display_menu():
    """
    Display the main menu options.
    """
    print("\n" + "=" * 40)
    print("           TO-DO LIST MENU")
    print("=" * 40)
    print("1. 📋 View All Tasks")
    print("2. ➕ Add New Task")
    print("3. ✓  Mark Task as Complete")
    print("4. 🗑️  Delete Task")
    print("5. 🚪 Exit")
    print("=" * 40)


def main():
    """
    Main function that runs the To-Do List CLI application.
    """
    filename = "tasks.txt"
    tasks = load_tasks(filename)

    print("\n" + "=" * 40)
    print("  Welcome to To-Do List CLI! ✨")
    print("=" * 40)
    print(f"Tasks loaded from: {filename}")

    should_continue = True

    while should_continue:
        display_menu()

        try:
            choice = input("\nSelect your choice (1-5): ").strip()

            if choice == "1":
                # View all tasks
                view_tasks(tasks)

            elif choice == "2":
                # Add new task
                task_text = input("\nEnter task description: ").strip()
                if task_text:
                    add_task(tasks, task_text)
                    save_tasks(filename, tasks)
                else:
                    print("✗ Task description cannot be empty.")

            elif choice == "3":
                # Mark task as complete
                view_tasks(tasks)
                if tasks:
                    try:
                        task_id = int(input("\nEnter task ID to mark complete: "))
                        if mark_complete(tasks, task_id):
                            save_tasks(filename, tasks)
                    except ValueError:
                        print("✗ Please enter a valid task ID (number).")

            elif choice == "4":
                # Delete task
                view_tasks(tasks)
                if tasks:
                    try:
                        task_id = int(input("\nEnter task ID to delete: "))
                        confirm = (
                            input(
                                f"Are you sure you want to delete task {task_id}? (y/n): "
                            )
                            .strip()
                            .lower()
                        )
                        if confirm == "y":
                            if delete_task(tasks, task_id):
                                save_tasks(filename, tasks)
                        else:
                            print("✗ Deletion cancelled.")
                    except ValueError:
                        print("✗ Please enter a valid task ID (number).")

            elif choice == "5":
                # Exit
                should_continue = False
                save_tasks(filename, tasks)
                print("\n" + "=" * 40)
                print("  Thanks for using To-Do List CLI!")
                print("  All tasks saved. Goodbye! 👋")
                print("=" * 40 + "\n")

            else:
                print("✗ Invalid choice! Please select a number between 1 and 5.")

        except KeyboardInterrupt:
            print("\n\n✗ Program interrupted. Saving tasks...")
            save_tasks(filename, tasks)
            print("Goodbye! 👋\n")
            break
        except Exception as e:
            print(f"✗ An error occurred: {e}")


if __name__ == "__main__":
    main()
