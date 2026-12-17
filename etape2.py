
# Etape 2 : Depot et retrait

solde = 350
PLAFOND_RETRAIT = 500
PLAFOND_DEPOT = 2000

print("Bienvenue sur PyBank")
print(f"Solde actuel : {solde:.2f} €")

operation = input("Dépôt (D) ou retrait (R) ? ").upper()
montant = int(input("Montant : "))

# Depot
if operation == "D":
    if montant <= 0:
        print("Erreur : montant invalide")
    elif montant > PLAFOND_DEPOT:
        print("Erreur : plafond de dépôt dépassé")
    else:
        solde = solde + montant
        print("Dépôt réussi")

# Retrait
elif operation == "R":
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

else:
    print("Opération inconnue")

print(f"Solde : {solde:.2f} €")
