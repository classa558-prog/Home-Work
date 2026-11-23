from datetime import date
from tkinter import *

Window = Tk()
Window.title("Date of birth age finder.")

Label2 = Label(
    Window,
    text="Please enter your DOB in the format dd/mm/yyyy",
    fg="white",
    bg="blue",
)
Label2.pack(pady=5)

row_frame = Frame(Window)
row_frame.pack(pady=5)

frame_day = Frame(master=row_frame, bd=2, bg="green", relief="groove")
frame_day.pack(side="left", padx=5)
day_entry = Entry(master=frame_day, width=6)
day_entry.pack(padx=4, pady=4)

frame_month = Frame(master=row_frame, bd=2, bg="green", relief="groove")
frame_month.pack(side="left", padx=5)
month_entry = Entry(master=frame_month, width=6)
month_entry.pack(padx=4, pady=4)

frame_year = Frame(master=row_frame, bd=2, bg="green", relief="groove")
frame_year.pack(side="left", padx=5)
year_entry = Entry(master=frame_year, width=6)
year_entry.pack(padx=4, pady=4)


def show_age():
    day = int(day_entry.get())
    month = int(month_entry.get())
    year = int(year_entry.get())

    today = date.today()
    age = today.year - year

    if (today.month, today.day) < (month, day):
        age -= 1

    result_label.config(text=f"Age: {age}")


Button(Window, text="Calculate", command=show_age).pack(pady=5)

result_label = Label(Window, text="Age: ")
result_label.pack(pady=5)

Window.mainloop()
