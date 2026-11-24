# TP 5 — Stock

## Question 8 — comment mettre à jour la quantité d'un tuple ?
Un tuple est **immuable** : `article[2] -= 1` est impossible. On construit un **nouveau tuple**
et on le range à la place de l'ancien dans la liste :

```python
nom, prix, disponible = stock[position]
stock[position] = (nom, prix, disponible - quantite)
```

## Question 10 — `sort` ou `sorted` dans `trier_par_valeur` ?
**`sorted`** : il renvoie une *nouvelle* liste et laisse `stock` dans son ordre d'origine.
Avec `stock.sort(...)` le stock reçu aurait été trié **en place** (effet de bord inattendu pour
l'appelant) et la fonction aurait renvoyé `None` (`return stock.sort(...)` ne renvoie rien d'utile).

## Question 11 — `vendre` modifie-t-elle la liste reçue ?
**Oui** : `stock[position] = ...` remplace une case de la liste passée en argument, donc la
liste de l'appelant est modifiée (les listes sont mutables et passées par référence).
La docstring le précise : « modifie la liste reçue en place ; renvoie False si l'article est
inconnu ou la quantité insuffisante ».
