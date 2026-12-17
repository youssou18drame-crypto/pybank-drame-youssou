
# PyBank - Questions de réflexion

## Étape 1 : Fiche client

### Question 1 : Informations du client

- Nom et prénom : str
- Solde : float
- Code PIN : str
- État de la carte : bool

### Question 2 : Type du solde

Le type float permet de stocker des nombres décimaux.
Cependant, 0.1 + 0.2 donne 0.30000000000000004.
Dans une vraie banque, on peut utiliser des entiers en centimes.

### Question 3 : Type du code PIN

On utilise str pour conserver le zéro initial.
Par exemple, int("0420") donne 420.

### Question 4 : Fonction input()

input() renvoie toujours une chaîne de caractères.
"100" + 50 provoque une erreur TypeError.
"100" * 3 donne "100100100".
Pour calculer, on utilise int() ou float().




## Étape 2 : Dépôt et retrait

### Question 1 : Algorithme du retrait

SI montant <= 0 : montant invalide.
SINON SI montant % 10 != 0 : multiple invalide.
SINON SI montant > 500 : plafond dépassé.
SINON SI montant > solde : solde insuffisant.
SINON : effectuer le retrait.

L'ordre est important car la première erreur est affichée.
Pour 600 euros avec un solde de 350 euros,
le plafond est signalé avant le solde insuffisant.

### Question 2 : Multiple de 10

On utilise le modulo (%).

100 % 10 = 0
105 % 10 = 5

### Question 3 : Les opérateurs

- = : affectation.
- == : comparaison.
- and : toutes les conditions doivent être vraies.
- or : au moins une condition doit être vraie.

Condition d'un retrait valide :

montant > 0 and montant % 10 == 0 and montant <= 500 and montant <= solde

### Question 4 : Condition sans not

Condition initiale :

not (montant > 0 and montant <= 500)

Condition équivalente :

montant <= 0 or montant > 500




## Étape 3 : Code PIN et menu bancaire

### Question 1 : Compteur et drapeau

essais compte les tentatives incorrectes.
code_ok indique si le code PIN est correct.

### Question 2 : Arrêt de la boucle

La boucle s'arrête après trois erreurs
ou lorsque le code PIN est correct.

while essais < 3 and not code_ok:

### Question 3 : Trace d'exécution

Départ : essais = 0, code_ok = False.
1111 : essais = 1, code_ok = False.
2222 : essais = 2, code_ok = False.
1234 : essais = 2, code_ok = True.

Le menu s'affiche.

### Question 4 : While ou break

break permet de quitter une boucle.
La condition du while permet de voir directement
les conditions d'arrêt.

### Question 5 : Choix de la boucle

On utilise while car le nombre de répétitions
n'est pas connu à l'avance.
Le menu continue tant que le choix est différent de 0.

### Question 6 : Validation de la saisie

On utilise isdigit() pour vérifier la saisie.

Demander le montant.
TANT QUE la saisie ne contient pas uniquement des chiffres :
    Afficher une erreur.
    Redemander le montant.
Convertir la saisie en entier.

### Question 7 : Vérification du PIN

Le code PIN doit être vérifié avant le menu.
Le menu s'affiche uniquement si code_ok est True.




## Étape 4 : Rendu des billets

### Question 1 : Distribution de 180 euros

3 billets de 50 euros.
1 billet de 20 euros.
1 billet de 10 euros.

Total : 5 billets.

### Question 2 : Division entière et modulo

180 // 50 = 3
180 % 50 = 30

La division entière donne le nombre de billets.
Le modulo donne le montant restant.

### Question 3 : Ordre des billets

On commence par les gros billets pour essayer
de distribuer moins de billets.

### Question 4 : Algorithme pour 270 euros

Initialiser le reste avec le montant.
POUR chaque coupure :
    Calculer le nombre de billets avec //.
    Calculer le reste avec %.
    Afficher les billets utilisés.
Vérifier que le reste est égal à 0.

270 euros :
- 5 billets de 50 euros, reste 20.
- 1 billet de 20 euros, reste 0.
- 0 billet de 10 euros.

Total : 6 billets.

### Question 5 : Limite de l'algorithme glouton

Avec les coupures 50, 30 et 20,
pour 60 euros, prendre 50 euros bloque le calcul.
Pourtant, deux billets de 30 euros fonctionnent.

### Question 6 : Coupures et stock

coupures = [50, 20, 10]
stock = [2, 5, 20]

Les deux listes utilisent les mêmes indices.

for i in range(len(coupures)):

### Question 7 : Stock insuffisant

On limite le nombre de billets au stock disponible.

if nombre > stock[i]:
    nombre = stock[i]

### Question 8 : Retrait impossible

Si le reste est différent de 0, le retrait est impossible.
Le stock doit rester inchangé en cas d'échec.




## Étape 5 : Historique et statistiques

### Question 1 : Retraits négatifs

Les dépôts sont positifs et les retraits négatifs.
Cela facilite le calcul de la variation du solde.

### Question 2 : Somme sans sum()

On utilise un accumulateur et une boucle for.

total = 0

for operation in historique:
    total = total + operation

### Question 3 : Maximum sans max()

On initialise le maximum avec le premier élément,
puis on compare les autres valeurs.

Dans [-10, -40], le maximum est -10 et non 0.
Pour les dépôts et les montants absolus des retraits,
0 peut indiquer qu'aucune opération n'a été trouvée.

### Question 4 : Nombre et moyenne des retraits

On compte les opérations négatives et on additionne
leurs montants en positif.

Moyenne = total des retraits / nombre de retraits.

Il faut éviter la division par zéro.

### Question 5 : Historique vide

On vérifie si len(historique) == 0.
Cela évite une erreur IndexError.

### Question 6 : Trois dernières opérations

for operation in historique[-3:]:
    print(operation)

Si la liste contient moins de trois opérations,
seules les opérations disponibles sont affichées.




## Étape 6 : Découpage en fonctions

### Question 1 : Rôle des fonctions

- verifier_pin(code_attendu) : vérifie le PIN et renvoie un booléen.
- saisir_montant() : renvoie un montant valide.
- deposer(solde, montant) : renvoie le solde après dépôt.
- retirer(solde, montant) : renvoie le solde après retrait.
- rendre_billets(montant, coupures, stock) : renvoie les quantités de billets ou une liste vide.
- somme(liste) : renvoie la somme.
- maximum(liste) : renvoie la plus grande valeur.
- minimum(liste) : renvoie la plus petite valeur.
- afficher_menu() : affiche les choix.
- main() : organise le programme principal.

Les fonctions rendent le code plus clair
et évitent les répétitions.

### Question 2 : Print et return

print affiche un résultat.
return renvoie une valeur réutilisable dans le programme.

### Question 3 : Portée des variables

Une variable locale existe uniquement dans sa fonction.
L'utiliser en dehors peut provoquer une erreur NameError.

### Question 4 : Nouveau solde

La fonction retirer renvoie le solde pour le mettre à jour.

solde = retirer(solde, 50)

Si le retrait est refusé, le solde reste inchangé.




## Étape 7 : Recherche et tri

### Question 1

Au mieux, une seule comparaison suffit.
Au pire, il faut n comparaisons.

### Question 2

Break permet d'arrêter la boucle.
Un drapeau permet de contrôler son arrêt avec while.

### Question 3

On parcourt toute la liste et on ajoute les positions
trouvées avec append().

### Question 4

Liste de départ : [5, 1, 4, 2]

Premier passage :
[1, 5, 4, 2]
[1, 4, 5, 2]
[1, 4, 2, 5]

Deuxième passage :
[1, 2, 4, 5]

Troisième passage :
Aucun échange.

### Question 5

On peut échanger deux variables comme ceci :

a, b = b, a

### Question 6

Le plus grand élément se retrouve à la fin.
Il faut au maximum n - 1 passages.

### Question 7

On réduit les comparaisons car les derniers
éléments sont déjà triés.

### Question 8

On utilise copy() pour trier la liste
sans modifier l'historique original.




## Réflexion sur Git

### Question 1

Un commit par étape permet de suivre
la progression et de conserver les anciennes versions.

### Question 2

Un bon message de commit doit être clair
et expliquer les modifications effectuées.

### Question 3

Le dossier __pycache__ contient des fichiers
générés automatiquement par Python.
Il est inutile de les envoyer sur GitHub.
