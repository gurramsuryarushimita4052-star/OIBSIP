import tkinter as tk
from tkinter import ttk, messagebox
import secrets
import string


class PasswordGenerator:

    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Password Generator")
        self.root.geometry("650x800")
        self.root.resizable(True, True)

        self.root.configure(bg="#f0f4f8")

        self.history = []

        self.uppercase = tk.BooleanVar(value=True)
        self.lowercase = tk.BooleanVar(value=True)
        self.numbers = tk.BooleanVar(value=True)
        self.symbols = tk.BooleanVar(value=True)
        self.exclude_ambiguous = tk.BooleanVar(value=False)

        self.create_interface()

    def create_interface(self):

        title = tk.Label(
            self.root,
            text="PASSWORD GENERATOR",
            font=("Arial", 22, "bold"),
            bg="#f0f4f8",
            fg="#1e3a5f"
        )
        title.pack(pady=20)

        subtitle = tk.Label(
            self.root,
            text="Create strong and secure passwords",
            font=("Arial", 11),
            bg="#f0f4f8",
            fg="#555555"
        )
        subtitle.pack()

        main_frame = tk.Frame(
            self.root,
            bg="white",
            padx=25,
            pady=20
        )
        main_frame.pack(padx=30, pady=20, fill="both")

        # Password length
        tk.Label(
            main_frame,
            text="Password Length",
            font=("Arial", 12, "bold"),
            bg="white"
        ).pack(anchor="w")

        self.length = tk.IntVar(value=16)

        tk.Spinbox(
            main_frame,
            from_=8,
            to=64,
            textvariable=self.length,
            width=10,
            font=("Arial", 12)
        ).pack(anchor="w", pady=8)

        # Character options
        tk.Label(
            main_frame,
            text="Choose Character Types",
            font=("Arial", 12, "bold"),
            bg="white"
        ).pack(anchor="w", pady=(15, 5))

        options = [
            ("Uppercase Letters (A-Z)", self.uppercase),
            ("Lowercase Letters (a-z)", self.lowercase),
            ("Numbers (0-9)", self.numbers),
            ("Special Symbols (!@#$...)", self.symbols),
        ]

        for text, variable in options:
            tk.Checkbutton(
                main_frame,
                text=text,
                variable=variable,
                bg="white",
                font=("Arial", 10)
            ).pack(anchor="w")

        tk.Checkbutton(
            main_frame,
            text="Exclude ambiguous characters (0, O, l, 1)",
            variable=self.exclude_ambiguous,
            bg="white",
            font=("Arial", 10)
        ).pack(anchor="w", pady=8)

        # Generate button
        tk.Button(
            main_frame,
            text="GENERATE PASSWORD",
            command=self.generate_password,
            bg="#2563eb",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=15,
            pady=10,
            cursor="hand2"
        ).pack(pady=15)

        # Password display
        tk.Label(
            main_frame,
            text="Generated Password",
            font=("Arial", 11, "bold"),
            bg="white"
        ).pack(anchor="w")

        self.password_entry = tk.Entry(
            main_frame,
            font=("Consolas", 14),
            justify="center",
            width=38,
            state="readonly"
        )
        self.password_entry.pack(pady=10)

        # Copy button
        tk.Button(
            main_frame,
            text="COPY PASSWORD",
            command=self.copy_password,
            bg="#16a34a",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=12,
            pady=7,
            cursor="hand2"
        ).pack()

        # Strength indicator
        self.strength_label = tk.Label(
            main_frame,
            text="Password Strength: Not Generated",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#555555"
        )
        self.strength_label.pack(pady=15)

        # History
        tk.Label(
            main_frame,
            text="Recently Generated Passwords",
            font=("Arial", 11, "bold"),
            bg="white"
        ).pack(anchor="w", pady=(5, 5))

        self.history_box = tk.Listbox(
            main_frame,
            height=5,
            width=55,
            font=("Consolas", 9)
        )
        self.history_box.pack()

        tk.Label(
            self.root,
            text="Developed using Python | Oasis Infobyte Internship",
            font=("Arial", 9),
            bg="#f0f4f8",
            fg="#666666"
        ).pack(pady=5)

    def generate_password(self):

        try:
            length = self.length.get()

            if not isinstance(length, int) or not 8 <= length <= 64:
                raise ValueError

        except (ValueError, tk.TclError):
            messagebox.showerror(
                "Invalid Length",
                "Enter a password length between 8 and 64."
            )
            return

        character_sets = []

        if self.uppercase.get():
            character_sets.append(string.ascii_uppercase)

        if self.lowercase.get():
            character_sets.append(string.ascii_lowercase)

        if self.numbers.get():
            character_sets.append(string.digits)

        if self.symbols.get():
            character_sets.append("!@#$%^&*()-_=+[]{}?")

        if not character_sets:
            messagebox.showwarning(
                "Selection Required",
                "Please select at least one character type."
            )
            return

        if self.exclude_ambiguous.get():

            ambiguous = "0O1lI"

            character_sets = [
                "".join(c for c in group if c not in ambiguous)
                for group in character_sets
            ]

            character_sets = [
                group for group in character_sets if group
            ]

            if not character_sets:
                messagebox.showerror(
                    "Invalid Selection",
                    "No usable characters are available."
                )
                return

        if len(character_sets) > length:
            messagebox.showwarning(
                "Invalid Length",
                "Password length must be at least the number of selected character types."
            )
            return

        all_characters = "".join(character_sets)

        password = [
            secrets.choice(group)
            for group in character_sets
        ]

        password.extend(
            secrets.choice(all_characters)
            for _ in range(length - len(password))
        )

        secrets.SystemRandom().shuffle(password)

        final_password = "".join(password)

        self.password_entry.config(state="normal")
        self.password_entry.delete(0, tk.END)
        self.password_entry.insert(0, final_password)
        self.password_entry.config(state="readonly")

        self.update_strength(final_password, character_sets)
        self.update_history(final_password)

    def update_strength(self, password, character_sets):

        score = 0

        if len(password) >= 12:
            score += 1

        if len(password) >= 16:
            score += 1

        if len(character_sets) >= 3:
            score += 1

        if len(character_sets) == 4:
            score += 1

        if score <= 1:
            strength = "Weak"
        elif score <= 2:
            strength = "Medium"
        elif score == 3:
            strength = "Strong"
        else:
            strength = "Very Strong"

        self.strength_label.config(
            text=f"Password Strength: {strength}"
        )

    def copy_password(self):

        password = self.password_entry.get()

        if not password:
            messagebox.showwarning(
                "No Password",
                "Generate a password first."
            )
            return

        self.root.clipboard_clear()
        self.root.clipboard_append(password)
        self.root.update()

        messagebox.showinfo(
            "Copied",
            "Password copied to clipboard!"
        )

    def update_history(self, password):

        self.history.insert(0, password)

        self.history = self.history[:5]

        self.history_box.delete(0, tk.END)

        for item in self.history:
            self.history_box.insert(tk.END, item)


if __name__ == "__main__":

    root = tk.Tk()

    app = PasswordGenerator(root)

    root.mainloop()