# TP 1 — Prise en main

## Question 2 — versions installées
Commandes à lancer sur ta machine et à recopier ici (le résultat dépend de ton installation) :

```
$ uv --version
uv 0.x.y (...)
$ uv python list --only-installed
cpython-3.14.x-...   <chemin de l'interpréteur>
```

## Question 3 — calculs du mode interactif
```
>>> 365 * 24 * 3600
31536000
>>> divmod(2027, 12)       # ou 2027 // 12 et 2027 % 12
(168, 11)
>>> 2 ** 64
18446744073709551616
```

## Question 4 — 2^64 dans un `unsigned long` de 64 bits en C ?
**Non.** Le plus grand `unsigned long` sur 64 bits est 2^64 − 1 = 18 446 744 073 709 551 615.
2^64 est une unité de plus : en C il y aurait un dépassement (le résultat reviendrait à 0).
Un `int` Python n'a pas de taille fixe : il grandit autant que nécessaire, donc 2 ** 64 fonctionne sans problème.

## Question 5 — erreur du guillemet oublié
`print("As-Salamou Aleykoum !)` donne :

```
SyntaxError: unterminated string literal (detected at line 1)
```
C'est une **SyntaxError** : Python détecte l'erreur en lisant le code, avant de l'exécuter
(rien n'est affiché).

## Question 10 — provoquer des erreurs
| Erreur | Code fautif | Dernière ligne du message | Correction |
|---|---|---|---|
| SyntaxError | `print("Module :, module)` | `SyntaxError: unterminated string literal (detected at line N)` | fermer le guillemet |
| IndentationError | une ligne indentée sans raison (`    y = 2`) | `IndentationError: unexpected indent` | retirer l'indentation |
| NameError | `print(moyene)` (faute de frappe) | `NameError: name 'moyene' is not defined. Did you mean: 'moyenne'?` | corriger le nom |

Le numéro de ligne indiqué est celui où Python a **détecté** le problème (parfois la ligne
juste après la vraie faute). Les deux premières erreurs empêchent tout lancement ; la
NameError n'arrive qu'à l'exécution, quand la ligne est atteinte.
