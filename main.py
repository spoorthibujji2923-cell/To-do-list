# Attractive To-Do List using Tkinter

import tkinter as tk
from tkinter import messagebox

# ---------------- FUNCTIONS ---------------- #

def add_task():
    task = entry_task.get()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task!")
    else:
        listbox.insert(tk.END, "✔ " + task)
        entry_task.delete(0, tk.END)


def delete_task():
    try:
        selected_task = listbox.curselection()[0]
        listbox.delete(selected_task)
    except:
        messagebox.showerror("Error", "Please select a task!")


def mark_done():
    try:
        selected_task = listbox.curselection()[0]
        task = listbox.get(selected_task)

        listbox.delete(selected_task)
        listbox.insert(tk.END, "✅ " + task)

    except:
        messagebox.showerror("Error", "Please select a task!")


def clear_tasks():
    listbox.delete(0, tk.END)


# ---------------- WINDOW ---------------- #

root = tk.Tk()
root.title("✨ Attractive To-Do List")
root.geometry("500x600")
root.config(bg="#1e1e2f")

# ---------------- TITLE ---------------- #

title = tk.Label(
    root,
    text="📝 TO-DO LIST",
    font=("Arial", 24, "bold"),
    bg="#1e1e2f",
    fg="#00ffcc"
)
title.pack(pady=20)

# ---------------- INPUT FRAME ---------------- #

input_frame = tk.Frame(root, bg="#1e1e2f")
input_frame.pack(pady=10)

entry_task = tk.Entry(
    input_frame,
    width=25,
    font=("Arial", 16),
    bd=3,
    relief=tk.GROOVE
)
entry_task.grid(row=0, column=0, padx=10)

btn_add = tk.Button(
    input_frame,
    text="➕ Add",
    font=("Arial", 12, "bold"),
    bg="#00cc66",
    fg="white",
    padx=10,
    command=add_task
)
btn_add.grid(row=0, column=1)

# ---------------- LISTBOX ---------------- #

list_frame = tk.Frame(root)
list_frame.pack(pady=20)

scrollbar = tk.Scrollbar(list_frame)

listbox = tk.Listbox(
    list_frame,
    width=40,
    height=15,
    font=("Arial", 14),
    bg="#2d2d44",
    fg="white",
    selectbackground="#00ccff",
    activestyle="none",
    yscrollcommand=scrollbar.set
)

scrollbar.config(command=listbox.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
listbox.pack()

# ---------------- BUTTON FRAME ---------------- #

button_frame = tk.Frame(root, bg="#1e1e2f")
button_frame.pack(pady=20)

btn_done = tk.Button(
    button_frame,
    text="✅ Done",
    font=("Arial", 12, "bold"),
    bg="#3399ff",
    fg="white",
    width=12,
    command=mark_done
)
btn_done.grid(row=0, column=0, padx=10, pady=10)

btn_delete = tk.Button(
    button_frame,
    text="🗑 Delete",
    font=("Arial", 12, "bold"),
    bg="#ff4d4d",
    fg="white",
    width=12,
    command=delete_task
)
btn_delete.grid(row=0, column=1, padx=10, pady=10)

btn_clear = tk.Button(
    button_frame,
    text="❌ Clear All",
    font=("Arial", 12, "bold"),
    bg="#ff9933",
    fg="white",
    width=12,
    command=clear_tasks
)
btn_clear.grid(row=0, column=2, padx=10, pady=10)

# ---------------- FOOTER ---------------- #

footer = tk.Label(
    root,
    text="✨ Made with Python & Tkinter",
    font=("Arial", 10, "italic"),
    bg="#1e1e2f",
    fg="lightgray"
)
footer.pack(side=tk.BOTTOM, pady=10)

# ---------------- RUN ---------------- #

root.mainloop()