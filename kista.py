import tkinter as tk
import matplotlib.pyplot as plt
import csv
import os
from tkinter import font
from tkcalendar import DateEntry

# === LOGIC ===
def cancel():
    root.destroy()

def submit():
    date = date_entry.get()
    weight_raw = entry.get().strip()

    if not weight_raw:
        return

    # normalize input
    weight_raw = weight_raw.replace(",", ".")

    try:
        weight = float(weight_raw)
    except ValueError:
        return

    file_exists = os.path.isfile("data.csv")

    with open("data.csv", "a", newline="") as f:
        writer = csv.writer(f)

        if not file_exists:
            writer.writerow(["date", "weight"])

        writer.writerow([date, weight])

    root.destroy()

def show_stats():
    if not os.path.exists("data.csv"):
        return

    dates = []
    weights = []

    with open("data.csv", "r") as f:
        reader = csv.DictReader(f)

        for row in reader:
            weight_str = row.get("weight", "").strip()
            date_str = row.get("date", "").strip()

            # skip broken rows
            if not weight_str or not date_str:
                continue

            try:
                weights.append(float(weight_str))
                dates.append(date_str)
            except ValueError:
                continue  # skip invalid numbers

    if not weights:
        return  # nothing to display
    
    plt.figure(figsize=(6, 4))
    plt.plot(dates, weights, marker="o")

    plt.title("Weight Statistics")
    plt.xlabel("Date")
    plt.ylabel("Weight (kg)")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()

# Create window
root = tk.Tk()
root.title("KIlo STAtistic")

# === CENTER WINDOW ON SCREEN ===
window_width = 400
window_height = 250
entry_font = font.Font(size=14)

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

x = int((screen_width / 2) - (window_width / 2))
y = int((screen_height / 2) - (window_height / 2))

root.geometry(f"{window_width}x{window_height}+{x}+{y}")

# === DATE PICKER (top-left) ===
date_entry = DateEntry(
    root,
    width=12,
    font=("Arial", 10),
    date_pattern="yyyy-mm-dd"
)
date_entry.place(relx=0.02, rely=0.02, anchor="nw")

# === INPUT FIELD (upper-middle) ===
entry = tk.Entry(root, width=15, font=entry_font)
entry.place(relx=0.5, rely=0.3, anchor="center")

kg_label = tk.Label(root, text="kg", font=entry_font)
kg_label.place(relx=0.70, rely=0.3, anchor="center")

# === BUTTONS (below input) ===
cancel_btn = tk.Button(root, text="Cancel", bg="#ff9999", activebackground="#ff6666", width=10, height=2, command=cancel)
cancel_btn.place(relx=0.35, rely=0.5, anchor="center")

submit_btn = tk.Button(root, text="Submit", bg="#90ee90", activebackground="#66cc66", width=10, height=2, command=submit)
submit_btn.place(relx=0.65, rely=0.5, anchor="center")

# === STATISTICS BUTTON (bottom-right corner) ===
stats_btn = tk.Button(
    root,
    text="📊",
    padx=0,
    pady=0,
    bd=0,
    font=("Arial", 35),            # remove border (optional)
    relief="flat"      # modern look
)
stats_btn.config(command=show_stats)

stats_btn.place(relx=0.95, rely=0.95, anchor="se")
# Run app
root.mainloop()