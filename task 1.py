from tkinter import *
from tkinter import messagebox


class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("500x500")

        self.tasks = []

        title = Label(root, text="To-Do List", font=("Arial", 18, "bold"))
        title.pack(pady=10)

        self.task_entry = Entry(root, font=("Arial", 14), width=30)
        self.task_entry.pack(pady=10)

        add_button = Button(root, text="Add Task", width=15, command=self.add_task)
        add_button.pack(pady=5)

        self.task_listbox = Listbox(root, font=("Arial", 12), width=45, height=15)
        self.task_listbox.pack(pady=10)

        update_button = Button(root, text="Update Task", width=15, command=self.update_task)
        update_button.pack(pady=5)

        delete_button = Button(root, text="Delete Task", width=15, command=self.delete_task)
        delete_button.pack(pady=5)

        complete_button = Button(root, text="Mark Complete", width=15, command=self.complete_task)
        complete_button.pack(pady=5)

    def add_task(self):
        task = self.task_entry.get().strip()
        if task:
            self.tasks.append({"task": task, "done": False})
            self.task_entry.delete(0, END)
            self.refresh()
        else:
            messagebox.showwarning("Warning", "Enter a task")

    def update_task(self):
        selected = self.task_listbox.curselection()
        if selected:
            new_task = self.task_entry.get().strip()
            if new_task:
                index = selected[0]
                self.tasks[index]["task"] = new_task
                self.task_entry.delete(0, END)
                self.refresh()
            else:
                messagebox.showwarning("Warning", "Enter a new task")
        else:
            messagebox.showwarning("Warning", "Select a task")

    def delete_task(self):
        selected = self.task_listbox.curselection()
        if selected:
            del self.tasks[selected[0]]
            self.refresh()
        else:
            messagebox.showwarning("Warning", "Select a task")

    def complete_task(self):
        selected = self.task_listbox.curselection()
        if selected:
            self.tasks[selected[0]]["done"] = True
            self.refresh()
        else:
            messagebox.showwarning("Warning", "Select a task")

    def refresh(self):
        self.task_listbox.delete(0, END)
        for task in self.tasks:
            status = "✔" if task["done"] else "✖"
            self.task_listbox.insert(END, f"{status} {task['task']}")


root = Tk()
app = TodoApp(root)
root.mainloop()
