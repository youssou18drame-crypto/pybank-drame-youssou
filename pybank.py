
def verifier_pin(code_attendu):
    essais = 0

    while essais < 3:
        code = input("Entrez votre code PIN : ")

        if code == code_attendu:
            print("Connexion réussie")
            return True

        essais = essais + 1
        print("Code incorrect")
        print("Essais restants :", 3 - essais)

    print("Carte bloquée")
    return False


def saisir_montant():
    saisie = input("Montant : ")

    while not saisie.isdigit():
        print("Montant invalide")
        saisie = input("Montant : ")

    return int(saisie)


def deposer(solde, montant):
    if montant <= 0:
        print("Montant invalide")
    elif montant > 2000:
        print("Plafond de dépôt dépassé")
    else:
        solde = solde + montant

    return solde


def retirer(solde, montant):
    if montant <= 0:
        print("Montant invalide")
    elif montant % 10 != 0:
        print("Pas un multiple de 10")
    elif montant > 500:
        print("Plafond de retrait dépassé")
    elif montant > solde:
        print("Solde insuffisant")
    else:
        solde = solde - montant

    return solde


def rendre_billets(montant, coupures, stock):
    reste = montant
    billets = [0] * len(coupures)

    if montant <= 0:
        return []

    for i in range(len(coupures)):
        nombre = reste // coupures[i]

        if nombre > stock[i]:
            nombre = stock[i]

        billets[i] = nombre
        reste = reste - nombre * coupures[i]

    if reste != 0:
        return []

    return billets


def somme(liste):
    total = 0

    for nombre in liste:
        total = total + nombre

    return total


def maximum(liste):
    plus_grand = liste[0]

    for nombre in liste:
        if nombre > plus_grand:
            plus_grand = nombre

    return plus_grand


def minimum(liste):
    plus_petit = liste[0]

    for nombre in liste:
        if nombre < plus_petit:
            plus_petit = nombre

    return plus_petit


def afficher_historique(historique):
    print("\n===== HISTORIQUE =====")

    if len(historique) == 0:
        print("Aucune opération")
    else:
        for i in range(len(historique)):
            print(f"{i + 1}. {historique[i]:+} €")

        print("3 dernières opérations :")

        for operation in historique[-3:]:
            print(f"{operation:+} €")


def afficher_statistiques(historique):
    print("\n===== STATISTIQUES =====")

    if len(historique) == 0:
        print("Aucune opération")
        return

    depots = []
    retraits = []

    for operation in historique:
        if operation > 0:
            depots.append(operation)
        elif operation < 0:
            retraits.append(-operation)

    print(f"Total : {somme(historique):+} €")

    if len(depots) > 0:
        print("Plus gros dépôt :", maximum(depots), "€")
    else:
        print("Plus gros dépôt : aucun")

    if len(retraits) > 0:
        print("Plus gros retrait :", maximum(retraits), "€")
        print("Nombre de retraits :", len(retraits))

        moyenne = somme(retraits) / len(retraits)
        print(f"Moyenne des retraits : {moyenne:.2f} €")
    else:
        print("Aucun retrait")


def effectuer_depot(solde, historique):
    montant = saisir_montant()
    nouveau_solde = deposer(solde, montant)

    if nouveau_solde != solde:
        historique.append(montant)
        print("Dépôt réussi")

    return nouveau_solde


def effectuer_retrait(solde, historique, coupures, stock):
    montant = saisir_montant()
    nouveau_solde = retirer(solde, montant)

    if nouveau_solde == solde:
        return solde

    billets = rendre_billets(montant, coupures, stock)

    if billets == []:
        print("Retrait impossible : stock insuffisant")
        return solde

    for i in range(len(coupures)):
        stock[i] = stock[i] - billets[i]

        if billets[i] > 0:
            print(f"{billets[i]} x {coupures[i]} €")

    historique.append(-montant)
    print("Retrait réussi")

    return nouveau_solde


def rechercher(liste, montant):
    positions = []

    for i in range(len(liste)):
        if liste[i] == montant:
            positions.append(i + 1)

    return positions


def tri_bulles(liste):
    tab = liste.copy()

    for i in range(len(tab) - 1):
        for j in range(len(tab) - 1 - i):
            if tab[j] > tab[j + 1]:
                temp = tab[j]
                tab[j] = tab[j + 1]
                tab[j + 1] = temp

    return tab


def afficher_recherche(historique):
    try:
        montant = int(input("Montant à rechercher : "))
        positions = rechercher(historique, montant)

        if len(positions) == 0:
            print("Opération introuvable")
        else:
            print("Positions :", positions)

    except ValueError:
        print("Montant invalide")


def afficher_tri(historique):
    if len(historique) == 0:
        print("Aucune opération")
    else:
        print("Historique trié :", tri_bulles(historique))


def afficher_menu():
    print("\n===== PYBANK =====")
    print("1. Consulter le solde")
    print("2. Effectuer un dépôt")
    print("3. Effectuer un retrait")
    print("4. Historique")
    print("5. Statistiques")
    print("6. Rechercher")
    print("7. Historique trié")
    print("0. Quitter")


def main():
    solde = 350
    historique = []
    coupures = [50, 20, 10]
    stock = [2, 5, 20]
    if not verifier_pin("1234"):
        return
    choix = ""
    while choix != "0":
        afficher_menu()
        choix = input("Votre choix : ")
        if choix == "1":
            print(f"Solde : {solde:.2f} €")
        elif choix == "2":
            solde = effectuer_depot(solde, historique)
        elif choix == "3":
            solde = effectuer_retrait(solde, historique, coupures, stock)
        elif choix == "4":
            afficher_historique(historique)
        elif choix == "5":
            afficher_statistiques(historique)
        elif choix == "6":
            afficher_recherche(historique)
        elif choix == "7":
            afficher_tri(historique)
        elif choix == "0":
            print("Au revoir !")
        else:
            print("Choix invalide")


if __name__ == "__main__":
    main()
