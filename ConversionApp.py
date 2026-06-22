import tkinter as tk
from tkinter import messagebox

def cgpa_to_percentage(cgpa):
    """Convert SPPU CGPA to percentage using official formulas."""
    if cgpa >= 9.50:
        percentage = (20 * cgpa) - 100
    elif 8.25 <= cgpa <= 9.49:
        percentage = (12 * cgpa) - 25
    elif 6.75 <= cgpa <= 8.24:
        percentage = (10 * cgpa) - 7.5
    elif 5.75 <= cgpa <= 6.74:
        percentage = (5 * cgpa) + 26.25
    else:
        percentage = (cgpa - 0.75) * 10
    return percentage


def calculate():
    """Handle button click and calculate percentage."""
    try:
        cgpa = float(cgpa_entry.get())

        if cgpa < 0 or cgpa > 10:
            messagebox.showerror("Invalid Input", "CGPA must be between 0 and 10.")
            return

        percentage = cgpa_to_percentage(cgpa)
        result_label.config(text=f"Percentage: {percentage:.2f}%")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid numeric CGPA.")


# ---------- Tkinter UI ----------

root = tk.Tk()
root.title("SPPU CGPA to Percentage Converter")
root.geometry("400x250")
root.resizable(False, False)
root.configure(bg="#f0f4f7")

title = tk.Label(root, text="CGPA to Percentage Converter (SPPU)", 
                 font=("Arial", 14, "bold"), bg="#f0f4f7")
title.pack(pady=10)

frame = tk.Frame(root, bg="#f0f4f7")
frame.pack(pady=10)

cgpa_label = tk.Label(frame, text="Enter CGPA:", font=("Arial", 12), bg="#f0f4f7")
cgpa_label.grid(row=0, column=0, padx=10)

cgpa_entry = tk.Entry(frame, font=("Arial", 12), width=10)
cgpa_entry.grid(row=0, column=1)

calc_button = tk.Button(root, text="Convert", font=("Arial", 12), 
                        command=calculate, bg="#4CAF50", fg="white", width=12)
calc_button.pack(pady=10)

result_label = tk.Label(root, text="Percentage: --", font=("Arial", 13, "bold"), 
                        bg="#f0f4f7", fg="#333")
result_label.pack(pady=10)

root.mainloop()
