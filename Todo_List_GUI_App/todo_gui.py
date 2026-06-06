import tkinter as tk
from tkinter import messagebox

# Create window
root = tk.Tk()
root.title("To-Do List App")
root.geometry("500x550")
root.config(bg="lightblue")

# Title
title = tk.Label(
    root,
    text="📝 TO-DO LIST APPLICATION",
    font=("Arial", 18, "bold"),
    bg="lightblue"
)
title.pack(pady=10)

subtitle = tk.Label(
    root,
    text="Manage Your Daily Tasks",
    font=("Arial", 12),
    bg="lightblue"
)
subtitle.pack()

# Task input
task_entry = tk.Entry(root, width=35, font=("Arial", 14))
task_entry.pack(pady=10)
task_entry.insert(0, "Enter your task here")

# Task list
task_listbox = tk.Listbox(
    root,
    width=40,
    height=12,
    font=("Arial", 12)
)
task_listbox.pack(pady=10)

# Add Task Function
def add_task():
    task = task_entry.get()

    if task != "":
        task_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning(
            "Warning",
            "Please enter a task!"
        )

# Delete Task Function
def delete_task():
    try:
        selected_task = task_listbox.curselection()[0]
        task_listbox.delete(selected_task)
    except:
        messagebox.showwarning(
            "Warning",
            "Please select a task!"
        )

# Clear All Tasks
def clear_tasks():
    task_listbox.delete(0, tk.END)

# Buttons
add_button = tk.Button(
    root,
    text="Add Task",
    width=15,
    bg="green",
    fg="white",
    font=("Arial", 12),
    command=add_task
)
add_button.pack(pady=5)

delete_button = tk.Button(
    root,
    text="Delete Task",
    width=15,
    bg="red",
    fg="white",
    font=("Arial", 12),
    command=delete_task
)
delete_button.pack(pady=5)

clear_button = tk.Button(
    root,
    text="Clear All",
    width=15,
    bg="orange",
    fg="white",
    font=("Arial", 12),
    command=clear_tasks
)
clear_button.pack(pady=5)

# Run App
root.mainloop()