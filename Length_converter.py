from tkinter import *
Window = Tk()
Window.title("Length Converter")
Window.geometry("500x300")
Top_label = Label(text = "Welcome to the length converter, please enter the length in inches.")
Entry1 = Entry()
def Converted():
    User_inches = float(Entry1.get())
    Centimeters = User_inches*2.54
    message = f"Your inches converted into Centimeters is: {Centimeters} cm"
    Text1.insert(END, message)
    Text1.pack()
Button1 = Button(text = "Convert", command = Converted)
Text1 = Text()
Top_label.pack()
Entry1.pack()
Button1.pack()
Window.mainloop()
