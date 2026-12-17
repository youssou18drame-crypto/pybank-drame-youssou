
# PyBank - Questions de réflexion

## Étape 1 : Fiche client

### Question 1 : De quelles informations a besoin une banque pour un client ?

Une banque a besoin de plusieurs informations pour gérer le compte d'un client :

- Le nom : str
- Le prénom : str
- Le solde du compte : float
- Le code PIN : str
- L'état de la carte bancaire : bool

Le type str permet de stocker du texte, le type float permet de stocker des nombres décimaux et le type bool permet de représenter deux états : vrai ou faux.

### Question 2 : Quel type utiliser pour le solde ?

J'ai choisi le type float pour pouvoir utiliser des montants avec des décimales.

Cependant, lorsque je calcule 0.1 + 0.2 en Python, le résultat est 0.30000000000000004 au lieu de 0.3.

Cela montre que les nombres décimaux peuvent manquer de précision en informatique. Dans une véritable application bancaire, il serait préférable d'utiliser des entiers représentant les centimes pour éviter les erreurs d'arrondi.

### Question 3 : Quel type utiliser pour le code PIN ?

Il est préférable d'utiliser le type str pour le code PIN afin de conserver tous ses chiffres, notamment le zéro au début.

Par exemple, si je convertis "0420" en entier avec int(), j'obtiens 420. Le zéro initial disparaît.

### Question 4 : Quel type renvoie la fonction input() ?

La fonction input() renvoie toujours une chaîne de caractères (str), même lorsque l'utilisateur saisit un nombre.

L'expression "100" + 50 provoque une erreur TypeError, car Python ne peut pas additionner directement du texte et un nombre entier.

L'expression "100" * 3 donne "100100100", car Python répète la chaîne de caractères trois fois.

Pour effectuer un calcul numérique, il faut convertir la saisie avec int() ou float().
  




## Étape 2 : Dépôt et retrait

### Question 1 : Algorithme du retrait

SI le montant est inférieur ou égal à 0
    ALORS afficher "Montant invalide"
SINON SI le montant n'est pas un multiple de 10
    ALORS afficher "Pas un multiple de 10"
SINON SI le montant dépasse 500 euros
    ALORS afficher "Plafond de retrait dépassé"
SINON SI le montant dépasse le solde
    ALORS afficher "Solde insuffisant"
SINON
    Soustraire le montant du solde
    Afficher "Retrait réussi"
FIN SI

Il existe quatre cas d'erreur.

L'ordre des conditions est important car le programme
affiche la première erreur rencontrée.

Par exemple, si le client possède 350 euros et veut
retirer 600 euros, le programme affiche que le plafond
est dépassé. Si on vérifie le solde en premier,
il affiche que le solde est insuffisant.

### Question 2 : Comment vérifier un multiple de 10 ?

On utilise l'opérateur modulo (%).

Si montant % 10 == 0, le montant est un multiple de 10.

Par exemple :
100 % 10 = 0
105 % 10 = 5

### Question 3 : Différence entre =, ==, and et or

Le symbole = permet de donner une valeur à une variable.

Le symbole == permet de comparer deux valeurs.

L'opérateur and signifie ET. Toutes les conditions
doivent être vraies.

L'opérateur or signifie OU. Au moins une condition
doit être vraie.

Condition d'un retrait valide :

montant > 0 and montant % 10 == 0 and montant <= 500 and montant <= solde

### Question 4 : Réécrire la condition sans not

Condition de départ :

not (montant > 0 and montant <= 500)

Condition équivalente :

montant <= 0 or montant > 500

Cela signifie que le montant est invalide s'il est
inférieur ou égal à zéro ou supérieur à 500 euros.





## Étape 3 : Code PIN et menu bancaire

### Partie A : Le code PIN

### Question 1 : Le compteur et le drapeau

La variable essais permet de compter les tentatives incorrectes.
Elle est initialisée à 0.

La variable code_ok permet de savoir si le code PIN est correct.
C'est un booléen initialisé à False.

### Question 2 : Les conditions d'arrêt de la boucle

La boucle s'arrête lorsque le client saisit le bon code PIN
ou lorsqu'il atteint trois tentatives incorrectes.

La condition est :

while essais < 3 and not code_ok:

### Question 3 : Trace d'exécution

Au départ, essais vaut 0 et code_ok vaut False.

Première tentative :
Le client saisit 1111.
Le code est incorrect.
essais vaut 1 et code_ok reste False.

Deuxième tentative :
Le client saisit 2222.
Le code est incorrect.
essais vaut 2 et code_ok reste False.

Troisième tentative :
Le client saisit 1234.
Le code est correct.
essais reste à 2 et code_ok devient True.

La boucle s'arrête et le menu bancaire s'affiche.

### Question 4 : Condition du while ou break

La condition du while est plus simple à comprendre
car elle permet de voir directement les conditions d'arrêt.

Break permet aussi de sortir d'une boucle,
mais je trouve la condition du while plus claire ici.

### Partie B : Le menu bancaire

### Question 5 : Quelle boucle utiliser ?

On utilise la boucle while car on ne connaît pas
à l'avance le nombre de fois que le client va utiliser le menu.

La boucle continue tant que le client ne choisit pas 0.

### Question 6 : Comment éviter une erreur de saisie ?

On utilise isdigit() pour vérifier que la saisie
contient uniquement des chiffres.

Pseudo-code :

Demander le montant.

TANT QUE la saisie ne contient pas uniquement des chiffres
    Afficher un message d'erreur.
    Redemander le montant.
FIN TANT QUE

Convertir la saisie en entier.

Cela évite que le programme plante lorsque
le client saisit des lettres comme abc.

### Question 7 : Où placer la vérification du code PIN ?

La vérification du code PIN doit être placée avant le menu.

Le menu doit être placé dans la condition if code_ok.

Si le code est correct, le menu s'affiche.
Si la carte est bloquée, le menu ne s'affiche pas.






## Étape 4 : Rendu des billets

### Partie A : Algorithme glouton

### Question 1 : Comment distribuer 180 euros ?

Je commence par les billets de 50 euros.

Je prends 3 billets de 50 euros, soit 150 euros.
Il reste 30 euros.

Je prends 1 billet de 20 euros.
Il reste 10 euros.

Je prends 1 billet de 10 euros.
Il reste 0 euro.

Le distributeur donne donc 5 billets au total.

### Question 2 : Division entière et modulo

180 // 50 = 3

La division entière permet de calculer le nombre
de billets de 50 euros nécessaires.

180 % 50 = 30

Le modulo permet de calculer le montant restant
après avoir distribué les billets de 50 euros.

### Question 3 : Pourquoi commencer par les gros billets ?

On commence par les billets les plus grands
pour essayer de distribuer le moins de billets possible.

Si on commence par les billets de 10 euros,
on risque de distribuer beaucoup plus de billets.

Par exemple, pour 180 euros, on utiliserait
18 billets de 10 euros au lieu de 5 billets.

### Question 4 : Pseudo-code et trace pour 270 euros

Demander le montant.
Initialiser le reste avec le montant.

POUR chaque coupure
    Calculer le nombre de billets avec la division entière.
    Calculer le reste avec le modulo.
    Afficher le nombre de billets si celui-ci est positif.
FIN POUR

Vérifier que le montant distribué correspond au montant demandé.

Trace pour 270 euros :

Billets de 50 euros :
Nombre = 5
Reste = 20 euros

Billets de 20 euros :
Nombre = 1
Reste = 0 euro

Billets de 10 euros :
Nombre = 0
Reste = 0 euro

Le distributeur donne 6 billets au total.

### Question 5 : Limites de l'algorithme glouton

Avec des billets de 50, 30 et 20 euros,
pour un retrait de 60 euros, l'algorithme
commence par prendre un billet de 50 euros.

Il reste 10 euros, mais aucun billet de 10 euros
n'est disponible.

Pourtant, il existe une solution :
2 billets de 30 euros.

Cela montre que l'algorithme glouton ne trouve
pas toujours la meilleure solution.

### Partie B : Gestion du stock

### Question 6 : Comment relier les coupures au stock ?

On utilise deux listes :

coupures = [50, 20, 10]
stock = [2, 5, 20]

Chaque coupure correspond au stock du même indice.

On utilise for i in range(len(coupures))
pour accéder aux deux listes avec le même indice.

### Question 7 : Que faire si le stock est insuffisant ?

Si le nombre de billets demandé dépasse
le nombre disponible, on utilise uniquement
les billets disponibles.

if nombre > stock[i]:
    nombre = stock[i]

Cela permet de respecter le stock sans utiliser min().

### Question 8 : Comment savoir si le retrait est impossible ?

À la fin de l'algorithme, on vérifie la variable reste.

Si reste est égal à 0, le retrait est possible.

Sinon, le retrait est impossible.

Il ne faut pas modifier le stock lorsque
le retrait est impossible.

On modifie le stock uniquement lorsque
la totalité du montant peut être distribuée.




## Étape 5 : Historique et statistiques

### Question 1 : Pourquoi stocker les retraits en négatif ?

Les dépôts sont enregistrés avec des nombres positifs
et les retraits avec des nombres négatifs.

Cela permet de calculer facilement la variation
du solde en additionnant toutes les opérations.

### Question 2 : Comment calculer la somme sans sum() ?

On utilise une variable appelée accumulateur.

On initialise total à 0.

Ensuite, on parcourt la liste avec une boucle for
et on ajoute chaque opération au total.

total = 0

for operation in historique:
    total = total + operation

### Question 3 : Comment trouver le maximum sans max() ?

Pour trouver le maximum d'une liste non vide,
on initialise le maximum avec le premier élément.

Ensuite, on compare chaque élément avec le maximum.

Si un élément est plus grand, on remplace le maximum.

Initialiser le maximum à 0 est une erreur
si tous les nombres de la liste sont négatifs.

Par exemple, dans la liste [-10, -40],
le maximum est -10 et non 0.

Dans notre programme, les montants des dépôts
et les valeurs absolues des retraits sont positifs.
On peut donc utiliser 0 pour indiquer
qu'aucune opération de ce type n'a été trouvée.

### Question 4 : Comment compter les retraits et calculer la moyenne ?

On utilise une condition pour vérifier
si une opération est négative.

Si elle est négative, on augmente le compteur
de retraits et on ajoute son montant positif
au total des retraits.

Pour calculer la moyenne, on divise le total
des retraits par le nombre de retraits.

Il faut vérifier que le nombre de retraits
est supérieur à 0 avant de faire la division.

### Question 5 : Que faire si l'historique est vide ?

On vérifie si la longueur de la liste est égale à 0.

Si la liste est vide, on affiche "Aucune opération".

Il ne faut pas accéder à historique[0]
car aucun élément n'existe dans la liste.

Cela provoquerait une erreur IndexError.

### Question 6 : Comment afficher les trois dernières opérations ?

On utilise historique[-3:].

Cette instruction permet de récupérer
les trois derniers éléments de la liste.

On utilise ensuite une boucle for pour les afficher.

for operation in historique[-3:]:
    print(operation)

Si la liste contient moins de trois opérations,
Python affiche uniquement les opérations disponibles.






## Étape 6 : Découpage en fonctions

### Question 1 : Découpage du programme en fonctions

On découpe le programme en plusieurs fonctions
pour rendre le code plus clair et éviter les répétitions.

verifier_pin(code_attendu) :
Vérifie le code PIN et renvoie True ou False.

saisir_montant() :
Demande un montant valide et renvoie un entier.

deposer(solde, montant) :
Ajoute le montant au solde et renvoie le nouveau solde.

retirer(solde, montant) :
Vérifie les conditions du retrait et renvoie le solde.

rendre_billets(montant, coupures, stock) :
Calcule les billets à distribuer et renvoie une liste.
Si le retrait est impossible, elle renvoie une liste vide.

somme(liste) :
Calcule et renvoie la somme des éléments.

maximum(liste) :
Renvoie la plus grande valeur.

minimum(liste) :
Renvoie la plus petite valeur.

afficher_menu() :
Affiche les différentes options du menu.
Elle ne renvoie aucune valeur utile.

main() :
Contient le programme principal et appelle les fonctions.

### Question 2 : Différence entre print et return

Print permet d'afficher un résultat dans le terminal.

Return permet de renvoyer un résultat pour pouvoir
le réutiliser dans le programme.

Par exemple, si la fonction somme affiche seulement
le total avec print, je ne peux pas récupérer
directement ce résultat pour calculer une moyenne.

Il est donc préférable d'utiliser return
dans une fonction de calcul.

### Question 3 : La portée des variables

Une variable créée dans une fonction est généralement
une variable locale.

Par exemple :

def exemple():
    nombre = 10

exemple()
print(nombre)

Ce programme provoque une erreur NameError
car la variable nombre existe uniquement
dans la fonction exemple.

C'est ce qu'on appelle la portée d'une variable.

### Question 4 : Pourquoi renvoyer le nouveau solde ?

La fonction retirer doit renvoyer le nouveau solde
pour que le programme principal puisse le récupérer.

Par exemple :

solde = retirer(solde, 50)

Cela permet de modifier le solde uniquement
avec le résultat renvoyé par la fonction.

Si le retrait est refusé, la fonction renvoie
le solde initial.

Cette méthode permet d'éviter les variables globales
et rend les fonctions plus faciles à tester.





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
