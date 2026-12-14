import tkinter as tk
import customtkinter

window = customtkinter.CTk()
window.title("To Do List")
window.geometry("600x400")

tasks = []
task_widgets = []  # keep track of each task's frame so we can remove it

def store():
    new_task = entry_str.get()
    if new_task:
        tasks.append(new_task)
        entry_str.set("")
        refresh_list()

def delete_task(index):
    tasks.pop(index)
    refresh_list()

def on_enter(event):
    store()

def refresh_list():
    """Redraw all task rows in the list_frame."""
    for widget in list_frame.winfo_children():
        widget.destroy()
    task_widgets.clear()

    for i, task in enumerate(tasks):
        row = customtkinter.CTkFrame(master=list_frame)
        row.pack(fill="x", padx=5, pady=4)

        task_label = customtkinter.CTkLabel(
            master=row, text=task, font=("arial", 18), anchor="w"
        )
        task_label.pack(side="left", padx=10, pady=5, fill="x", expand=True)

        delete_button = customtkinter.CTkButton(
            master=row,
            text="✕",
            font=("arial", 16),
            width=30,
            height=30,
            fg_color="#b33636",
            hover_color="#8a2929",
            command=lambda idx=i: delete_task(idx),
        )
        delete_button.pack(side="right", padx=10, pady=5)

        task_widgets.append(row)

label = customtkinter.CTkLabel(window, text="To Do List", font=("arial", 30))
label.pack(side = "top", padx = 10)

input_frame = customtkinter.CTkFrame(master = window)
input_frame.pack(pady = 10)

entry_str = tk.StringVar()
entry = customtkinter.CTkEntry(master = input_frame, font=("arial", 20), width=300, height=60, textvariable = entry_str)
entry.pack(side = "left", padx = 10)

button = customtkinter.CTkButton(master = input_frame, text = " + ", font=("arial", 20), width=60, height=60, command=store)
button.pack(side = "left", padx = 10)

list_frame = customtkinter.CTkScrollableFrame(master=window, width=540, height=320)
list_frame.pack(pady=10, padx=10, fill="both", expand=True)

window.mainloop()