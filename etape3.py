solde = 350
code_pin = "1234"
essais = 0
code_ok = False

PLAFOND_RETRAIT = 500
PLAFOND_DEPOT = 2000

while essais < 3 and not code_ok:
    code_saisi = input("Entrez votre code PIN : ")

    if code_saisi == code_pin:
        code_ok = True
        print("Connexion réussie !")
    else:
        essais = essais + 1
        print("Code incorrect")
        print("Essais restants :", 3 - essais)

if not code_ok:
    print("Carte bloquée")

if code_ok:
    choix = ""

    while choix != "0":
        print("\n===== PYBANK =====")
        print("1. Consulter le solde")
        print("2. Effectuer un dépôt")
        print("3. Effectuer un retrait")
        print("0. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            print(f"Solde : {solde:.2f} €")

        elif choix == "2":
            saisie = input("Montant du dépôt : ")

            while not saisie.isdigit():
                print("Montant invalide")
                saisie = input("Montant du dépôt : ")

            montant = int(saisie)

            if montant <= 0:
                print("Erreur : montant invalide")
            elif montant > PLAFOND_DEPOT:
                print("Erreur : plafond de dépôt dépassé")
            else:
                solde = solde + montant
                print("Dépôt réussi")

            print(f"Solde : {solde:.2f} €")

        elif choix == "3":
            saisie = input("Montant du retrait : ")

            while not saisie.isdigit():
                print("Montant invalide")
                saisie = input("Montant du retrait : ")

            montant = int(saisie)

            if montant <= 0:
                print("Erreur : montant invalide")
            elif montant % 10 != 0:
                print("Erreur : pas un multiple de 10")
            elif montant > PLAFOND_RETRAIT:
                print("Erreur : plafond de retrait dépassé")
            elif montant > solde:
                print("Erreur : solde insuffisant")
            else:
                solde = solde - montant
                print("Retrait réussi")

            print(f"Solde : {solde:.2f} €")

        elif choix == "0":
            print("Au revoir !")

        else:
            print("Choix invalide")