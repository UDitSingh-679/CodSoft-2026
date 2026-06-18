class TodoApp:
    def __init__(self):
        self.todos = []

    def add_task(self, title):
        if not title.strip():
            print("Task title cannot be empty.")
            return
        new_id = max([task["id"] for task in self.todos], default=0) + 1
        task = {"id": new_id, "title": title, "done": False}
        self.todos.append(task)
        print(f"Task added: {title}")

    def view_tasks(self):
        if not self.todos:
            print("No tasks found.")
            return
        for task in self.todos:
            status = "[x]" if task["done"] else "[ ]"
            print(f"{status} {task['id']}. {task['title']}")

    def update_task(self, task_id, new_title):
        if not new_title.strip():
            print("Task title cannot be empty.")
            return
        for task in self.todos:
            if task["id"] == task_id:
                task["title"] = new_title
                print(f"Task updated: {new_title}")
                return
        print("Task not found.")

    def delete_task(self, task_id):
        before = len(self.todos)
        self.todos = [t for t in self.todos if t["id"] != task_id]
        if len(self.todos) < before:
            print("Task deleted.")
        else:
            print("Task not found.")

    def mark_done(self, task_id):
        for task in self.todos:
            if task["id"] == task_id:
                task["done"] = not task["done"]
                print(f"Task marked as {'done' if task['done'] else 'not done'}.")
                return
        print("Task not found.")

def main():
    app = TodoApp()
    while True:
        print("\n--- To-Do List ---")
        print("1. View tasks")
        print("2. Add task")
        print("3. Update task")
        print("4. Delete task")
        print("5. Mark task done/undone")
        print("0. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            app.view_tasks()
        elif choice == "2":
            title = input("Enter task title: ")
            app.add_task(title)
        elif choice == "3":
            app.view_tasks()
            try:
                task_id = int(input("Enter task ID to update: "))
            except ValueError:
                print("Please enter a valid number.")
                continue
            new_title = input("Enter new title: ")
            app.update_task(task_id, new_title)
        elif choice == "4":
            app.view_tasks()
            try:
                task_id = int(input("Enter task ID to delete: "))
            except ValueError:
                print("Please enter a valid number.")
                continue
            app.delete_task(task_id)
        elif choice == "5":
            app.view_tasks()
            try:
                task_id = int(input("Enter task ID to mark done/undone: "))
            except ValueError:
                print("Please enter a valid number.")
                continue
            app.mark_done(task_id)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
