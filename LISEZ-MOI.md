# Partie I — TP et fil rouge (corrigés)

Tout est testé avec Python 3.13 ; le code utilise `type X = ...` (Python 3.12+), donc 3.14 convient aussi.

## Lancer un exercice
Avec uv (comme dans le cours) :
```
cd tp02_ticket
uv init .            # une seule fois, si le dossier n'est pas déjà un projet uv
uv run main.py
```
Ou simplement : `python main.py` dans le dossier.

## Contenu
| Dossier | Ce que c'est |
|---|---|
| `tp01_prise_en_main` | TP ch. 1 : moyenne pondérée + `README.md` (questions 2, 4, 5, 10) |
| `tp02_ticket` | TP ch. 2 : ticket de caisse + `README.md` (questions 5, 6) |
| `tp03_caisse` | TP ch. 3 : caisse (boucle, remise, `match`) + `README.md` (questions 7, 8) |
| `tp04_caisse_fonctions` | TP ch. 4 : même caisse en fonctions + `README.md` (question 11) |
| `tp05_stock` | TP ch. 5 : stock avec tuples + `README.md` (questions 8, 10, 11) |
| `tp06_ventes` | TP noté ch. 6 : dictionnaires, ensembles, compréhensions |
| `filrouge_scolarite/etape1` … `etape6` | le fil rouge, une version de `main.py` par chapitre |

Les 6 étapes du fil rouge reproduisent les scripts du cours et donnent les mêmes sorties
(par ex. étape 5 : moyenne de classe 12.45, taux de réussite 66.7 % ; étape 6 : Sita 17.45,
une inscription en double, une note manquante).

Pour réviser : ne recopie pas, relis, puis refais chaque TP de mémoire dans un dossier vide.
