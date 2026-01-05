
collectionOfPasswords = {

}
while True:

    print("\nMoguce kotrole:\n\t1-Sacuvati sifru\n\t2-Prikazi mi zeljenu sifru\n\t3-Promeni sifru\n\t4-Obrisati sifru\n\t5-Zatvori aplikaciju\n")

    control = input("Koju cemo funkciju da obavimo: ")
    
    if control == "1":
        
        account = input("Kako se zove aplikacija ciju sifru cuvamo: ")
        password = input("Kako ide sifra koju cuvamo: ")
        collectionOfPasswords[account] = password

    elif control == "2":

        account = input("Koja vam je sifra potrebna: ")
        password = collectionOfPasswords.get(account)
        print(f"Sifra od aplikacije {account}, je {password}")

    elif control == "3":
        accChange = input("Ime aplikacije cijeg sifru menjas: ")

        if accChange not in collectionOfPasswords.keys():
            print("❌Aplikacija koju ste uneli je nepostojeca❌")
            continue
        newPassword = input("Nova sifra")
        collectionOfPasswords[accChange] = newPassword

    elif control == "4":
        account = input("koji account brisemo?")
        if account not in collectionOfPasswords:
            print("nepostojeci account")
            continue
        print(f"account {account} je obrisan")
        del collectionOfPasswords[account]
    elif control == "5":
        break
    

    