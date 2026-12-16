from tkinter import *
Window = Tk()
Window.title("Password Checker")
Window.geometry("400x300")
Welcome_label = Label(text = "Welcome to the password checker, please enter your password.", bg = "blue", fg = "white")
Welcome_label.pack(pady=20)
Password_entry = Entry(show="*")
Password_entry.pack(pady=10)
Response = Text()
message = ""
def Check_password():
    if len(Password_entry.get()) < 8:
        message = "Your password is too short, please enter a password with at least 8 characters."
    elif not any(char.isdigit() for char in Password_entry.get()):
        
        message = "Your password must contain at least one digit."
    elif not any(not c.isalnum() and not c.isspace() for c in Password_entry.get()):
        message = "Your password must have at least one special character."
    else:
        message = "Your password is strong"
    if Response.get("1.0", END).strip():
        Response.delete("1.0", END)
    Response.insert("1.0", message)
    Response.pack()
    

    

Submit_button = Button(text = "Submit", command = Check_password)
Submit_button.pack(padx=10, pady=10)
Window.mainloop()