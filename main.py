import json

class TaskManager:
    def __init__(self, filename='tasks.json'):
        self.filename = filename
        self.tasks = self.load_tasks()

    def load_tasks(self):
        try:
            with open(self.filename, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def add_task(self, task_name):
        self.tasks.append({"name": task_name, "status": "Pending"})
        self.save_tasks()
        print(f"Task '{task_name}' added successfully!")

    def save_tasks(self):
        with open(self.filename, 'w') as f:
            json.dump(self.tasks, f, indent=4)

    def show_tasks(self):
        if not self.tasks:
            print("No tasks found.")
        for idx, task in enumerate(self.tasks, 1):
            print(f"{idx}. {task['name']} - [{task['status']}]")

if __name__ == "__main__":
    manager = TaskManager()
    print("--- Microsoft Developer Demo: Task Manager ---")
    manager.add_task("Test Microsoft Graph API")
    manager.show_tasks()