coupures = [50, 20, 10]
stock = [2, 5, 20]

print("===== RENDU DES BILLETS =====")
print("1. Stock illimité")
print("2. Stock limité")

choix = input("Votre choix : ")
montant = int(input("Montant à retirer : "))

reste = montant
total = 0

if montant <= 0 or montant % 10 != 0:
    print("Montant invalide")

elif choix == "1":

    for billet in coupures:
        nombre = reste // billet
        reste = reste % billet

        if nombre > 0:
            print(f"{nombre} x {billet} €")

        total = total + nombre * billet

    print(f"Total distribué : {total} €")

elif choix == "2":

    billets_distribues = [0, 0, 0]

    for i in range(len(coupures)):
        nombre = reste // coupures[i]

        if nombre > stock[i]:
            nombre = stock[i]

        billets_distribues[i] = nombre
        reste = reste - nombre * coupures[i]

    if reste == 0:

        for i in range(len(coupures)):
            nombre = billets_distribues[i]

            if nombre > 0:
                print(f"{nombre} x {coupures[i]} €")

            stock[i] = stock[i] - nombre
            total = total + nombre * coupures[i]

        print(f"Total distribué : {total} €")
        print("Stock restant :", stock)

    else:
        print("Retrait impossible")
        print("Stock inchangé :", stock)

else:
    print("Choix invalide")
    