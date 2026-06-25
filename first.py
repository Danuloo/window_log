import tkinter as tk

regwin = tk.Tk()
regwin.title("Реєстрація")
regwin.geometry('300x300')
reg_label = tk.Label(regwin, text="Реєстрація", font=("Arial", 13))
reg_label.pack(padx=15, pady=10)

logentry = tk.Entry(regwin)
logentry.pack(padx=10, pady=5)
log_label = tk.Label(text="Логін:")
log_label.pack(padx=15, pady=1, )

pasentry = tk.Entry(regwin)
pasentry.pack(padx=10,pady=10)
log_label = tk.Label(regwin, text="Пароль:")
log_label.pack(padx=15, pady=1)

butlogin = tk.Button(regwin, text="Вхід", font=("Arial", 12), bg = "green")
butlogin.pack(padx=15, pady=10)
regwin.mainloop()
