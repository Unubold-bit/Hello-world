# 1. LAB9

**Student Name:** B. Unubold
**Student ID:** V.IT23C100
**Date:** 12/15/2026

# 2. Objective

In this laboratory work, I created an application to store a student's age, ID code, and name using Python's `tkinter` and `sqlite3` libraries. In addition to managing student records through operations such as deleting, adding, and updating, the application also allows clearing input fields and listing the records.

# 3. Screenshots of the Developed GUI

![Normal state](images\main.png)
![Name prompt/validation](images\name_e.png)
![Age prompt/validation](images\age_m.png)
![ID prompt/validation](images\id_m.png)
![Update prompt](images\fix_m.png)
![Select to delete](images\delete_m.png)
![Delete confirmation](images\delete_c.png)

# 4. Program Source Code

```python
import tkinter as tk
from tkinter import ttk, messagebox
import re
import sqlite3

ID_PATTERN = r"K[0-9]{3}"

conn = sqlite3.connect("student.db")
cursor = conn.cursor()

def init_db():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id TEXT PRIMARY KEY NOT NULL,
            name TEXT NOT NULL,
            age INTEGER NOT NULL CHECK(age > 0)
        )
    """)
    conn.commit()

def load_students():
    tree.delete(*tree.get_children())

    cursor.execute("""
        SELECT id, name, age
        FROM students
        ORDER BY id
    """)

    rows = cursor.fetchall()

    for row in rows:
        tree.insert(
            "",
            "end",
            iid=row[0],
            values=row
        )

    status_label.config(
        text=f"{len(rows)} rows | student.db"
    )

def validate_inputs():
    code = code_entry.get().strip().upper()
    name = name_entry.get().strip()
    age = age_entry.get().strip()

    if not re.fullmatch(ID_PATTERN, code):
        messagebox.showwarning(
            "Error",
            "Code must be in the format K001."
        )
        return None

    if not name:
        messagebox.showwarning(
            "Error",
            "Please enter a name."
        )
        return None

    try:
        age = int(age)

        if age <= 0:
            raise ValueError

    except ValueError:
        messagebox.showwarning(
            "Error",
            "Age must be a positive integer."
        )
        return None

    return code, name, age

def add_data():
    data = validate_inputs()
    if data is None:
        return

    try:
        cursor.execute("""
            INSERT INTO students (id, name, age)
            VALUES (?, ?, ?)
        """, data)

        conn.commit()

    except sqlite3.IntegrityError:
        conn.rollback()

        messagebox.showerror(
            "Error",
            "Duplicate code or invalid data."
        )
        return

    load_students()
    clear_inputs()

def update_data():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a student to update."
        )
        return

    old_id = selected[0]

    data = validate_inputs()

    if data is None:
        return

    code, name, age = data

    try:
        cursor.execute("""
            UPDATE students
            SET id = ?, name = ?, age = ?
            WHERE id = ?
        """, (code, name, age, old_id))

        conn.commit()

    except sqlite3.IntegrityError:
        conn.rollback()

        messagebox.showerror(
            "Error",
            "Duplicate code or invalid data."
        )
        return

    load_students()
    clear_inputs()

def delete_data():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a student to delete."
        )
        return

    db_id = selected[0]

    confirmed = messagebox.askyesno(
        "Confirm",
        f"Are you sure you want to delete the student with code {db_id}?"
    )

    if not confirmed:
        return

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (db_id,)
    )

    conn.commit()

    load_students()
    clear_inputs()

def clear_inputs():
    code_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)

    tree.selection_remove(*tree.selection())

    code_entry.focus_set()

def select_data(event=None):
    selected = tree.selection()

    if not selected:
        return

    values = tree.item(selected[0], "values")

    code_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)

    code_entry.insert(0, values[0])
    name_entry.insert(0, values[1])
    age_entry.insert(0, values[2])

def close_app():
    conn.close()
    root.destroy()

root = tk.Tk()
root.geometry("760x420")
root.title("SQLite CRUD")

inputs_row = tk.Frame(root)
inputs_row.pack(fill="x", padx=15, pady=(15, 5))

code_box = tk.Frame(inputs_row)
code_box.pack(
    side="left", fill="x",
    expand=True, padx=(0, 8)
)

tk.Label(
    code_box, text="Code", font=("Arial", 10)
).pack(anchor="w")

code_entry = tk.Entry(
    code_box, font=("Arial", 11), justify="center"
)
code_entry.pack(fill="x", ipady=4)
code_entry.insert(0, "K001")

name_box = tk.Frame(inputs_row)
name_box.pack(
    side="left", fill="x",
    expand=True, padx=(0, 8)
)

tk.Label(
    name_box, text="Name", font=("Arial", 10)
).pack(anchor="w")

name_entry = tk.Entry(
    name_box, font=("Arial", 11), justify="center"
)
name_entry.pack(fill="x", ipady=4)
name_entry.insert(0, "Bold")

age_box = tk.Frame(inputs_row)
age_box.pack(side="left", fill="x", expand=True)

tk.Label(
    age_box, text="Age", font=("Arial", 10)
).pack(anchor="w")

age_entry = tk.Entry(
    age_box, font=("Arial", 11), justify="center"
)
age_entry.pack(fill="x", ipady=4)
age_entry.insert(0, "19")

btn_row = tk.Frame(root)
btn_row.pack(fill="x", padx=15, pady=10)

buttons = [
    ("Add", add_data),
    ("Update", update_data),
    ("Delete", delete_data),
    ("Clear", clear_inputs),
    ("List", load_students)
]

for text, command in buttons:
    tk.Button(
        btn_row,
        text=text,
        command=command,
        font=("Arial", 10)
    ).pack(
        side="left",
        fill="x",
        expand=True,
        padx=3,
        ipady=3
    )

style = ttk.Style()
style.configure(
    "Treeview",
    font=("Arial", 11),
    rowheight=25
)

tree = ttk.Treeview(
    root,
    columns=("code", "name", "age"),
    show="headings",
    selectmode="browse"
)

tree.heading("code", text="Code", anchor="w")
tree.heading("name", text="Name", anchor="w")
tree.heading("age", text="Age", anchor="w")

tree.column("code", width=120, anchor="w")
tree.column("name", width=200, anchor="w")
tree.column("age", width=100, anchor="w")

tree.pack(fill="both", expand=True, padx=20)

tree.bind("<<TreeviewSelect>>", select_data)

status_label = tk.Label(
    root,
    text="0 rows | student.db",
    font=("Arial", 10),
    fg="gray"
)

status_label.pack(anchor="w", padx=15, pady=8)

init_db()
load_students()

root.protocol("WM_DELETE_WINDOW", close_app)
root.mainloop()
```

# 5. Code Explanation

## 5.1 Importing Libraries

```python
import tkinter as tk
from tkinter import ttk, messagebox
import re
import sqlite3
```

First, we import the required packages and submodules. Here, `tkinter` is the package that allows creating the GUI, `ttk` is a submodule for using modern-styled widgets, `messagebox` (submodule) displays small pop-up windows, `re` checks whether an input matches a defined standard pattern, and `sqlite3` (module) is a library that allows creating and connecting to a database in Python.

## 5.2 Declaring Constants and Creating Objects

```python
ID_PATTERN = r"K[0-9]{3}"

conn = sqlite3.connect("student.db")
cursor = conn.cursor()
```

Here, we create two objects (`conn` and `cursor`) that will be used continuously throughout the program, and we also define the validation pattern for the student ID.

## 5.3 Functions

| Function            | Role                                                            | Is Callback? |
| :------------------ | :-------------------------------------------------------------- | :----------- |
| `init_db()`         | Creates the database table.                                     | No           |
| `load_students()`   | Fetches data from the database and displays it in the Treeview. | Yes          |
| `validate_inputs()` | Validates whether the entered code, name, and age are correct.  | No           |
| `add_data()`        | Adds a new student's information.                               | Yes          |
| `update_data()`     | Updates the selected student's information.                     | Yes          |
| `delete_data()`     | Deletes the selected student's information after confirmation.  | Yes          |
| `clear_inputs()`    | Clears the Entry fields and deselects any active selection.     | Yes          |
| `select_data()`     | Populates the Entry fields with the selected row's data.        | Yes          |
| `close_app()`       | Closes the database connection and terminates the program.      | Yes          |

# Conclusion

When I first started working on this lab, there were several things I didn't know—especially how to store data in a database and how to connect the actions performed in the GUI to that database.

**Things I didn't know how to do at first:**

- Restricting the code input to follow a specific pattern (`import re`).
- Sorting records by ID in descending order (from largest to smallest).
- How to perform search and delete operations if the ID displayed on the screen differs from the ID stored in the database.
- How to neatly arrange UI elements without using `grid`.
- Why it is always necessary to call the `commit()` function.
