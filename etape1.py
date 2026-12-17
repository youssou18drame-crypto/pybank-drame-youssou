
# Étape 1 - Fiche client

# 1. Déclaration des variables
nom = "Dupont"          # str : nom du client
prenom = "Paul"         # str : prénom du client
solde = 350.0           # float : accepte les montants décimaux
code_pin = "0420"       # str : conserve le zéro initial
est_bloque = False      # bool : la carte n'est pas bloquée

# 2. Affichage de la fiche client
print("===== PYBANK =====")
print(f"Client : {prenom} {nom}")
print(f"Solde : {solde:.2f} €")
print(f"Carte bloquée : {est_bloque}")

# Affichage du type de chaque variable
print(type(nom))
print(type(prenom))
print(type(solde))
print(type(code_pin))
print(type(est_bloque))

# 3. Demander un montant à ajouter
montant = input("Montant à ajouter : ")

# Convertir le texte saisi en nombre décimal
montant = float(montant)

# Ajouter le montant au solde actuel
solde = solde + montant

# Afficher le nouveau solde
print(f"Nouveau solde : {solde:.2f} €")
