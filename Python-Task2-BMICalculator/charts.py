import customtkinter as ctk
import database

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


def show_bmi_charts(parent):

    records = database.get_all_records()

    if not records:
        from tkinter import messagebox
        messagebox.showwarning(
            "No Data",
            "Please calculate your BMI at least once before viewing charts."
        )
        return

    # Sort records from oldest to newest
    records = sorted(records, key=lambda record: record[0])

    dates = [record[8] for record in records]
    bmi_values = [record[6] for record in records]
    weights = [record[5] for record in records]

    # Create chart window
    chart_window = ctk.CTkToplevel(parent)
    chart_window.title("BMI Analytics Dashboard")
    chart_window.geometry("1050x750")

    chart_window.grid_columnconfigure(0, weight=1)
    chart_window.grid_rowconfigure(1, weight=1)

    ctk.CTkLabel(
        chart_window,
        text="BMI ANALYTICS DASHBOARD",
        font=("Arial", 26, "bold")
    ).grid(row=0, column=0, pady=20)

    # Create Matplotlib figure
    figure = Figure(figsize=(10, 7), dpi=100)

    figure.patch.set_facecolor("#1F2937")

    # BMI Trend Chart
    ax1 = figure.add_subplot(211)

    ax1.set_facecolor("#111827")

    ax1.plot(
        range(len(bmi_values)),
        bmi_values,
        marker="o",
        linewidth=2,
        markersize=7,
        label="BMI Trend"
    )

    ax1.axhline(
        18.5,
        linestyle="--",
        label="Underweight Boundary"
    )

    ax1.axhline(
        25,
        linestyle="--",
        label="Normal BMI Upper Boundary"
    )

    ax1.axhline(
        30,
        linestyle="--",
        label="Obesity Boundary"
    )

    ax1.set_title(
        "BMI History Trend",
        color="white",
        fontsize=15
    )

    ax1.set_ylabel("BMI Value", color="white")

    ax1.set_xticks(range(len(dates)))
    ax1.set_xticklabels(
        [date[:10] for date in dates],
        rotation=30,
        ha="right"
    )

    ax1.tick_params(colors="white")
    ax1.legend(fontsize=8)

    ax1.grid(alpha=0.2)

    # Weight Tracking Chart
    ax2 = figure.add_subplot(212)

    ax2.set_facecolor("#111827")

    ax2.plot(
        range(len(weights)),
        weights,
        marker="s",
        linewidth=2,
        markersize=7,
        label="Weight History"
    )

    ax2.set_title(
        "Weight Tracking History",
        color="white",
        fontsize=15
    )

    ax2.set_xlabel("Recorded Entries", color="white")
    ax2.set_ylabel("Weight (kg)", color="white")

    ax2.set_xticks(range(len(dates)))
    ax2.set_xticklabels(
        [date[:10] for date in dates],
        rotation=30,
        ha="right"
    )

    ax2.tick_params(colors="white")
    ax2.legend()

    ax2.grid(alpha=0.2)

    figure.tight_layout(pad=3)

    # Embed charts into Tkinter
    canvas = FigureCanvasTkAgg(
        figure,
        master=chart_window
    )

    canvas.draw()

    canvas.get_tk_widget().grid(
        row=1,
        column=0,
        padx=20,
        pady=10,
        sticky="nsew"
    )

    ctk.CTkLabel(
        chart_window,
        text="BMI Analytics | Historical Health Data",
        font=("Arial", 12),
        text_color="gray"
    ).grid(row=2, column=0, pady=10)