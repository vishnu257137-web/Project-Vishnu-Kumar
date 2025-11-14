import tkinter as tk
from tkinter import messagebox

def add_task():
    task = entry.get().strip()
    if task:
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Task cannot be empty!")

def remove_task():
    try:
        selected_index = listbox.curselection()[0]
        listbox.delete(selected_index)
        entry.delete(0, tk.END)
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to remove!")

def update_task():
    try:
        selected_index = listbox.curselection()[0]
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to update!")
        return

    new_task = entry.get().strip()
    if not new_task:
        messagebox.showwarning("Warning", "Updated task cannot be empty!")
        return

    # replace the item at the selected index
    listbox.delete(selected_index)
    listbox.insert(selected_index, new_task)
    entry.delete(0, tk.END)

def on_item_double_click(event):
    """Load clicked item into the entry for easy editing."""
    try:
        index = listbox.curselection()[0]
        value = listbox.get(index)
        entry.delete(0, tk.END)
        entry.insert(0, value)
    except IndexError:
        pass

def exit_app():
    root.destroy()

# --- UI setup ---
root = tk.Tk()
root.title("To-Do List App")
root.geometry("400x420")
root.config(bg="#f5f5f5")

title_label = tk.Label(root, text="To-Do List", font=("Helvetica", 16, "bold"), bg="#f5f5f5")
title_label.pack(pady=(10, 5))

entry = tk.Entry(root, width=40, font=("Arial", 12))
entry.pack(pady=(0, 10), padx=10)

listbox = tk.Listbox(root, width=45, height=12, font=("Arial", 12))
listbox.pack(pady=(0, 10), padx=10)
listbox.bind("<Double-Button-1>", on_item_double_click)

btn_frame = tk.Frame(root, bg="#f5f5f5")
btn_frame.pack(pady=5)

add_btn = tk.Button(btn_frame, text="Add Task", width=12, command=add_task)
add_btn.grid(row=0, column=0, padx=6)

remove_btn = tk.Button(btn_frame, text="Remove Task", width=12, command=remove_task)
remove_btn.grid(row=0, column=1, padx=6)

update_btn = tk.Button(btn_frame, text="Update Task", width=12, command=update_task)
update_btn.grid(row=0, column=2, padx=6)

exit_btn = tk.Button(root, text="Exit", width=12, command=exit_app)
exit_btn.pack(pady=10)

root.mainloop()
