import tkinter as tk
from tkinter import filedialog as fd
from PIL import Image, ImageTk


class ColorPickerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Color Picker")
        self.root.configure(bg="#2b2b2b")
        self.root.minsize(200, 200)
        self.root.geometry("900x600")
        self.title_label = tk.Label(
            self.root, text="🎨 Color Picker", font=("Arial", 18, "bold"),
            bg="#2b2b2b", fg="white"
        )
        self.title_label.pack(pady=10)
        self.picker_button = tk.Button(
            self.root,
            text="select image",
            command=self.open_img,
            bg="#4a9eff",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=15, pady=8,
            relief="flat",
            cursor="hand2",
            activebackground="#3a8eef"
        )
        self.picker_button.pack(pady=10)
        self.picker_button.bind("<Enter>", self.on_enter)
        self.picker_button.bind("<Leave>", self.on_leave)
        self.info_frame = tk.Frame(self.root, bg="#2b2b2b")
        self.info_frame.pack(pady=10)
        self.color_box = tk.Label(
            self.info_frame, width=10, height=3,
            borderwidth=1, relief="solid", bg="#cccccc"
        )
        self.color_box.pack(side="left", padx=10)
        self.color_text = tk.Label(
            self.info_frame, text="Clique sur une image pour piquer une couleur"
        )
        self.color_text.pack(side="left", padx=10)
        self.current_hex = None
        self.copy_button = tk.Button(
            self.info_frame,
            text="📋",
            command=self.copy_hex,
            font=("Arial", 12),
            relief="flat",
            cursor="hand2",
            bg="#2b2b2b",
            activebackground="#3a3a3a",
            fg="white"
        )
        self.copy_button.pack(side="left", padx=5)

    def open_img(self):
        fn = self.select_image()
        if not fn:
            return
        if hasattr(self, "canvas"):
            self.canvas.destroy()
        img = Image.open(fn).convert("RGB")
        imgtk = ImageTk.PhotoImage(img)
        self.canvas = tk.Canvas(self.root, width=img.width, height=img.height, cursor="@pipette.cur")
        self.canvas.pack()
        self.canvas.create_image(0, 0, anchor="nw", image=imgtk)
        self.canvas.create_oval(0, 0, 0, 0, outline="red", width=2)
        self.canvas.image = imgtk
        self.canvas.pil_image = img
        self.canvas.bind("<Button-1>", self.on_click)

    def select_image(self):
        filetypes = (("png", "*.png"), ("all files", "*.*"))
        filename = fd.askopenfilename(
            title="Open a file", initialdir="/", filetypes=filetypes
        )
        if not filename:
            return None
        return filename

    def on_click(self, event):
        img = event.widget.pil_image
        couleur = img.getpixel((event.x, event.y))
        r, g, b = couleur
        hex_code = rgb_to_hex(r, g, b)
        self.current_hex = hex_code
        self.color_box.config(bg=hex_code)
        self.color_text.config(text=f"HEX:\t{hex_code}\nRGB:\t({r}, {g}, {b})")
        canvas = event.widget
        if hasattr(canvas, "oval"):
            canvas.delete(canvas.oval)
        rayon = 5
        canvas.oval = canvas.create_oval(
            event.x - rayon, event.y - rayon,
            event.x + rayon, event.y + rayon,
            outline="red", width=2
        )

    def on_enter(self, event):
        self.picker_button.config(bg="#3a8eef")

    def on_leave(self, event):
        self.picker_button.config(bg="#4a9eff")

    def copy_hex(self):
        if self.current_hex:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.current_hex)
            self.copy_button.config(text="✓")
            self.root.after(1000, lambda: self.copy_button.config(text="📋"))


def rgb_to_hex(r, g, b):
    return f"#{r:02x}{g:02x}{b:02x}"


root = tk.Tk()
app = ColorPickerApp(root)
root.mainloop()
