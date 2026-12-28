import customtkinter as ctk
from tkinter import messagebox, filedialog

import database

from bmi_calculator import (
    calculate_bmi,
    get_bmi_category,
    get_health_suggestion,
    validate_inputs
)

from charts import show_bmi_charts


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class BMICalculatorApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("BMI Calculator | Health Dashboard")
        self.geometry("1200x900")
        self.minsize(850, 650)

        database.create_table()

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.create_interface()
        self.load_history()

    def create_interface(self):

        # HEADER
        header = ctk.CTkFrame(
            self,
            fg_color="#172554",
            corner_radius=15
        )

        header.grid(
            row=0, column=0,
            padx=15, pady=10,
            sticky="ew"
        )

        ctk.CTkLabel(
            header,
            text="BMI HEALTH DASHBOARD",
            font=("Arial", 28, "bold"),
            text_color="white"
        ).pack(pady=(12, 4))

        ctk.CTkLabel(
            header,
            text="Monitor your Body Mass Index and track your health",
            font=("Arial", 14),
            text_color="#BFDBFE"
        ).pack(pady=(0, 12))

        # MAIN CONTENT
        main_frame = ctk.CTkFrame(
            self,
            corner_radius=15
        )

        main_frame.grid(
            row=1, column=0,
            padx=15, pady=8,
            sticky="nsew"
        )

        main_frame.grid_columnconfigure((0, 1), weight=1)
        main_frame.grid_rowconfigure(0, weight=1)

        self.create_input_section(main_frame)
        self.create_result_section(main_frame)

        self.create_history_section()

        # FOOTER
        ctk.CTkLabel(
            self,
            text="BMI Calculator | Python Internship Project",
            text_color="gray",
            font=("Arial", 11)
        ).grid(row=3, column=0, pady=5)

    # PERSONAL DETAILS SECTION
    def create_input_section(self, parent):

        frame = ctk.CTkFrame(
            parent,
            corner_radius=15
        )

        frame.grid(
            row=0, column=0,
            padx=10, pady=10,
            sticky="nsew"
        )

        frame.grid_rowconfigure(1, weight=1)
        frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            frame,
            text="PERSONAL DETAILS",
            font=("Arial", 21, "bold")
        ).grid(row=0, column=0, pady=12)

        fields = ctk.CTkScrollableFrame(
            frame,
            corner_radius=10
        )

        fields.grid(
            row=1, column=0,
            padx=12, pady=5,
            sticky="nsew"
        )

        self.name_entry = self.create_input(
            fields, "Full Name", "Enter your name"
        )

        self.age_entry = self.create_input(
            fields, "Age", "Enter your age"
        )

        ctk.CTkLabel(
            fields,
            text="Gender",
            font=("Arial", 14, "bold")
        ).pack(anchor="w", padx=15, pady=(12, 5))

        self.gender_menu = ctk.CTkOptionMenu(
            fields,
            values=[
                "Prefer not to say",
                "Female",
                "Male",
                "Other"
            ],
            width=260
        )

        self.gender_menu.pack(pady=5)

        self.height_entry = self.create_input(
            fields, "Height (cm)", "Example: 170"
        )

        self.weight_entry = self.create_input(
            fields, "Weight (kg)", "Example: 65"
        )

        button_frame = ctk.CTkFrame(
            frame,
            fg_color="transparent"
        )

        button_frame.grid(
            row=2, column=0,
            padx=10, pady=12,
            sticky="ew"
        )

        ctk.CTkButton(
            button_frame,
            text="CALCULATE BMI",
            height=48,
            font=("Arial", 16, "bold"),
            command=self.calculate
        ).pack(fill="x", padx=15, pady=5)

        ctk.CTkButton(
            button_frame,
            text="RESET",
            height=40,
            fg_color="#475569",
            hover_color="#334155",
            command=self.reset
        ).pack(fill="x", padx=15, pady=5)

    # CREATE INPUT FIELD
    def create_input(self, parent, label, placeholder):

        ctk.CTkLabel(
            parent,
            text=label,
            font=("Arial", 14, "bold")
        ).pack(anchor="w", padx=15, pady=(12, 5))

        entry = ctk.CTkEntry(
            parent,
            placeholder_text=placeholder,
            height=38,
            width=260
        )

        entry.pack(pady=5)

        return entry

    # BMI RESULT SECTION
    def create_result_section(self, parent):

        frame = ctk.CTkFrame(
            parent,
            corner_radius=15
        )

        frame.grid(
            row=0, column=1,
            padx=10, pady=10,
            sticky="nsew"
        )

        ctk.CTkLabel(
            frame,
            text="YOUR BMI RESULT",
            font=("Arial", 21, "bold")
        ).pack(pady=(25, 20))

        self.bmi_label = ctk.CTkLabel(
            frame,
            text="--",
            font=("Arial", 55, "bold"),
            text_color="#38BDF8"
        )

        self.bmi_label.pack(pady=15)

        self.category_label = ctk.CTkLabel(
            frame,
            text="Awaiting Calculation",
            font=("Arial", 22, "bold")
        )

        self.category_label.pack(pady=15)

        self.suggestion_label = ctk.CTkLabel(
            frame,
            text="Enter your details and calculate your BMI.",
            font=("Arial", 14),
            wraplength=350,
            justify="center"
        )

        self.suggestion_label.pack(padx=20, pady=20)

        ctk.CTkLabel(
            frame,
            text="ADULT BMI REFERENCE",
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        reference = (
            "Underweight: Below 18.5\n\n"
            "Normal Weight: 18.5 - 24.9\n\n"
            "Overweight: 25.0 - 29.9\n\n"
            "Obese: 30.0 or above"
        )

        ctk.CTkLabel(
            frame,
            text=reference,
            font=("Arial", 14),
            justify="left"
        ).pack(pady=10)

        ctk.CTkLabel(
            frame,
            text="BMI is a screening measure, not a diagnosis.",
            font=("Arial", 11),
            text_color="gray",
            wraplength=300
        ).pack(pady=10)

    # CALCULATE BMI
    def calculate(self):

        try:

            name = self.name_entry.get()
            age = self.age_entry.get()
            height = self.height_entry.get()
            weight = self.weight_entry.get()

            validate_inputs(
                name, age, height, weight
            )

            if int(age) < 20:

                raise ValueError(
                    "This application uses adult BMI categories. "
                    "For people under 20, age-specific BMI percentiles "
                    "are required."
                )

            height = float(height)
            weight = float(weight)

            bmi = calculate_bmi(weight, height)

            category = get_bmi_category(bmi)

            suggestion = get_health_suggestion(category)

            database.save_record(
                name,
                int(age),
                self.gender_menu.get(),
                height,
                weight,
                bmi,
                category
            )

            self.bmi_label.configure(
                text=str(bmi)
            )

            self.category_label.configure(
                text=category
            )

            self.suggestion_label.configure(
                text=suggestion
            )

            self.load_history()

            messagebox.showinfo(
                "Success",
                "BMI calculated and saved successfully!"
            )

        except ValueError as error:

            messagebox.showerror(
                "Input Error",
                str(error)
            )

        except Exception as error:

            messagebox.showerror(
                "Application Error",
                str(error)
            )

    # RESET FORM
    def reset(self):

        for entry in (
            self.name_entry,
            self.age_entry,
            self.height_entry,
            self.weight_entry
        ):

            entry.delete(0, "end")

        self.gender_menu.set("Prefer not to say")

        self.bmi_label.configure(text="--")

        self.category_label.configure(
            text="Awaiting Calculation"
        )

        self.suggestion_label.configure(
            text="Enter your details and calculate your BMI."
        )

    # HISTORY SECTION
    def create_history_section(self):

        frame = ctk.CTkFrame(
            self,
            corner_radius=15
        )

        frame.grid(
            row=2, column=0,
            padx=15, pady=8,
            sticky="ew"
        )

        ctk.CTkLabel(
            frame,
            text="BMI CALCULATION HISTORY",
            font=("Arial", 18, "bold")
        ).pack(pady=8)

        self.history_box = ctk.CTkTextbox(
            frame,
            height=95,
            font=("Consolas", 11)
        )

        self.history_box.pack(
            fill="x",
            padx=12,
            pady=5
        )

        self.history_box.configure(
            state="disabled"
        )

        # FIRST BUTTON ROW
        actions = ctk.CTkFrame(
            frame,
            fg_color="transparent"
        )

        actions.pack(pady=5)

        ctk.CTkButton(
            actions,
            text="REFRESH HISTORY",
            width=150,
            height=38,
            command=self.load_history
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            actions,
            text="VIEW BMI CHARTS",
            width=150,
            height=38,
            fg_color="#0891B2",
            hover_color="#0E7490",
            command=lambda: show_bmi_charts(self)
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            actions,
            text="EXPORT HISTORY CSV",
            width=170,
            height=38,
            fg_color="#15803D",
            hover_color="#166534",
            command=self.export_history
        ).pack(side="left", padx=5)

        # SECOND BUTTON ROW
        delete_frame = ctk.CTkFrame(
            frame,
            fg_color="transparent"
        )

        delete_frame.pack(pady=5)

        self.delete_id_entry = ctk.CTkEntry(
            delete_frame,
            placeholder_text="Enter Record ID",
            width=150,
            height=35
        )

        self.delete_id_entry.pack(
            side="left",
            padx=5
        )

        ctk.CTkButton(
            delete_frame,
            text="DELETE RECORD",
            width=140,
            height=35,
            fg_color="#DC2626",
            hover_color="#991B1B",
            command=self.delete_selected_record
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            delete_frame,
            text="CLEAR ALL HISTORY",
            width=160,
            height=35,
            fg_color="#7F1D1D",
            hover_color="#450A0A",
            command=self.clear_history
        ).pack(side="left", padx=5)

    # EXPORT HISTORY TO CSV
    def export_history(self):

        try:

            records = database.get_all_records()

            if not records:

                messagebox.showwarning(
                    "No Records",
                    "There are no BMI records to export."
                )

                return

            file_path = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[
                    ("CSV Files", "*.csv"),
                    ("All Files", "*.*")
                ],
                initialfile="BMI_History.csv"
            )

            if not file_path:
                return

            success = database.export_to_csv(file_path)

            if success:

                messagebox.showinfo(
                    "Export Successful",
                    "BMI history exported successfully!"
                )

        except Exception as error:

            messagebox.showerror(
                "Export Error",
                str(error)
            )

    # DELETE ONE RECORD
    def delete_selected_record(self):

        record_id = self.delete_id_entry.get().strip()

        if not record_id.isdigit() or int(record_id) <= 0:

            messagebox.showerror(
                "Invalid Record ID",
                "Please enter a valid positive record ID."
            )

            return

        record_id = int(record_id)

        confirm = messagebox.askyesno(
            "Confirm Deletion",
            f"Are you sure you want to delete record ID {record_id}?"
        )

        if not confirm:
            return

        deleted = database.delete_record(record_id)

        if deleted:

            self.load_history()

            self.delete_id_entry.delete(0, "end")

            messagebox.showinfo(
                "Deleted",
                f"Record ID {record_id} deleted successfully."
            )

        else:

            messagebox.showwarning(
                "Record Not Found",
                f"No record found with ID {record_id}."
            )

    # CLEAR ALL RECORDS
    def clear_history(self):

        records = database.get_all_records()

        if not records:

            messagebox.showinfo(
                "Empty History",
                "There are no records to delete."
            )

            return

        confirm = messagebox.askyesno(
            "Confirm Clear All",
            "Are you sure you want to delete ALL BMI records?\n\n"
            "This action cannot be undone."
        )

        if not confirm:
            return

        database.clear_all_records()

        self.load_history()

        self.delete_id_entry.delete(0, "end")

        messagebox.showinfo(
            "History Cleared",
            "All BMI history records have been deleted."
        )

    # LOAD HISTORY
    def load_history(self):

        records = database.get_all_records()

        self.history_box.configure(
            state="normal"
        )

        self.history_box.delete(
            "1.0",
            "end"
        )

        if not records:

            self.history_box.insert(
                "end",
                "No BMI records available yet."
            )

        else:

            for record in records:

                (
                    record_id,
                    name,
                    age,
                    gender,
                    height,
                    weight,
                    bmi,
                    category,
                    recorded_at
                ) = record

                self.history_box.insert(
                    "end",
                    f"ID: {record_id} | Name: {name} | "
                    f"Age: {age} | BMI: {bmi} | "
                    f"Category: {category}\n"
                    f"Date: {recorded_at}\n\n"
                )

        self.history_box.configure(
            state="disabled"
        )


if __name__ == "__main__":

    app = BMICalculatorApp()
    app.mainloop()