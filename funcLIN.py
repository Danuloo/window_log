# print("=== Реєстрація ===")
# ofile = open('scum.txt', 'a')
# ofile.write("Login: " + input("Введіть логін: ")+"\n")
# ofile.write("Pass: " + input("Введіть пароль: "))
# ofile.close()
    
print("-----Вхід-----")
logfile = open('scum.txt','r')
proc = True
while proc:
    logfile.seek(0)
    log = input("Введіть логін: ")
    pas = input("Введіть пароль: ")


    for lf in logfile:
        if lf.startswith("Login:"):
            sliceLine = lf.split()
            striplog = sliceLine[1]
            doneLog = striplog

        elif lf.startswith("Pass:"):
            sliceLine2 = lf.split()
            strippas = sliceLine2[1]
            donePass = strippas

            if log == doneLog and pas == donePass:
                proc = False
                break

    if proc == False:
        print("Вхід дозволено!")
        break
    else:
        print("Спробуйте ще")
logfile.close()
