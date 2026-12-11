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
    image_status.set(f"Суурь preview: {zoom:.0%} / Өнцөг: {angle}°")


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
        messagebox.showerror("Aldaa", str(exc), parent=root)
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