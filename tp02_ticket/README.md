# TP 2 — Ticket de caisse

## Question 5 — saisir 850,5 pour le prix
Dernière ligne du message d'erreur :

```
ValueError: invalid literal for int() with base 10: '850,5'
```
`int()` n'accepte que des chiffres entiers : la virgule (et le point décimal) rend la chaîne
`'850,5'` invalide comme entier. Le prix est un entier de francs CFA, donc l'erreur est normale.
(On corrigera proprement la saisie avec les exceptions, chapitre 8.)

## Question 6 — sans `int(...)` autour de la quantité
Si on remplace par `quantite = input("Quantité : ")` et qu'on tape `6` :

```
montant_remise = montant_brut * TAUX_REMISE // 100
TypeError: unsupported operand type(s) for //: 'str' and 'int'
```
Le programme s'arrête à la ligne du **calcul de la remise**, pas plus tôt, parce que
`prix_unitaire * quantite` est **valide** quand `quantite` est une chaîne : `850 * "6"` répète
la chaîne `"6"` 850 fois et donne une (très longue) chaîne, sans erreur. Puis `* TAUX_REMISE`
répète encore la chaîne, mais `//` n'existe pas entre un `str` et un `int` : c'est seulement là
que Python lève l'erreur. Morale : un mauvais type ne plante pas toujours à la ligne fautive.

## Question 7 — séparateur de milliers
La fonction `milliers` du `main.py` fait :

```python
f"{valeur:,}".replace(",", " ")     # 4845 -> '4 845'
```
`:,` insère des virgules, qu'on remplace par une espace. (`f"{valeur:_}"` donne des `_`.)
