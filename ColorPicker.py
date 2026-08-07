import tkinter as tk
from tkinter import filedialog as fd
from PIL import Image, ImageTk


def rgb_to_hex(r, g, b):
    return f"#{r:02x}{g:02x}{b:02x}"


def on_click(event):
    img = event.widget.pil_image
    couleur = img.getpixel((event.x, event.y))
    r, g, b = couleur
    hex_code = rgb_to_hex(r, g, b)
    color_box.config(bg=hex_code)
    color_text.config(text=f"HEX:\t{hex_code}\nRGB:\t({r}, {g}, {b})")

    canvas = event.widget
    if hasattr(canvas, "oval"):
        canvas.delete(canvas.oval)
    rayon = 5
    canvas.oval = canvas.create_oval(
        event.x - rayon, event.y - rayon,
        event.x + rayon, event.y + rayon,
        outline="red", width=2
    )


def select_image():
    filetypes = (("png", "*.png"), ("all files", "*.*"))
    filename = fd.askopenfilename(
        title="Open a file", initialdir="/", filetypes=filetypes
    )
    if not filename:
        return None
    return filename


def open_img():
    fn = select_image()
    if not fn:
        return
    img = Image.open(fn).convert("RGB")
    imgtk = ImageTk.PhotoImage(img)

    canvas = tk.Canvas(root, width=img.width, height=img.height)
    canvas.pack()
    canvas.create_image(0, 0, anchor="nw", image=imgtk)
    canvas.create_oval(0, 0, 0, 0, outline="red", width=2)

    canvas.image = imgtk
    canvas.pil_image = img
    canvas.bind("<Button-1>", on_click)


def on_enter(event):
    picker_button.config(bg="#3a8eef")


def on_leave(event):
    picker_button.config(bg="#4a9eff")


root = tk.Tk()
root.title("Color Picker")
root.configure(bg="#2b2b2b")
root.minsize(200, 200)
root.geometry("900x600")

title_label = tk.Label(
    root, text="🎨 Color Picker", font=("Arial", 18, "bold"),
    bg="#2b2b2b", fg="white"
)
title_label.pack(pady=10)

picker_button = tk.Button(
    root,
    text="select image",
    command=open_img,
    bg="#4a9eff",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=15, pady=8,
    relief="flat",
    cursor="hand2",
    activebackground="#3a8eef"
)
picker_button.pack(pady=10)
picker_button.bind("<Enter>", on_enter)
picker_button.bind("<Leave>", on_leave)

info_frame = tk.Frame(root, bg="#2b2b2b")
info_frame.pack(pady=10)

color_box = tk.Label(
    info_frame, width=10, height=3,
    borderwidth=1, relief="solid", bg="#cccccc"
)
color_box.pack(side="left", padx=10)

color_text = tk.Label(
    info_frame, text="Clique sur une image pour piquer une couleur"
)
color_text.pack(side="left", padx=10)


root.mainloop()