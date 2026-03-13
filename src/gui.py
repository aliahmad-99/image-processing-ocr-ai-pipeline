import tkinter as tk
from tkinter import filedialog
from tkinter import scrolledtext
from PIL import Image, ImageTk
import cv2
from processor import Processor
from input import ImageInput


def hidde_log_area():
    def decorator(func):
        def wrapper(self, *args, **kwargs):
            # Show the log area if hidden
            if self.log_text.winfo_viewable():
                self.log_text.pack_forget()
            # Run the original function
            result = func(self, *args, **kwargs)
            # Log the message
            return result
        return wrapper
    return decorator

class App:
    def __init__(self, processor: Processor):
        self.processor = processor

        self.root = tk.Tk()
        self.root.title("Image Editor")

        # Toolbar
        self.toolbar = tk.Frame(self.root)
        self.toolbar.pack(side=tk.TOP, fill=tk.X)
        self.set_toolbar(self.toolbar)

        # UI elements
        self.label = tk.Label(self.root, text="No image loaded", width=20, height=15)
        self.label.pack(pady=10)

        # Text area for displaying answer
        self.log_text = scrolledtext.ScrolledText(self.root, height=6, wrap=tk.WORD, state='disabled')

    def set_toolbar(self, toolbar):
        upload_btn = tk.Button(toolbar, text="Upload Image", command=self.load_image)
        upload_btn.pack(side=tk.LEFT, padx=0, pady=2)

        capture_btn = tk.Button(toolbar, text="Capture Image", command=self.capture_image)
        capture_btn.pack(side=tk.LEFT, padx=0, pady=2)

        btn_frame = tk.Frame(toolbar)
        btn_frame.pack()

        tk.Button(btn_frame, text="Reset", command=self.reset_image).grid(row=0, column=4, padx=5)
        tk.Button(btn_frame, text="Grayscale", command=self.to_grayscale).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Edge Detect", command=self.edge_detect).grid(row=0, column=3, padx=5)
        tk.Button(btn_frame, text="Denoise", command=self.denoise).grid(row=0, column=5, padx=5)
        tk.Button(btn_frame, text="Deskew", command=self.deskew).grid(row=0, column=6, padx=5)
        tk.Button(btn_frame, text="Answer", command=self.answer).grid(row=0, column=6, padx=5)

    def toggle_log_area(self):
        if self.log_text.winfo_viewable():
            self.log_text.pack_forget()
        else:
            self.log_text.pack(fill=tk.BOTH, padx=10, pady=5)

    def set_log_text(self, text):
        self.log_text.configure(state='normal')
        self.log_text.delete('1.0', tk.END)  # Clear existing content
        self.log_text.insert(tk.END, text)
        self.log_text.configure(state='disabled')

    def run(self):
        self.root.mainloop()

    @hidde_log_area()
    def load_image(self):
        img_path = filedialog.askopenfilename()
        if img_path:
            try:
                img = ImageInput.load_image(img_path)
                self.processor.set_image(img)
                self.display_image(self.processor.get_processed_image())
            except Exception as exp:
                print(f"Upload image failed: {exp}")

    @hidde_log_area()
    def capture_image(self):
        try:
            frame = ImageInput.capture_from_camera()
            self.processor.set_image(frame)
            self.display_image(self.processor.get_processed_image())
        except Exception as e:
            print(f"Failed to capture image: {e}")

    def display_image(self, img_cv):
        img_rgb = cv2.cvtColor(img_cv, cv2.COLOR_BGR2RGB)
        img_pil = Image.fromarray(img_rgb)

        print(img_pil.size)
        (w, h) = img_pil.size
        height = min(600, h)
        width = int((height/h)*w)
        img_pil_resized = img_pil.resize((width, height))

        img_tk = ImageTk.PhotoImage(img_pil_resized)
        self.label.configure(image=img_tk, width=width, height=height)
        self.label.image = img_tk

    @hidde_log_area()
    def to_grayscale(self):
        img = self.processor.convert_to_grayscale()
        self.display_image(img)

    @hidde_log_area()
    def edge_detect(self):
        img = self.processor.edge_detect()
        self.display_image(img)

    @hidde_log_area()
    def reset_image(self):
        self.processor.reset()
        self.display_image(self.processor.get_processed_image())

    @hidde_log_area()
    def denoise(self):
        img = self.processor.denoise()
        self.display_image(img)

    @hidde_log_area()
    def deskew(self):
        img = self.processor.deskew()
        self.display_image(img)

    def answer(self):
        str_answer = self.processor.answer_pipeline()
        self.set_log_text(str_answer)
        self.toggle_log_area()
