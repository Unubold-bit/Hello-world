# 1. LAB10

**Оюутны нэр:** Б.Өнөболд
**Оюутны код:** V.IT23C100
**Огноо:** 12/15/2026

# 2. Ажлын зорилго

Энэ лабораторын ажлаар би лабораторын ажил 9-ыг өргөжүүлж Search bar нэмж өгсөн

# 3. Боловсруулсан GUI-ийн screenshot

![Engiin tolov](images\main.png)
![Nernii asulga](images\name_e.png)
![nasnii asulga](images\age_m.png)
![id-ni asulga](images\id_m.png)
![zasahin asulga](images\fix_m.png)
![ustgahaa songoh](images\delete_m.png)
![ustgahdaa itgelte bnu](images\delete_c.png)
![search_bar](images\search_bar.png)

# 4. Программын эх код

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

def load_students(keyword=""):
    tree.delete(*tree.get_children())

    if keyword == "":
        cursor.execute("""
        SELECT id, name, age FROM students
        """)
    elif keyword != "":
        cursor.execute("""
        SELECT id, name, age FROM students WHERE name LIKE ?
        """, ("%" + keyword + "%",))

    rows = cursor.fetchall()
    for row in rows:
        tree.insert("", "end", iid=row[0], values=row)

    conn.commit()

    status_label.config(
        text=f"{len(rows)} мөр | student.db"
    )

def validate_inputs():
    code = code_entry.get().strip().upper()
    name = name_entry.get().strip()
    age = age_entry.get().strip()

    if not re.fullmatch(ID_PATTERN, code):
        messagebox.showwarning(
            "Алдаа",
            "Код K001 хэлбэртэй байх ёстой."
        )
        return None

    if not name:
        messagebox.showwarning(
            "Алдаа",
            "Нэр оруулна уу."
        )
        return None

    try:
        age = int(age)

        if age <= 0:
            raise ValueError

    except ValueError:
        messagebox.showwarning(
            "Алдаа",
            "Нас эерэг бүхэл тоо байх ёстой."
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
            "Алдаа",
            "Код давхардсан эсвэл өгөгдөл буруу байна."
        )
        return

    load_students()
    clear_inputs()

def update_data():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Анхааруулга",
            "Засах сурагчаа сонгоно уу."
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
            "Алдаа",
            "Код давхардсан эсвэл өгөгдөл буруу байна."
        )
        return

    load_students()
    clear_inputs()

def delete_data():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Анхааруулга",
            "Устгах сурагчаа сонгоно уу."
        )
        return

    db_id = selected[0]

    confirmed = messagebox.askyesno(
        "Баталгаажуулах",
        f"{db_id} кодтой сурагчийг устгах уу?"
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
    code_box, text="Код", font=("Arial", 10)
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
    name_box, text="Нэр", font=("Arial", 10)
).pack(anchor="w")

name_entry = tk.Entry(
    name_box, font=("Arial", 11), justify="center"
)
name_entry.pack(fill="x", ipady=4)
name_entry.insert(0, "Болд")

age_box = tk.Frame(inputs_row)
age_box.pack(side="left", fill="x", expand=True)

tk.Label(
    age_box, text="Нас", font=("Arial", 10)
).pack(anchor="w")

age_entry = tk.Entry(
    age_box, font=("Arial", 11), justify="center"
)
age_entry.pack(fill="x", ipady=4)
age_entry.insert(0, "19")

btn_row = tk.Frame(root)
btn_row.pack(fill="x", padx=15, pady=10)

buttons = [
    ("Нэмэх", add_data),
    ("Засах", update_data),
    ("Устгах", delete_data),
    ("Цэвэрлэх", clear_inputs),
    ("Жагсаах", load_students)
]

search_label = tk.Label(root, text="Search bar", font=("Arial", 10))
search_label.pack()
search_entry = tk.Entry(root, width=30)
search_entry.pack(pady=(0, 5))
search_entry.bind("<KeyRelease>", lambda event: load_students(search_entry.get()))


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

tree.heading("code", text="Код", anchor="w")
tree.heading("name", text="Нэр", anchor="w")
tree.heading("age", text="Нас", anchor="w")

tree.column("code", width=120, anchor="w")
tree.column("name", width=200, anchor="w")
tree.column("age", width=100, anchor="w")

tree.pack(fill="both", expand=True, padx=20)

tree.bind("<<TreeviewSelect>>", select_data)

status_label = tk.Label(
    root,
    text="0 мөр | student.db",
    font=("Arial", 10),
    fg="gray"
)

status_label.pack(anchor="w", padx=15, pady=8)

init_db()
load_students()

root.protocol("WM_DELETE_WINDOW", close_app)
root.mainloop()

```

# 5. Кодын тайлбар

## 5.1 Сангуудаа дуудах

```python
import tkinter as tk
from tkinter import ttk, messagebox
import re
import sqlite3
```

Эхлээд ашиглах өөрт хэрэгтэй package болон submodule-уудаа дуудаж байна. Энд tkinter нь GUI үүсгэх боломжийг олгож байгаа package, ttk нь submodule бөгөөд орчин үеийн widget-үүдйиг ашиглах, messagebox(submodule) нь pop-up жижиг цонхнуудыг, re нь утгыг бичсэн стандартай таарч байна уу гэдгийг, sqlite3(module) нь python дээр database үүсгэж, холбох боломжийг үүсгэдэг сан.

## 5.2 Тогтмолуудаа зарлах болон объект үүсгэх

```py
ID_PATTERN = r"K[0-9]{3}"

conn = sqlite3.connect("student.db")
cursor = conn.cursor()
```

Үүнд цаашид байнга ашиглах 2 объект үүсгэж байна. Мөн сурагчийн id-г шалгах стандартыг зааж өгч байна.

## 5.3 Функцууд

| Функц               | Үүрэг                                                        | Callback эсэх |
| ------------------- | ------------------------------------------------------------ | ------------- |
| `init_db()`         | Өгөгдлийн сангийн хүснэгт үүсгэнэ.                           | Үгүй          |
| `load_students()`   | Өгөгдлийн сангаас мэдээлэл авч, Treeview-д харуулна.         | Тийм          |
| `validate_inputs()` | Оруулсан код, нэр, нас зөв эсэхийг шалгана.                  | Үгүй          |
| `add_data()`        | Шинэ сурагчийн мэдээлэл нэмнэ.                               | Тийм          |
| `update_data()`     | Сонгосон сурагчийн мэдээллийг засна.                         | Тийм          |
| `delete_data()`     | Сонгосон сурагчийн мэдээллийг баталгаажуулсны дараа устгана. | Тийм          |
| `clear_inputs()`    | Entry талбарууд болон сонголтыг цэвэрлэнэ.                   | Тийм          |
| `select_data()`     | Сонгосон мөрийн мэдээллийг Entry талбаруудад оруулна.        | Тийм          |
| `close_app()`       | Өгөгдлийн сангийн холболтыг хааж, программыг дуусгана.       | Тийм          |

## Search bar

Хайлт хийхдээ өгөгдлийн сангаас шууд хайлт хийгээд дэлгэцэн дээр гаргаж өгч байгаа.

```python
def load_students(keyword=""):
    tree.delete(*tree.get_children())

    if keyword == "":
        cursor.execute("""
        SELECT id, name, age FROM students
        """)
    elif keyword != "":
        cursor.execute("""
        SELECT id, name, age FROM students WHERE name LIKE ?
        """, ("%" + keyword + "%",))
```

LIKE ? нь SQL injection- ээс сэргийлж байгаа. keyword-д search_entry гээс хэрэглэгчийн оруулсан утгыг оруулж байгаа. ("%" + keyword + "%",) хайж байгаа үгний ард, урд ард нь хэдэн ч текст, үсэг байж болно.

Үүнд лаб 9 ялгаатай нь keyword

# 7. Дүгнэлт

Анх энэ лабыг хийхэд мэдэхгүй байсан зүйлс байсан. Ялангуяа яаж өгөдлийн сан дээр хадгалах, GUI дээр хийх байгаа үйлдлээ яаж өгөдлийн сантай холбох гэх мэт.

**Юу хийхээ мэдэхгүй байсан бэ??**

- Code-iig zovhon todorhoi patterntei oruuldag bh (import re)
- id gaar ihees n bagaruu jagsaah.
- Hervee delgetsen deerh haragdah id-g database deerh id-aas ooroor ogvl yaj hailt hiij, ustgah uildluud hiih ve?

- Yaj elementuudee grid ashiglahguigeer tsegtstei bairluulah ve?

- Ygad zaaval commit() function bichdeg ve?
