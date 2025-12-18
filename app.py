def login(password):
    # Aceasta este o vulnerabilitate: parola e scrisă direct în cod
    if password == "parola_secreta_123":
        print("Acces permis!")
    else:
        print("Acces respins!")

login("test")
