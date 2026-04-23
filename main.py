import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import json
import os

FILE = "history.json"

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Password Generator")

        self.history = []

        # === Длина пароля ===
        tk.Label(root, text="Длина пароля").pack()
        self.length = tk.Scale(root, from_=4, to=32, orient=tk.HORIZONTAL)
        self.length.pack()

        # === Чекбоксы ===
        self.use_digits = tk.BooleanVar()
        self.use_letters = tk.BooleanVar(value=True)
        self.use_symbols = tk.BooleanVar()

        tk.Checkbutton(root, text="Цифры", variable=self.use_digits).pack()
        tk.Checkbutton(root, text="Буквы", variable=self.use_letters).pack()
        tk.Checkbutton(root, text="Спецсимволы", variable=self.use_symbols).pack()

        # === Кнопка ===
        tk.Button(root, text="Сгенерировать", command=self.generate).pack(pady=10)

        # === Таблица ===
        self.tree = ttk.Treeview(root, columns=("Password",), show="headings")
        self.tree.heading("Password", text="Сгенерированные пароли")
        self.tree.pack()

        # === Кнопки JSON ===
        tk.Button(root, text="Сохранить", command=self.save).pack()
        tk.Button(root, text="Загрузить", command=self.load).pack()

        self.load()

    def generate(self):
        length = self.length.get()

        if length < 4:
            messagebox.showerror("Ошибка", "Минимальная длина 4")
            return

        chars = ""

        if self.use_letters.get():
            chars += string.ascii_letters
        if self.use_digits.get():
            chars += string.digits
        if self.use_symbols.get():
            chars += string.punctuation

        if not chars:
            messagebox.showerror("Ошибка", "Выберите хотя бы один тип символов")
            return

        password = "".join(random.choice(chars) for _ in range(length))

        self.history.append(password)
        self.update()

    def update(self):
        self.tree.delete(*self.tree.get_children())
        for p in self.history:
            self.tree.insert("", tk.END, values=(p,))

    def save(self):
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(self.history, f, indent=4)

    def load(self):
        if os.path.exists(FILE):
            with open(FILE, "r", encoding="utf-8") as f:
                self.history = json.load(f)
                self.update()


root = tk.Tk()
app = App(root)
root.mainloop()