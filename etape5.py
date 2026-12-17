solde = 350
code_pin = "1234"
essais = 0
code_ok = False

PLAFOND_RETRAIT = 500
PLAFOND_DEPOT = 2000

historique = []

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
        print("4. Historique")
        print("5. Statistiques")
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
                print("Erreur : plafond dépassé")
            else:
                solde = solde + montant
                historique.append(montant)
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
                print("Erreur : plafond dépassé")
            elif montant > solde:
                print("Erreur : solde insuffisant")
            else:
                solde = solde - montant
                historique.append(-montant)
                print("Retrait réussi")

            print(f"Solde : {solde:.2f} €")

        elif choix == "4":
            print("\n===== HISTORIQUE =====")

            if len(historique) == 0:
                print("Aucune opération")
            else:
                for i in range(len(historique)):
                    print(f"{i + 1}. {historique[i]:+} €")

                print("\n3 dernières opérations :")

                for operation in historique[-3:]:
                    print(f"{operation:+} €")

        elif choix == "5":
            print("\n===== STATISTIQUES =====")

            if len(historique) == 0:
                print("Aucune opération")

            else:
                total = 0
                gros_depot = 0
                gros_retrait = 0
                nombre_retraits = 0
                total_retraits = 0

                for operation in historique:
                    total = total + operation

                    if operation > 0:
                        if operation > gros_depot:
                            gros_depot = operation

                    elif operation < 0:
                        retrait = -operation

                        nombre_retraits = nombre_retraits + 1
                        total_retraits = total_retraits + retrait

                        if retrait > gros_retrait:
                            gros_retrait = retrait

                print(f"Total : {total:+} €")

                if gros_depot > 0:
                    print("Plus gros dépôt :", gros_depot, "€")
                else:
                    print("Plus gros dépôt : aucun")

                if nombre_retraits > 0:
                    print("Plus gros retrait :", gros_retrait, "€")
                    print("Nombre de retraits :", nombre_retraits)

                    moyenne = total_retraits / nombre_retraits
                    print(f"Moyenne des retraits : {moyenne:.2f} €")

                else:
                    print("Aucun retrait")

        elif choix == "0":
            print("Au revoir !")

        else:
            print("Choix invalide")