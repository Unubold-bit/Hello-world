import os
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText

state = {"path": None, "saved": ""}

root = tk.Tk()
root.geometry("700x450")

status = tk.Label(root, text="", anchor="w")
status.pack(side="bottom", fill="x")

text = ScrolledText(root, wrap="word", undo=True, font=("Arial", 12))
text.pack(fill="both", expand=True)


def get_text():
    return text.get("1.0", "end-1c")


def refresh():
    if get_text() == state["saved"]:
        star = ""
    else:
        star = "*"

    if state["path"] is None:
        name = "Untitled"
    else:
        name = os.path.basename(state["path"])

    root.title(star + name + " - Text Editor")
    status.config(text="UTF-8 | " + str(len(get_text())) + " тэмдэгт")


def on_modified(event):

    if text.edit_modified():
        refresh()
        text.edit_modified(False) 


def save_to_file(path):
    value = get_text()
    try:
        with open(path, "w", encoding="utf-8") as file:
            file.write(value)
    except OSError as error:
        messagebox.showerror("Алдаа", "Хадгалж чадсангүй:\n" + str(error))
        return False

    state["path"] = path
    state["saved"] = value
    refresh()
    return True


def save_as():
    path = filedialog.asksaveasfilename(defaultextension=".txt")
    if path == "":
        return False      
    return save_to_file(path)


def save():
    if state["path"] is None:
        return save_as()
    return save_to_file(state["path"])


def can_discard():
    if get_text() == state["saved"]:
        return True        

    answer = messagebox.askyesnocancel("Анхааруулга", "Хадгалаагүй өөрчлөлт байна. Хадгалах уу?")

    if answer is None:    
        return False

    if answer is True:     
        result = save()
        return result

    return True             


def set_document(value, path):
    text.delete("1.0", "end")
    text.insert("1.0", value)
    state["path"] = path
    state["saved"] = value
    text.edit_reset()          
    text.edit_modified(False)
    refresh()


def new_file():
    if can_discard() == False:
        return
    set_document("", None)


def open_file():
    if can_discard() == False:
        return

    path = filedialog.askopenfilename()
    if path == "":
        return

    try:
        with open(path, "r", encoding="utf-8") as file:
            value = file.read()
    except UnicodeDecodeError:
        messagebox.showerror("Алдаа", "Файл UTF-8 биш байна.")
        return
    except OSError as error:
        messagebox.showerror("Алдаа", "Нээж чадсангүй:\n" + str(error))
        return

    set_document(value, path)


def exit_app():
    if can_discard() == True:
        root.destroy()


def key_new(event):
    new_file()
    return "break"


def key_open(event):
    open_file()
    return "break"


def key_save(event):
    save()
    return "break"


menubar = tk.Menu(root)
file_menu = tk.Menu(menubar, tearoff=0)
file_menu.add_command(label="New", accelerator="Ctrl+N", command=new_file)
file_menu.add_command(label="Open", accelerator="Ctrl+O", command=open_file)
file_menu.add_command(label="Save", accelerator="Ctrl+S", command=save)
file_menu.add_command(label="Save As", command=save_as)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_app)
menubar.add_cascade(label="File", menu=file_menu)
root.config(menu=menubar)

text.bind("<<Modified>>", on_modified)
text.bind("<Control-n>", key_new)
text.bind("<Control-o>", key_open)
text.bind("<Control-s>", key_save)
root.protocol("WM_DELETE_WINDOW", exit_app)

refresh()
root.mainloop()