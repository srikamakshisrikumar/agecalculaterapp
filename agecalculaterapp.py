import tkinter as tk
from tkinter import messagebox
from datetime import date

def calculate_age():
    try:
        d = int(entry_day.get())
        m = int(entry_month.get())
        y = int(entry_year.get())

        dob = date(y, m, d)
        today = date.today()

        age = today.year - dob.year

        # Adjust if birthday has not happened yet this year
        if (today.month, today.day) < (dob.month, dob.day):
            age -= 1

        messagebox.showinfo("Age", f"Your Age is: {age} years")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid date numbers!")

# Tkinter window
root = tk.Tk()
root.title("Age Calculator")
root.geometry("300x250")

tk.Label(root, text="Enter Date of Birth", font=("Arial", 14)).pack(pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="Day:").grid(row=0, column=0)
entry_day = tk.Entry(frame, width=5)
entry_day.grid(row=0, column=1)

tk.Label(frame, text="Month:").grid(row=1, column=0)
entry_month = tk.Entry(frame, width=5)
entry_month.grid(row=1, column=1)

tk.Label(frame, text="Year:").grid(row=2, column=0)
entry_year = tk.Entry(frame, width=8)
entry_year.grid(row=2, column=1)

tk.Button(root, text="Calculate Age", command=calculate_age, bg="lightblue").pack(pady=15)

root.mainloop()