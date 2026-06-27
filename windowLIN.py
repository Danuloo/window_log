import tkinter as tk
from tkinter import messagebox 

def Registration():
    regLog = logentry.get()
    regPass = pasentry.get()

    ofile = open('scum.txt', 'a')
    ofile.write (f"Login: {regLog}\n")
    ofile.write(f"Pass: {regPass}\n")
    ofile.write('\n')
    ofile.close()
    messagebox.showinfo("Message", "Реєстрація успішна")

def LogIn():
    inLog = logentry.get()
    inPass = pasentry.get()
    logfile = open('scum.txt','r')
    found = False

    for lf in logfile:
        if lf.startswith("Login:"):
            sliceLine = lf.split()
            striplog = sliceLine[1]
            doneLog = striplog

        elif lf.startswith("Pass:"):
            sliceLine2 = lf.split()
            strippas = sliceLine2[1]
            donePass = strippas

            if inLog == doneLog and inPass == donePass:
                found = True
                break
    logfile.close()

    if found:
        messagebox.showinfo("Log in", "You are loggined")
    else:
        messagebox.showerror("Error", "Incorrect password or login")

#вікно
regwin = tk.Tk()
regwin.title("Реєстрація")
regwin.geometry('300x300')
reg_label = tk.Label(regwin, text="Реєстрація", font=("Arial", 13))
reg_label.pack(padx=15, pady=10)

logentry = tk.Entry(regwin, font=("Arial", 13))
logentry.pack(padx=10, pady=5)
log_label = tk.Label(text="Логін:")
log_label.pack(padx=15, pady=1, )

pasentry = tk.Entry(regwin, font=("Arial", 13))
pasentry.pack(padx=10,pady=10)
log_label = tk.Label(regwin, text="Пароль:")
log_label.pack(padx=15, pady=1)

butlogin = tk.Button(regwin, text="Вхід", font=("Arial", 12), bg = "green", command=LogIn)
butlogin.pack(padx=10, pady=10)
butreg = tk.Button(regwin, text="Зареєструватися", font=("Arial", 12), bg = "lightblue", command=Registration)
butreg.pack(padx=10, pady=10)
regwin.mainloop()
