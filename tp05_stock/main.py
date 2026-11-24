"""TP 5 : suivi du stock d'une boutique. Un article est un tuple (nom, prix, quantite)."""

type Article = tuple[str, int, int]

SEUIL_COMMANDE = 5
LARGEUR = 62


# --- Partie A : données et affichage
def creer_stock_initial() -> list[Article]:
    """Renvoie le stock de départ (deux articles sous le seuil de 5 unités)."""
    return [
        ("Riz 25 kg", 12500, 14),
        ("Sucre 1 kg", 850, 40),
        ("Huile 5 L", 6500, 3),
        ("Lait en poudre", 2200, 25),
        ("Savon", 300, 60),
        ("Pâtes 500 g", 600, 4),
        ("Thé vert", 450, 18),
    ]


def valeur_article(article: Article) -> int:
    """Renvoie la valeur d'une ligne de stock : prix multiplié par quantité."""
    return article[1] * article[2]


def afficher_stock(stock: list[Article]) -> None:
    """Affiche le stock en colonnes alignées."""
    print()
    print(f"{'N°':>3}  {'Article':<20}{'Prix':>9}{'Qté':>6}{'Valeur':>12}")
    print("-" * LARGEUR)
    for numero, (nom, prix, quantite) in enumerate(stock, start=1):
        print(f"{numero:>3}  {nom:<20}{prix:>9}{quantite:>6}{prix * quantite:>12}")


# --- Partie B : calculs (ni input ni print)
def valeur_totale(stock: list[Article]) -> int:
    """Renvoie la valeur de tout le stock."""
    total = 0
    for article in stock:
        total += valeur_article(article)
    return total


def articles_a_commander(stock: list[Article], seuil: int) -> list[str]:
    """Renvoie les noms des articles dont la quantité est inférieure au seuil."""
    noms = []
    for nom, _, quantite in stock:
        if quantite < seuil:
            noms.append(nom)
    return noms


def trier_par_valeur(stock: list[Article]) -> list[Article]:
    """Renvoie une NOUVELLE liste triée par valeur décroissante (stock inchangé)."""
    return sorted(stock, key=valeur_article, reverse=True)


def chercher(stock: list[Article], nom: str) -> int | None:
    """Renvoie la position de l'article portant ce nom (sans tenir compte de la casse)."""
    for position, article in enumerate(stock):
        if article[0].lower() == nom.strip().lower():
            return position
    return None


# --- Partie C : modifications
def ajouter_article(stock: list[Article], article: Article) -> None:
    """Ajoute l'article au stock (modifie la liste en place), sauf si le nom existe déjà."""
    if chercher(stock, article[0]) is None:
        stock.append(article)


def vendre(stock: list[Article], nom: str, quantite: int) -> bool:
    """Diminue la quantité de l'article ; modifie la liste reçue en place.

    Renvoie False si l'article est inconnu ou la quantité insuffisante.
    """
    position = chercher(stock, nom)
    if position is None:
        return False
    nom_stock, prix, disponible = stock[position]
    if quantite <= 0 or quantite > disponible:
        return False
    # Un tuple est immuable : on construit un nouveau tuple qui remplace l'ancien.
    stock[position] = (nom_stock, prix, disponible - quantite)
    return True


# --- Partie D : programme principal
def main() -> None:
    """Affiche le menu et exécute les choix de l'utilisateur."""
    stock = creer_stock_initial()

    while True:
        print()
        print("1. Afficher le stock")
        print("2. Afficher le stock trié par valeur")
        print("3. Articles à commander")
        print("4. Enregistrer une vente")
        print("5. Ajouter un article")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        match choix:
            case "1":
                afficher_stock(stock)
                print(f"Valeur totale du stock : {valeur_totale(stock)} FCFA")
            case "2":
                afficher_stock(trier_par_valeur(stock))
            case "3":
                a_commander = articles_a_commander(stock, SEUIL_COMMANDE)
                if a_commander:
                    print("À commander :", ", ".join(a_commander))
                else:
                    print("Rien à commander.")
            case "4":
                nom = input("Article vendu : ")
                quantite = int(input("Quantité : "))
                if vendre(stock, nom, quantite):
                    print("Vente enregistrée.")
                else:
                    print("Vente impossible : article inconnu ou stock insuffisant.")
            case "5":
                nom = input("Nom : ").strip()
                prix = int(input("Prix unitaire : "))
                quantite = int(input("Quantité : "))
                if chercher(stock, nom) is None:
                    ajouter_article(stock, (nom, prix, quantite))
                    print("Article ajouté.")
                else:
                    print("Cet article existe déjà.")
            case "0":
                print("Fin du programme.")
                break
            case _:
                print("Choix invalide : tapez 0, 1, 2, 3, 4 ou 5.")


if __name__ == "__main__":
    main()
