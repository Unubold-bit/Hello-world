from tkinter import *

window = Tk()
window.title("Learning labels")

photo = PhotoImage(file=r"C:\Users\Dell\OneDrive\Desktop\4-4 Unubold\Hello-world\Python\Lab1\images\instagram.png")

window.iconphoto(True, photo)


label = Label(window,
               text="Hello",
                 font=('Arial', 40, 'bold'), 
                 fg='#00ff00',
                   bg='black', relief=RAISED,
                     bd=10, 
                     padx=20, 
                     pady=20, 
                     image=photo,
                     compound='bottom')
#label.place(x=100, y=100)
label.pack()

ll = Label(window, text="IHI", anchor="e", bg="#65c1bc", font=('Arial', 40, 'bold'), width=30)
ll.pack()
window.mainloop()