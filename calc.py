while True:
    print("\t\t\t\t\t\t\tmenu : ")
    print(" 1 - addition ")
    print(" 2 - sub ")
    print(" 3 - mult  ")
    print(" 4 - div ")
    print(" 5 - power ")
    print(" 6 - quit ")
    print("---------------------------")

    choix = int(input("entrer votre choix (1-6) : \t "))

    if choix == 1:
        try:
            a = float(input("entrer a : "))
            b = float(input("entrer b : "))
            result = a + b
            print("Resultat =", result)
        except:
            print("error")
    elif choix == 2:
        try:
            a = float(input("entrer a : "))
            b = float(input("entrer b : "))
            result = a - b
            print("Resultat =", result)
        except:
            print("error")  
    elif choix == 3:
        try:
            a = float(input("entrer a : "))
            b = float(input("entrer b : "))
            result = a * b
            print("Resultat =", result)
        except:
            print("error")                
    elif choix == 4:
        try:
            a = float(input("entrer a : "))
            b = float(input("entrer b : "))
            result = a / b
            print("Resultat =", result)
        except:
            print("error")  
    elif choix == 5:
        try:
            a = float(input("entrer a : "))
            b = float(input("entrer b : "))
            result = a ** b
            print("Resultat =", result)
        except:
            print("error")        
    elif choix == 6:
        print("Goodbye 👋")
        break
    