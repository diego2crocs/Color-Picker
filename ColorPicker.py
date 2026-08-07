import tkinter as tk
import pyautogui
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
        self.history = []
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
        self.screen_button = tk.Button(
            self.root,
            text="Pick écran",
            command=self.start_screen_pick,
            bg="#4a9eff", fg="white",
            font=("Arial", 11, "bold"),
            padx=15, pady=8, relief="flat", cursor="hand2",
            activebackground="#3a8eef"
        )
        self.screen_button.pack(pady=5)
        self.root.bind("<Escape>", lambda event: self.stop_screen_pick())
        self.info_frame = tk.Frame(self.root, bg="#2b2b2b")
        self.info_frame.pack(pady=10)
        self.history_frame = tk.Frame(self.root, bg="#2b2b2b")
        self.history_frame.pack(pady=10)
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
        self.original_img = img
        self.zoom = 1.0
        self.canvas = tk.Canvas(
            self.root, width=600, height=400,
            cursor="@pipette.cur", bg="#1a1a1a"
            )
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<Control-MouseWheel>", self.on_zoom)
        self.redraw()

    def select_image(self):
        filetypes = (("png", "*.png"), ("all files", "*.*"))
        filename = fd.askopenfilename(
            title="Open a file", initialdir="/", filetypes=filetypes
        )
        if not filename:
            return None
        return filename

    def on_click(self, event):
        canvas_x = self.canvas.canvasx(event.x)
        canvas_y = self.canvas.canvasy(event.y)
        real_x = int(canvas_x / self.zoom)
        real_y = int(canvas_y / self.zoom)
        if not (0 <= real_x < self.original_img.width and 0 <= real_y < self.original_img.height):
            return
        couleur = self.original_img.getpixel((real_x, real_y))
        r, g, b = couleur
        hex_code = rgb_to_hex(r, g, b)
        self.current_hex = hex_code
        self.color_box.config(bg=hex_code)
        self.color_text.config(text=f"HEX:\t{hex_code}\nRGB:\t({r}, {g}, {b})")
        self.update_history(hex_code)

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

    def on_zoom(self, event):
        canvas_x = self.canvas.canvasx(event.x)
        canvas_y = self.canvas.canvasy(event.y)
        img_x = canvas_x / self.zoom
        img_y = canvas_y / self.zoom
        if event.delta > 0:
            self.zoom *= 1.1
        else:
            self.zoom /= 1.1
        self.redraw()
        new_canvas_x = img_x * self.zoom
        new_canvas_y = img_y * self.zoom
        self.canvas.xview_moveto((new_canvas_x - event.x) / (self.original_img.width * self.zoom))
        self.canvas.yview_moveto((new_canvas_y - event.y) / (self.original_img.height * self.zoom))

    def redraw(self):
        new_width = int(self.original_img.width * self.zoom)
        new_height = int(self.original_img.height * self.zoom)

        resized = self.original_img.resize((new_width, new_height))
        self.imgtk = ImageTk.PhotoImage(resized)

        self.canvas.delete("all")
        self.canvas.create_image(0, 0, anchor="nw", image=self.imgtk)
        self.canvas.config(scrollregion=(0, 0, new_width, new_height))

    def start_screen_pick(self):
        if hasattr(self, "after_id") and self.after_id:
            return
        self.screen_button.config(text="Capture... (Échap pour arrêter)")
        self.screen_loop()

    def screen_loop(self):
        x, y = pyautogui.position()
        r, g, b = pyautogui.pixel(x, y)
        hex_code = rgb_to_hex(r, g, b)
        self.current_hex = hex_code
        self.color_box.config(bg=hex_code)
        self.color_text.config(text=f"HEX\t{hex_code}\nRGB\t({r}, {g}, {b})")
        self.after_id = self.root.after(50, self.screen_loop)

    def stop_screen_pick(self):
        if hasattr(self, "after_id") and self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None
        self.screen_button.config(text="Pick écran")
        if self.current_hex:
            self.update_history(self.current_hex)

    def update_history(self, hex_code):
        self.history.insert(0, hex_code)
        self.history = self.history[:8]
        for widget in self.history_frame.winfo_children():
            widget.destroy()
        for color in self.history:
            square = tk.Label(
                self.history_frame, width=4, height=2,
                bg=color, borderwidth=1, relief="solid", cursor="hand2"
            )
            square.pack(side="left", padx=3)
            square.bind("<Button-1>", lambda event, c=color: self.select_from_history(c))

    def select_from_history(self, hex_code):
        self.current_hex = hex_code
        self.color_box.config(bg=hex_code)
        self.color_text.config(text=f"HEX:\t{hex_code}")
        self.root.clipboard_clear()
        self.root.clipboard_append(hex_code)


def rgb_to_hex(r, g, b):
    return f"#{r:02x}{g:02x}{b:02x}"


root = tk.Tk()
app = ColorPickerApp(root)
root.mainloop()
