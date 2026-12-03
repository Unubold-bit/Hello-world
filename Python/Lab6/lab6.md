# 1. LAB6

**Оюутны нэр:** Б.Өнөболд
**Оюутны код:** V.IT23C100
**Огноо:** 12/03/2026

# 2. Ажлын зорилго

Оюутны мэдээллийг нэмэх, сонгох, засах, устгах, нэрээр хайх Treeview интерфэйс бүтээх. Бүх үйлдлийг SQLite өгөгдлийн санд хадгалж, программыг хаагаад дахин нээхэд өгөгдөл үлддэг болгох.

# 3. Боловсруулсан GUI-ийн screenshot

![Эхлэх төлөв](start.png)
![Оюутнууд нэмсэн төлөв](added.png)
![Хайлтын үр дүн](searching.png)

# 4. Программын эх код

```python
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import sqlite3

conn = sqlite3.connect("student.db")
cursor = conn.cursor()


def init_db():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            course INTEGER
        )""")
    conn.commit()


def set_status(message):
    status_label.config(text=message)


def load_students(keyword=""):
    tree.delete(*tree.get_children())

    if keyword == "":
        cursor.execute("SELECT id, name, course FROM students")
    else:
        cursor.execute(
            "SELECT id, name, course FROM students WHERE name LIKE ?",
            ("%" + keyword + "%",)
        )

    rows = cursor.fetchall()
    for row in rows:
        tree.insert("", "end", iid=row[0], values=(row[1], row[2]))


def clear_form():
    name_entry.delete(0, "end")
    course_combobox.set("")


def show_all():
    search_entry.delete(0, "end")
    load_students()


def add():
    name = name_entry.get().strip()
    course = course_combobox.get().strip()

    if name == "":
        messagebox.showwarning("Анхааруулга", "Нэрээ оруулна уу!")
        return

    if course == "":
        messagebox.showwarning("Анхааруулга", "Курсээ сонгоно уу!")
        return

    cursor.execute(
        "INSERT INTO students (name, course) VALUES (?, ?)",
        (name, course)
    )
    conn.commit()

    clear_form()
    show_all()
    set_status("Нэмэгдлээ. Өгөгдлийн санд хадгалагдсан")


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
        messagebox.showwarning("Анхааруулга", "Мөр сонгоно уу!")
        return

    name = name_entry.get().strip()
    course = course_combobox.get().strip()

    if name == "":
        messagebox.showwarning("Анхааруулга", "Нэрээ оруулна уу!")
        return

    if course == "":
        messagebox.showwarning("Анхааруулга", "Курсээ сонгоно уу!")
        return

    cursor.execute(
        "UPDATE students SET name = ?, course = ? WHERE id = ?",
        (name, course, selected[0])
    )
    conn.commit()

    clear_form()
    show_all()
    set_status("Засагдлаа. Өгөгдлийн санд хадгалагдсан")


def remove():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Анхааруулга", "Мөр сонгоно уу!")
        return

    answer = messagebox.askyesno("Баталгаажуулах", "Сонгосон оюутныг устгах уу? Буцаах боломжгүй.")
    if answer == False:
        return

    cursor.execute("DELETE FROM students WHERE id = ?", (selected[0],))
    conn.commit()

    clear_form()
    show_all()
    set_status("Устгагдлаа. Өгөгдлийн санд хадгалагдсан")


def search(event):
    load_students(search_entry.get().strip())


def on_close():
    conn.close()
    root.destroy()


def main():
    global root, tree, name_entry, course_combobox, search_entry, status_label

    init_db()

    root = tk.Tk()
    root.geometry("500x470")
    root.resizable(False, False)
    root.title("Student Management UI")

    name_label = tk.Label(root, text="Нэр")
    name_label.grid(row=0, column=0, padx=5, pady=5)

    name_entry = tk.Entry(root, width=30)
    name_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

    course_label = tk.Label(root, text="Курс")
    course_label.grid(row=1, column=0, padx=5, pady=5)

    course_combobox = ttk.Combobox(root, values=[1, 2, 3, 4, 5], state="readonly", width=27)
    course_combobox.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

    search_label = tk.Label(root, text="Хайх")
    search_label.grid(row=2, column=0, padx=5, pady=5)

    search_entry = tk.Entry(root, width=30)
    search_entry.grid(row=2, column=1, padx=5, pady=5, sticky="ew")

    tree = ttk.Treeview(root, show="headings", columns=("name", "course"), height=6)
    tree.heading("name", text="Нэр")
    tree.heading("course", text="Курс")
    tree.column("name", width=250, anchor="center")
    tree.column("course", width=100, anchor="center")
    tree.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

    button_frame = tk.Frame(root)
    button_frame.grid(row=4, column=0, columnspan=2, pady=5)

    add_button = tk.Button(button_frame, text="Нэмэх", width=12, bg="#2477b8", fg="white", command=add)
    add_button.grid(row=0, column=0, padx=5)

    update_button = tk.Button(button_frame, text="Засах", width=12, bg="#2477b8", fg="white", command=update_student)
    update_button.grid(row=0, column=1, padx=5)

    remove_button = tk.Button(button_frame, text="Устгах", width=12, bg="#2477b8", fg="white", command=remove)
    remove_button.grid(row=0, column=2, padx=5)

    status_label = tk.Label(root, text="Өгөгдлийн санд хадгалагдсан", anchor="w")
    status_label.grid(row=5, column=0, columnspan=2, padx=10, pady=5, sticky="w")

    tree.bind("<<TreeviewSelect>>", select_student)
    search_entry.bind("<KeyRelease>", search)
    root.protocol("WM_DELETE_WINDOW", on_close)

    load_students()
    root.mainloop()


if __name__ == "__main__":
    main()
```

# 5. Callback функцуудын тайлбар

**Callback** гэдэг нь өөр кодод дамжуулж өгөөд, тохирох үйл явдал болоход тэр код өөрөө дууддаг функц юм. Программ функцийг шууд дууддаггүй, "энэ явдал болоход үүнийг дуудаарай" гэж бүртгэнэ. Дуудах ажлыг `root.mainloop()` хийнэ.

## 5.1. Программд байгаа callback-ууд

| Callback | Бүртгэсэн газар | Хэзээ дуудагдах |
| --- | --- | --- |
| `add` | `tk.Button(..., text="Нэмэх", command=add)` | "Нэмэх" товч дарахад |
| `update_student` | `tk.Button(..., text="Засах", command=update_student)` | "Засах" товч дарахад |
| `remove` | `tk.Button(..., text="Устгах", command=remove)` | "Устгах" товч дарахад |
| `select_student` | `tree.bind("<<TreeviewSelect>>", select_student)` | Treeview-д мөр сонгогдох бүрт |
| `search` | `search_entry.bind("<KeyRelease>", search)` | Хайлтын талбарт товч нээгдэх бүрт |
| `on_close` | `root.protocol("WM_DELETE_WINDOW", on_close)` | Цонхны хаах (X) товч дарахад |

Бүгдийг функцийн нэрээр, **хаалтгүй** бүртгэсэн. `command=add()` гэж бичвэл функц программ эхлэх үед шууд ажиллаж, товч дарахад юу ч болохгүй.

`command=` callback аргумент авдаггүй, харин `bind()` callback `event` аргумент авдаг. Тиймээс `select_student(event)`, `search(event)` нь `event` параметртэй, хэдийгээр түүнийг ашигладаггүй.

## 5.2. Өгөгдлийн урсгал

Treeview нь зөвхөн дэлгэц дээр харуулдаг хэсэг, жинхэнэ эх өгөгдөл нь SQLite файл (`student.db`). Тиймээс үйлдэл бүр ижил дарааллаар явагдана:

```
Хэрэглэгчийн үйлдэл → SQLite-д өөрчлөлт → commit() → SQLite-аас дахин уншиж Treeview-г шинээр зурах
```

Treeview-д шууд `insert`/`delete` хийхгүй. Ингэснээр дэлгэц болон өгөгдлийн сан хэзээ ч зөрөхгүй. Мөр бүрийн `iid`-д өгөгдлийн сангийн `id`-г өгсөн тул сонгосон мөрийн `id` нь `tree.selection()`-оос шууд гарна.

## 5.3. `add`

1. Нэр, курсийг авч `strip()`-ээр хоосон зайг хасна.
2. Нэр эсвэл курс хоосон бол анхааруулга гаргаад `return`-оор зогсоно (T02).
3. `INSERT INTO students (name, course) VALUES (?, ?)` ажиллуулна. `id`-г SQLite өөрөө өгнө.
4. `commit()`-оор файлд хадгална.
5. Форм цэвэрлэж, `show_all()`-оор жагсаалтыг дахин зурна.

Утгыг `?` placeholder-оор өгсөн нь SQL injection-ээс хамгаална.

## 5.4. `select_student` ба `update_student`

- `select_student`: мөр сонгогдоход `tree.item(iid, "values")`-аас нэр, курсийг аваад формд хуулна. `load_students()` мөрүүдийг устгахад мөн энэ callback дуудагддаг тул `selection()` хоосон үед `return` хийдэг. Үгүй бол `selected[0]` дээр `IndexError` гарна.
- `update_student`: сонгосон мөр байгаа эсэх, нэр курс хоосон эсэхийг шалгана. `UPDATE students SET name = ?, course = ? WHERE id = ?` ажиллуулна. `?`-ийн дараалал tuple-ийн дараалалтай (`name`, `course`, `id`) таарах ёстой. `WHERE id = ?` байхгүй бол бүх оюутан өөрчлөгдөнө.

"Нэмэх" ба "Засах" нь тусдаа функц: нэмэх нь шинэ мөр үүсгэж, засах нь сонгосон мөрийг өөрчилнө.

## 5.5. `remove`

Сонгосон мөр байхгүй бол "Мөр сонгоно уу!" гэж анхааруулна (T03). Байвал `askyesno`-оор баталгаажуулалт асууна, учир нь устгал буцаагдахгүй. Хэрэглэгч Yes гэвэл `DELETE FROM students WHERE id = ?` ажиллуулж `commit()` хийнэ.

## 5.6. `search` ба `load_students`

`search_entry`-д товч нээгдэх бүрт `search(event)` дуудагдаж, `load_students(keyword)`-ийг ажиллуулна. `load_students` нь keyword хоосон бол бүх оюутныг, хоосон биш бол `WHERE name LIKE ?`-ээр шүүж авна. Параметр нь `"%" + keyword + "%"` хэлбэртэй тул нэрийн дундаас ч олно. Мөр `iid`-тэй хэвээр байгаа тул шүүсэн жагсаалтаас устгахад ч зөв мөр устна.

Нэмэх, засах, устгах үйлдлийн дараа `show_all()` нь хайлтын талбарыг цэвэрлээд бүх жагсаалтыг харуулна.

## 5.7. `global` яагаад хэрэгтэй болсон бэ

`tree`, `name_entry`, `course_combobox`, `search_entry`, `status_label`, `root` нь `main()` дотор **шинээр үүсгэгдэж**, хувьсагчид утга оноогдож байна. Бусад функц эдгээрийг харахын тулд `main()` дотор `global` зарласан.

## 5.8. Callback биш функцууд

| Функц | Яагаад callback биш вэ |
| --- | --- |
| `init_db()` | `main()` эхлэхэд нэг удаа шууд дуудагддаг |
| `load_students()` | `add`, `remove`, `search` зэрэг функцээс шууд дуудагддаг |
| `show_all()` | `add`, `update_student`, `remove`-оос шууд дуудагддаг |
| `clear_form()`, `set_status()` | Бусад функцээс шууд дуудагддаг туслах функц |
| `root.mainloop()` | Callback-уудыг дууддаг гогцоо өөрөө |

# 6. Туршилтын үр дүн

Доорх хүснэгтийн "Бодит үр дүн", "PASS/FAIL", "Screenshot" баганыг программыг өөрөө ажиллуулж шалгасны дараа бөглөнө.

| ID | Оролт эсвэл үйлдэл | Хүлээгдэх үр дүн | Бодит үр дүн | PASS/FAIL ||
| --- | --- | --- | --- | --- | --- |
| T01 | Бат, курс 4 нэмэх | Нэг мөр нэмэгдэнэ |нэмэгдсэн |Y | |
| T02 | Хоосон нэр, "Нэмэх" | Нэмэгдэхгүй, анхааруулга гарна |Анхааруулга гарсан | Y| 
| T03 | Сонголтгүй "Устгах" | "Мөр сонгоно уу!" анхааруулга | Тийм|Y | |
| T04 | Программыг хаагаад дахин нээх | Өмнө нэмсэн жагсаалт **үлдэнэ** (SQLite-д хадгалагдсан) | Үлдсэн|Y | |
| T05 | Мөр сонгоод нэрийг өөрчилж "Засах" | Мөр өөрчлөгдөнө, дахин нээхэд ч хэвээр |Тийм |Y | |
| T06 | Мөр сонгоод "Устгах" → Yes | Мөр устна, дахин нээхэд ч устсан хэвээр | Тийм|Y | |
| T07 | "Устгах" → No | Мөр устахгүй |Тийм |Y | |
| T08 | Хайлтад нэрийн хэсэг бичих | Зөвхөн таарсан мөр үлдэнэ |Тийм |Y | |
| T09 | Хайлтыг цэвэрлэх | Бүх жагсаалт буцаж гарна |Тийм | Y| |

**T04-ийн тайлбар:** Лабораторийн PDF-ийн анхны T04 нь "Цонх дахин нээх → Жагсаалт хоосон" гэж байсан. Энэ нь Treeview-д түр өгөгдөл хадгалдаг хувилбарын хүлээлт. Багшийн шаардлагаар SQLite холбосон тул өгөгдөл үлдэх ёстой, иймд хүлээгдэх үр дүнг өөрчилсөн.

# 7. Өөрийн нэмэлтээр сурсан зүйл
Нэмэлтээр өөрийн объект хандалтад программын мэдэлгээ дахин санан сэргээсэн. Яагаад Object-oriented-programming language гэдгийг ойлгосон. Python-д зүгээр үүсгэж байгаа x = "hi" хүртэл объект гэдгийг ойлгосон.


# 8. Эх сурвалж

- Лабораторийн гарын авлага: Лаб 06 "Оюутны мэдээллийн интерфэйс"
- Python баримт бичиг: `sqlite3`, `tkinter.ttk` (Treeview, Combobox), `tkinter.messagebox`

# 9. Дүгнэлт

Энэ лабораторийн ажлаар оюутны мэдээллийг нэмэх, засах, устгах, нэрээр хайх Treeview интерфэйс бүтээж, бүх үйлдлийг SQLite өгөгдлийн санд хадгалдаг болголоо.

Гол санаа нь Treeview-г эх өгөгдөл биш, зөвхөн харагдах хэсэг болгосон явдал. Үйлдэл бүр өгөгдлийн санг өөрчилж, `commit()` хийж, дараа нь `load_students()`-ээр Treeview-г дахин бүтээдэг тул дэлгэц болон файл зөрөхгүй. `commit()` хийхгүй бол өөрчлөлт файлд бичигдэхгүй гэдгийг ойлгосон. Мөн `iid`-д өгөгдлийн сангийн `id`-г өгсөнөөр мөр сонгох, засах, устгахад нэрийн оронд `id`-аар мөрийг таньдаг болохыг харсан. `command=` callback аргументгүй, `bind()` callback `event` авдаг гэдгийг ялгаж ойлгосон.

Программд дараах дутагдал бий:

1. `conn`, `cursor`-г модулийн түвшинд нэг удаа үүсгэсэн, мөн widget-үүдийг `global`-оор дамжуулсан. Параметр эсвэл dictionary-оор дамжуулах нь илүү цэвэр.
2. Нэрийн давхцлыг шалгадаггүй тул ижил нэртэй хоёр оюутан нэмэгдэж болно.
3. SQLite-ийн `LIKE` нь зөвхөн латин үсгийн том жижгийг ялгадаггүй. Кирилл үсгээр хайхад "са" гэж бичвэл "Саруул"-ыг олохгүй, "Са" гэж яг том жижгээр нь бичих хэрэгтэй.
4. Үйлдэл бүрийн дараа хайлтыг цэвэрлэдэг, шүүлтүүр хадгалагддаггүй.

Цаашид `LIKE` хайлтыг том жижиг үсэг үл ялгадаг болгох, давхцал шалгах, холболтыг параметрээр дамжуулах замаар программыг сайжруулж болно.
