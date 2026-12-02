import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import sqlite3

conn = sqlite3.connect('student.db')
cursor = conn.cursor()

def init_db():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            course INTEGER
        )""")
    
    conn.commit()

init_db()

def add():
    name = name_entry.get().strip()
    course = course_combobox.get().strip()

    if name == "":
        messagebox.showwarning("Name not founded", "Enter your name!")
        return
    elif not course:
        messagebox.showwarning("Course not founded","Select your course!")
        return

    cursor.execute("""
    INSERT INTO students (name, course) VALUES (?, ?)""", (name, course))

    conn.commit()

    name_entry.delete(0, "end")
    course_combobox.set("")

    load_students()

    return

def load_students(keyword=""):
    tree.delete(*tree.get_children())

    if keyword == "":
        cursor.execute("""
        SELECT id, name, course FROM students
        """)
    elif keyword != "":
        cursor.execute("""
        SELECT id, name, course FROM students WHERE name LIKE ?
        """, ("%" + keyword + "%",))

    rows = cursor.fetchall()
    for row in rows:
        tree.insert("", "end", iid=row[0], values=(row[1], row[2]))

    conn.commit()
    

def remove():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Not selected", "Select a row please?")
        return
    item_id = selected[0]

    cursor.execute("""
    DELETE FROM students WHERE id=?""", (item_id,))

    conn.commit()
    load_students()

def select_student(event):
    selected = tree.selection()
    if not selected:                     
        return
    values = tree.item(selected[0], "values") 
    name_entry.delete(0, "end")
    name_entry.insert(0, values[0])
    course_combobox.set(values[1])


def update_student():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Not selected", "Select a row please!")
        return

    name = name_entry.get().strip()
    course = course_combobox.get().strip()

    if name == "":
        messagebox.showwarning("Name not found", "Enter the name!")
        return
    if not course:
        messagebox.showwarning("Course not found", "Select the course!")
        return

    cursor.execute(
        "UPDATE students SET name = ?, course = ? WHERE id = ?",
        (name, course, selected[0])
    )
    conn.commit()
    load_students()

    name_entry.delete(0, "end")
    course_combobox.set("")


def main():
    global tree, name_entry, course_combobox

    root = tk.Tk()
    root.geometry("500x420")
    root.title("Student Management UI")

    name_label = tk.Label(root, text="Name", font=("Arial", 10, "bold"))
    name_label.grid(column=0, row=0)

    name_entry = tk.Entry(root)
    name_entry.grid(column=1, row=0, sticky="ew", padx=5, pady=5)

    course_label = tk.Label(root, text="Course")
    course_label.grid(column=0, row=1, padx=5, pady=5)

    n = tk.StringVar()
    options = [1, 2, 3, 4, 5]
    course_combobox = ttk.Combobox(root, width=27, textvariable=n, values=options, state="readonly")
    course_combobox.grid(column=1, row=1, padx=5, pady=5, sticky="ew")

    tree = ttk.Treeview(root, show="headings", columns=("name", "course"), height=6)
    tree.heading("name", text="name")
    tree.heading("course", text="course")

    tree.column("name", width=100, anchor="w")
    tree.column("course", width=50, anchor="w")

    tree.grid(row=2, column=0, columnspan=2, padx=10, pady=10)
    tree.bind("<<TreeviewSelect>>", select_student)   

    button_frame = tk.Frame(root)
    button_frame.grid(row=3, column=0, columnspan=2, pady=5)

    add_button = tk.Button(button_frame, text="Нэмэх", width=12, bg="#2477b8", fg="white", command=add)
    add_button.grid(row=0, column=0, padx=5)

    update_button = tk.Button(button_frame, text="Засах", width=12, bg="#2477b8", fg="white", command=update_student)
    update_button.grid(row=0, column=1, padx=5)

    remove_button = tk.Button(button_frame, text="Устгах", width=12, bg="#2477b8", fg="white", command=remove)
    remove_button.grid(row=0, column=2, padx=5)

    search_label = tk.Label(root, text="Search bar")
    search_label.grid(row=4, column=0, padx=10, pady=10)
    search_entry = tk.Entry(root, width=20)
    search_entry.grid(row=4, column=1, padx=10, pady=10)
    search_entry.bind("<KeyRelease>", lambda event: load_students(search_entry.get()))

    load_students()     
    root.mainloop()

if __name__ == "__main__":
    main()




    
