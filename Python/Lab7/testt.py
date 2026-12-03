import tkinter as tk
from tkinter.scrolledtext import ScrolledText

root = tk.Tk()
root.title("ScrolledText Жишээ")

# ScrolledText үүсгэх (өргөн=40, өндөр=10, үгээр таслах)
text_area = ScrolledText(root, width=40, height=10, wrap=tk.WORD, font=("Arial", 11))
text_area.pack(padx=10, pady=10)

# Анхны текст оруулах
text_area.insert(tk.END, "Энэ бол ScrolledText виджет юм.\n" * 15)

# Бүх текстийг уншиж хэвлэх функц
def show_text():
    content = text_area.get("1.0", tk.END)
    print(content)

btn = tk.Button(root, text="Текст унших", command=show_text)
btn.pack(pady=5)

root.mainloop()
