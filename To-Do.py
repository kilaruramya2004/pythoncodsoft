import tkinter as tk
from tkinter import messagebox
import os

# File to store tasks
TASKS_FILE = "tasks.txt"


def load_tasks():
    """Load tasks from file."""
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def save_tasks(tasks):
    """Save tasks to file."""
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        for task in tasks:
            f.write(task + "\n")


class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To‑Do List App")
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        # Load saved tasks
        self.tasks = load_tasks()

        # === Widgets ===

        # Title label
        tk.Label(root, text="My To‑Do List", font=("Arial", 16, "bold")).pack(pady=10)

        # Input frame
        input_frame = tk.Frame(root)
        input_frame.pack(pady=5)

        self.entry = tk.Entry(input_frame, width=40, font=("Arial", 12))
        self.entry.pack(side=tk.LEFT, padx=5)

        self.add_button = tk.Button(
            input_frame, text="Add Task", font=("Arial", 10), command=self.add_task
        )
        self.add_button.pack(side=tk.LEFT, padx=5)

        # Listbox to show tasks
        self.listbox = tk.Listbox(root, width=50, height=12, font=("Arial", 11))
        self.listbox.pack(pady=10)

        # Buttons frame
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)

        self.remove_button = tk.Button(
            btn_frame, text="Remove Task", font=("Arial", 10), command=self.remove_task
        )
        self.remove_button.pack(side=tk.LEFT, padx=10)

        # Load existing tasks into listbox
        self.refresh_tasks()

    def refresh_tasks(self):
        """Refresh listbox to show current tasks."""
        self.listbox.delete(0, tk.END)
        for task in self.tasks:
            self.listbox.insert(tk.END, task)

    def add_task(self):
        """Add a new task."""
        task = self.entry.get().strip()
        if not task:
            messagebox.showwarning("Empty", "Please enter a task.")
            return
        self.tasks.append(task)
        save_tasks(self.tasks)
        self.refresh_tasks()
        self.entry.delete(0, tk.END)

    def remove_task(self):
        """Remove selected task."""
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("No selection", "Select a task to remove.")
            return
        index = selected[0]
        removed = self.tasks.pop(index)
        save_tasks(self.tasks)
        self.refresh_tasks()
        messagebox.showinfo("Removed", f"Removed: {removed}")


if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()