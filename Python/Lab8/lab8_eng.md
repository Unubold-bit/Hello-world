# 1. LAB6

**Student Name:** B. Unubold
**Student ID:** V.IT23C100
**Date:** 12/11/2026

# 2. Objective

In this laboratory work, I created an image viewer application using Python's `tkinter` library, `Pillow`, and `tkinter`'s `filedialog`. It is somewhat similar to the Windows Snipping Tool, though its functionality and features are naturally at a beginner level.

# 3. Screenshots of the Developed GUI

![Open image](open.png)
![Rotate image](rotate.png)
![Zoom in](zoomin.png)
![Zoom out](zoomout.png)
![Reset to original state](reset.png)

# 4. Program Source Code

```python
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

root = None
image_label = None
image_status = None

original_image = None
zoom = 1.0
angle = 0


def render_image():
    if original_image is None or image_label is None or image_status is None:
        return

    preview = original_image.copy()
    preview.thumbnail((600, 400), Image.Resampling.LANCZOS)

    size = (
        max(1, round(preview.width * zoom)),
        max(1, round(preview.height * zoom)),
    )
    preview = preview.resize(size, Image.Resampling.LANCZOS)
    preview = preview.rotate(angle, expand=True)

    photo = ImageTk.PhotoImage(preview, master=root)
    image_label.config(image=photo)
    image_label.image = photo
    image_status.set(f"Base preview: {zoom:.0%} / Angle: {angle}°")


def open_file():
    global original_image, zoom, angle
    file = filedialog.askopenfilename(
        title="Open Image",
        filetypes=(("Image files", "*.png *.jpg *.jpeg *.gif"), ("All files", "*.*")),
        parent=root,
    )
    if not file:
        return

    try:
        with Image.open(file) as source:
            new_image = source.copy()
    except (OSError, ValueError) as exc:
        messagebox.showerror("Error", str(exc), parent=root)
        return

    original_image = new_image
    zoom, angle = 1.0, 0
    render_image()


def rotate_img():
    global angle
    angle = (angle + 90) % 360
    render_image()


def reset_image():
    global zoom, angle
    zoom, angle = 1.0, 0
    render_image()


def change_zoom(factor):
    global zoom
    zoom = max(0.25, min(2.0, zoom * factor))
    render_image()


def main():
    global root, image_status, image_label
    root = tk.Tk()
    root.title("Image Viewer")
    root.geometry("900x480")

    img_frame = tk.Frame(root)
    img_frame.pack(pady=15, fill="both", expand=True)

    btn_bar = tk.Frame(img_frame)
    btn_bar.pack()

    tk.Button(
        btn_bar, text="Open", width=15, height=2,
        bg="#0C2B56", fg="#ffffff", command=open_file
    ).pack(side="left", padx=10)

    tk.Button(
        btn_bar, text="Rotate 90", width=15, height=2,
        bg="#0C2B56", fg="#ffffff", command=rotate_img
    ).pack(side="left", padx=10)

    tk.Button(
        btn_bar, text="Zoom +", width=15, height=2,
        bg="#0C2B56", fg="#ffffff", command=lambda: change_zoom(1.25)
    ).pack(side="left", padx=5)

    tk.Button(
        btn_bar, text="Zoom -", width=15, height=2,
        bg="#0C2B56", fg="#ffffff", command=lambda: change_zoom(0.8)
    ).pack(side="left", padx=5)

    tk.Button(
        btn_bar, text="Reset", width=15, height=2,
        bg="#0C2B56", fg="#ffffff", command=reset_image
    ).pack(side="left", padx=5)

    image_label = tk.Label(img_frame)
    image_label.pack(pady=10)

    image_status = tk.StringVar(value="No image now")
    status_label = tk.Label(img_frame, textvariable=image_status, anchor="w")
    status_label.pack(side="bottom", fill="x", padx=4, pady=2)

    root.mainloop()


if __name__ == "__main__":
    main()
```

# 5. Code Explanation

## 5.1 Importing Libraries
```python
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
```
First, we import the required packages and submodules. Here, `tkinter` creates the GUI, `filedialog` allows Python to interact with files, `messagebox` displays small warning or informational pop-up windows, and `Image` and `ImageTk` provide image editing and display capabilities in `tkinter`.

## 5.2 Declaring Global Variables
These global variables are declared to create the `tkinter` window and manage the most important widgets used for displaying the image and its status.

## 5.3 Functions

### `render_image()` Function
This is the core function where all image processing actions take place. The other action functions simply modify the state values (like zoom or angle) and then call `render_image()` to update the display.

### `open_file()` Function
This function lets the user select an image file, makes a **copy** of it, and assigns it to the `original_image` variable. In reality, we never directly alter the original source image file.

### `change_zoom()` Function
```python
    zoom = max(0.25, min(2.0, zoom * factor))
```
Here, we set the zoom boundaries so the image can be scaled down to at least 4 times smaller ($0.25\times$) and enlarged up to 2 times bigger ($2.0\times$). Essentially, we are simply resizing the preview image.

### `rotate_img()` and `reset_image()` Functions
In the rotation function, we use the modulo operator with 360 degrees so that after 4 rotations, rotating again resets the angle to 90 degrees instead of 450 degrees.

When resetting, the `zoom` and `angle` variables are returned to their initial default values (`1.0` and `0`).

### `main()` Function
Inside this function, we initialize the main application window, place all the UI widgets, and bind the action functions to the buttons.

### The `if` Condition
When Python executes a `.py` file, it automatically creates a special `__name__` variable. When the file is run directly (e.g., pressing the Run button), Python assigns `"__main__"` to this variable. As a result, the condition evaluates to true and the `main()` function runs.

# Conclusion

When starting this lab, there were several concepts I didn't know or had forgotten, which I learned by reviewing Lecture 4 and doing my own research.

**Concepts I didn't know or had forgotten:**
- `ImageTk`
- `filedialog` functions
- `anchor`
- `Image.Resampling.LANCZOS`
- `with open(...)`

Through this lab work, I gained a much better understanding of how to work with images and files in Python.