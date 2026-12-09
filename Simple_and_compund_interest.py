from tkinter import *

Window = Tk()
Window.title("Simple and Compound Interest Calculator")
Window.geometry("620x420")

welcome_label = Label(Window, text="Welcome to the Simple and Compound Interest Calculator", fg="white", bg="blue")
welcome_label.grid(row=0, column=0, padx=5, pady=10)

frame1 = Frame(Window, relief="groove", bd=5, bg="green")
frame1.grid(row=1, column=0, padx=5, pady=5)
label1 = Label(frame1, text="Principal amount", fg="white", bg="blue")
label1.pack(padx=5, pady=5)

entry1 = Entry(Window, width=15)
entry1.grid(row=2, column=0, padx=5, pady=5)

frame2 = Frame(Window, relief="groove", bd=5, bg="green")
frame2.grid(row=1, column=1, padx=5, pady=5)
label2 = Label(frame2, text="Time (in years)", fg="white", bg="blue")
label2.pack(padx=5, pady=5)

entry2 = Entry(Window, width=15)
entry2.grid(row=2, column=1, padx=5, pady=5)

frame3 = Frame(Window, relief="groove", bd=5, bg="green")
frame3.grid(row=1, column=2, padx=5, pady=5)
label3 = Label(frame3, text="Interest rate (in %)", fg="white", bg="blue")
label3.pack(padx=5, pady=5)

entry3 = Entry(Window, width=15)
entry3.grid(row=2, column=2, padx=5, pady=5)

result_text = Text(Window, height=4, width=28)
result_text.grid(row=4, column=1, padx=5, pady=5)

def calculate():
    result_text.delete("1.0", END)
    try:
        p = float(entry1.get())
        t = float(entry2.get())
        r = float(entry3.get())

        simple = (p * r * t) / 100
        compound = p * ((1 + r / 100) ** t) - p

        msg = "Simple Interest: " + str(round(simple, 2)) + "\nCompound Interest: " + str(round(compound, 2))
    except ValueError:
        msg = "Please enter valid numbers in all three boxes."

    result_text.insert(END, msg)

calc_button = Button(Window, text="Calculate", command=calculate, bg="blue", fg="white")
calc_button.grid(row=3, column=1, pady=10)

Window.mainloop()