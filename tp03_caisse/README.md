# TP 3 — Caisse

## Question 7 — `while` ou `for` pour la saisie des articles ?
**`while`** : on ne connaît pas à l'avance le nombre d'articles, la boucle doit tourner
jusqu'à ce que l'utilisateur valide un nom vide (`while True` + `break`). Un `for` sert quand
on connaît le nombre de tours ou qu'on parcourt une collection existante.

## Question 8 — nom vide dès le premier article
Sans protection, la boucle s'arrête immédiatement : `nombre_articles` vaut 0 et
`montant_total` vaut 0. Le programme enchaînerait sur le mode de paiement et afficherait
un récapitulatif absurde (« 0 article, net à payer 0 FCFA »).
Correction dans `main.py` : après la boucle, `if nombre_articles == 0:` on affiche
« Aucun article saisi : pas de ticket. » et on saute le reste (bloc `else`).
