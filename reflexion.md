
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
