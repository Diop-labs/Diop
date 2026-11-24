# TP 4 — Caisse en fonctions

## Question 11 — essai dans le mode interactif
```
$ uv run python
>>> from main import calculer_remise
>>> calculer_remise(10_000)     # sous le premier seuil (20 000)
0
>>> calculer_remise(30_000)     # entre les deux seuils : 5 %
1500
>>> calculer_remise(60_000)     # au-dessus du second seuil : 10 %
6000
```
Les résultats sont ceux attendus.

Avec la version du TP 3 c'était **impossible** : le calcul de la remise était noyé dans un
script sans fonction. `import main` aurait exécuté tout le programme (saisies au clavier
comprises), et on ne pouvait pas appeler le calcul seul avec un montant de notre choix.
Ici, les fonctions de calcul ne contiennent ni `input` ni `print`, et le programme principal
est protégé par `if __name__ == "__main__":` : l'import ne lance rien.

Remarque : la saisie des prix et quantités redemande maintenant tant que la valeur n'est pas
strictement positive (consigne B1) au lieu d'ignorer l'article.
