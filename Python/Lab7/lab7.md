# 1. LAB7

**Оюутны нэр:** Б.Өнөболд
**Оюутны код:** V.IT23C100
**Огноо:** 12/03/2026

# 2. Ажлын зорилго

Монгол текстийг UTF-8 кодчилолтойгоор бичих, файл нээх, хадгалах жижиг текст засварлагч бүтээх. Хэрэглэгч New, Open эсвэл Exit сонгоход хадгалаагүй өөрчлөлтийг санамсаргүй алдахгүй байхаар хамгаалах.

# 3. Боловсруулсан GUI-ийн screenshot

![Эхлэх төлөв](editor_start.png)
![Хадгалаагүй өөрчлөлттэй төлөв (гарчиг дээр *)](not_saved.png)
![Хадгалаагүй өөрчлөлтийн анхааруулга](asking.png)

# 4. Программын эх код

```python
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
```

# 5. Callback функцуудын тайлбар

**Callback** гэдэг нь өөр кодод дамжуулж өгөөд, тохирох үйл явдал болоход тэр код өөрөө дууддаг функц юм. Программ функцийг шууд дууддаггүй, зөвхөн "энэ явдал болоход үүнийг дуудаарай" гэж бүртгэнэ. Дуудах ажлыг `root.mainloop()` хийнэ.

## 5.1. Программд байгаа callback-ууд

| Callback | Бүртгэсэн газар | Хэзээ дуудагдах |
| --- | --- | --- |
| `new_file` | цэс `New`, `command=new_file` | New сонгоход |
| `open_file` | цэс `Open`, `command=open_file` | Open сонгоход |
| `save` | цэс `Save`, `command=save` | Save сонгоход |
| `save_as` | цэс `Save As`, `command=save_as` | Save As сонгоход |
| `exit_app` | цэс `Exit`, `command=exit_app` | Exit сонгоход |
| `exit_app` | `root.protocol("WM_DELETE_WINDOW", exit_app)` | Цонхны хаах (X) товч дарахад |
| `on_modified` | `text.bind("<<Modified>>", on_modified)` | Текст өөрчлөгдөх бүрт |
| `key_new` | `text.bind("<Control-n>", key_new)` | Ctrl+N дарахад |
| `key_open` | `text.bind("<Control-o>", key_open)` | Ctrl+O дарахад |
| `key_save` | `text.bind("<Control-s>", key_save)` | Ctrl+S дарахад |

Бүгдийг функцийн нэрээр, **хаалтгүй** бүртгэсэн. `command=save()` гэж бичвэл функц программ эхлэх үед шууд ажиллаж, цэс сонгоход юу ч болохгүй.

`command=` callback нь аргумент авдаггүй. Харин `bind()` callback нь `event` аргумент авдаг. Тиймээс `key_new(event)`, `key_open(event)`, `key_save(event)`, `on_modified(event)` нь `event` параметртэй, хэдийгээр бид түүнийг ашигладаггүй.

## 5.2. `on_modified`

Текстэд үсэг нэмэх, устгах, буцаах (Undo) бүрт Tk `<<Modified>>` үйл явдал үүсгэнэ.

1. `text.edit_modified()` нь "өөрчлөгдсөн" тугийг шалгана.
2. Туг байвал `refresh()`-ийг дуудаж гарчиг дээрх `*` болон статусыг шинэчилнэ.
3. `text.edit_modified(False)` нь тугийг буцааж унтраана. Үүнгүй бол Tk дараагийн өөрчлөлтөд `<<Modified>>`-ийг дахин дуудахгүй.

## 5.3. `can_discard`

`New`, `Open`, `Exit` гурвуулаа өөрчлөлтийг алдаж магадгүй тул эхлээд энэ функцийг дууддаг. `True` бол үргэлжлүүлж болно, `False` бол зогсоно.

- Текст `state["saved"]`-тэй адил бол асуулгүй `True` буцаана.
- Өөр бол `askyesnocancel` асуулт гарна. Yes нь `True`, No нь `False`, Cancel нь `None` буцаадаг.
- `None` (Cancel) бол `False` буцааж үйлдлийг зогсооно.
- `True` (Yes) бол `save()`-ийн үр дүнг буцаана. Save As дээр Cancel дарсан бол `save()` нь `False` буцаах тул цонх хаагдахгүй.
- Үлдсэн тохиолдол (No) бол хадгалахгүйгээр `True` буцаана.

`None` ба `False`-ийг ялгаж шалгах нь чухал. `if not answer` гэж бичвэл Cancel ба No андуурагдаж, Cancel дарахад ч өөрчлөлт алдагдана.

## 5.4. `save`, `save_as`, `save_to_file`

- `save`: файлын зам байхгүй бол `save_as()`-ийг, байвал `save_to_file()`-ийг дуудна.
- `save_as`: үргэлж зам асууна. Cancel дарвал `False` буцаана.
- `save_to_file`: UTF-8-аар бичнэ. `state["path"]` болон `state["saved"]`-ийг бичилт **амжилттай болсны дараа** л шинэчилнэ. Алдаа гарвал `False` буцааж, төлөв хуучнаараа үлдэнэ.

## 5.5. `open_file`

Эхлээд `can_discard()`-ийг дуудна. Дараа нь файлыг UTF-8-аар бүрэн уншина. Уншилт амжилттай болсон тохиолдолд л `set_document()`-аар текстийг солино. Иймд UTF-8 биш файл нээхэд алдааны цонх гарч, одоогийн текст хэвээр үлдэнэ.

## 5.6. `global` яагаад хэрэггүй байсан бэ

Callback-ууд `text`, `root`, `status` widget-үүдийг зөвхөн **уншиж**, метод нь дууддаг. `state` нь dictionary бөгөөд `state["path"] = ...` нь шинэ хувьсагч оноож байгаа биш, dictionary-ийн доторх утгыг өөрчилж байна. Тиймээс `global` зарлах шаардлагагүй.

## 5.7. Callback биш функцууд

| Функц | Яагаад callback биш вэ |
| --- | --- |
| `get_text()` | Бусад функцээс шууд, хаалттай дуудагддаг туслах функц |
| `refresh()` | `on_modified`, `save_to_file` зэрэг функцээс шууд дуудагддаг |
| `save_to_file()` | `save`, `save_as`-аас шууд дуудагддаг |
| `can_discard()` | `new_file`, `open_file`, `exit_app`-аас шууд дуудагддаг |
| `set_document()` | `new_file`, `open_file`-аас шууд дуудагддаг |
| `root.mainloop()` | Callback-уудыг дууддаг гогцоо өөрөө |

# 6. Туршилтын үр дүн

Доорх хүснэгтийн "Бодит үр дүн", "PASS/FAIL", "Screenshot" баганыг программыг өөрөө ажиллуулж шалгасны дараа бөглөнө.

| ID | Үйлдэл буюу оролт | Хүлээгдэх үр дүн | Бодит үр дүн | PASS/FAIL | |
| --- | --- | --- | --- | --- | --- |
| T01 | "Өө Үү Монгол 123" бичиж Save, дахин Open | Текст яг адил, `*` арилсан | Арилсан | Y |  |
| T02 | `a.txt` нээгээд Save As-аар `b.txt` болгох | `b.txt` идэвхтэй, `a.txt` өөрчлөгдөхгүй | a.txt устаагүй |Y | 
| T03 | Текст өөрчилж Exit → Cancel | Цонх нээлттэй, текст хэвээр | Тийм |Y | 
| T04 | Exit → Yes → хадгалах цонхонд Cancel | Цонх хаагдахгүй | Хаагдаагүй |Y | 
| T05 | Өөрчилж New → No | Хоосон шинэ баримт |  Хоосон | Y| 
| T06 | UTF-8 биш файл Open | Алдааны цонх, одоогийн текст үлдэнэ | Үүссэн |Y | 
| T07 | Бичих эрхгүй хавтсанд Save As | Алдаа гарна, `*` хэвээр | | | 
| T08 | Бичээд Undo, Ctrl+S | Undo зөв ажиллана, Save нэг удаа хийгдэнэ | | | 

# 7. Эх сурвалж

- Лабораторийн гарын авлага: Лаб 07 "Текст засварлагч бүтээх"
- Python баримт бичиг: `tkinter`, `tkinter.filedialog`, `tkinter.messagebox`, `tkinter.scrolledtext`
- TkDocs: Text widget, Menu

# 8. Дүгнэлт

Энэ лабораторийн ажлаар UTF-8 кодчилолтой текст файл нээх, хадгалах, хадгалаагүй өөрчлөлтийг хамгаалдаг текст засварлагч Tkinter дээр бүтээлээ.

Программ нь `state` dictionary дээр суурилсан. `state["saved"]` нь файлд хадгалагдсан текст, `get_text()` нь дэлгэц дээрх текст бөгөөд хоёр нь зөрвөл гарчиг дээр `*` гарна. `can_discard()` функц нь Yes, No, Cancel гурван сонголтыг ялгаж, New, Open, Exit гурвыг хадгалаагүй өөрчлөлтөөс хамгаална. Cancel ба No-г `None`, `False` гэсэн утгаар ялгадаг гэдгийг ойлгосон. Мөн `command=` callback аргументгүй, `bind()` callback `event` авдаг гэдгийг ялган мэдсэн.

Программд дараах дутагдал бий:

1. Файлыг шууд `open(path, "w")`-аар бичдэг тул бичих үед алдаа гарвал файл дутуу бичигдэх эрсдэлтэй. Түр файлд бичээд `os.replace`-ээр солих нь илүү найдвартай.
2. Save As болон Exit-д гарын товчлол байхгүй. Зөвхөн Ctrl+N, Ctrl+O, Ctrl+S ажиллана.
3. Зөвхөн UTF-8 кодчилолыг дэмждэг. Өөр кодчилолтой файл нээхэд алдаа гаргана.

Цаашид `write_utf8` функцийг түр файл ба `os.replace`-тэй болгох, Save As болон Exit-д товчлол нэмэх замаар программыг сайжруулж болно.
