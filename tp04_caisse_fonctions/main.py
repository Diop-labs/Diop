"""TP 4 : la caisse du TP 3, réorganisée en fonctions."""

SEUIL_REMISE_1 = 20_000
TAUX_REMISE_1 = 0.05
SEUIL_REMISE_2 = 50_000
TAUX_REMISE_2 = 0.10
FRAIS_MOBILE = 0.01
LARGEUR = 56


# --- Partie A : calculs (ni input ni print)
def calculer_taux_remise(montant: int) -> float:
    """Renvoie 0.10, 0.05 ou 0 selon le montant total."""
    if montant >= SEUIL_REMISE_2:
        return TAUX_REMISE_2
    if montant >= SEUIL_REMISE_1:
        return TAUX_REMISE_1
    return 0


def calculer_remise(montant: int) -> int:
    """Renvoie la remise, en francs entiers, accordée sur ce montant."""
    return round(montant * calculer_taux_remise(montant))


def calculer_frais(net: int, mode: str) -> int:
    """Renvoie les frais : 1 % du net en paiement mobile (M), sinon 0."""
    if mode == "M":
        return round(net * FRAIS_MOBILE)
    return 0


def formater_montant(montant: int) -> str:
    """Renvoie le montant avec une espace entre les milliers, suivi de FCFA."""
    return f"{montant:,}".replace(",", " ") + " FCFA"


# --- Partie B : saisie et affichage
def saisir_entier_positif(message: str) -> int:
    """Redemande tant que l'entier saisi n'est pas strictement positif."""
    while True:
        valeur = int(input(message))
        if valeur > 0:
            return valeur
        print("Il faut un entier strictement positif.")


def saisir_mode_paiement() -> str:
    """Renvoie 'E', 'M' ou 'C' (la saisie accepte minuscule ou majuscule)."""
    while True:
        mode = input("Mode de paiement (E espèces, M mobile, C crédit) : ").strip().upper()
        if mode in ("E", "M", "C"):
            return mode
        print("Réponse invalide : tapez E, M ou C.")


def afficher_ligne(article: str, quantite: int, prix_unitaire: int) -> None:
    """Affiche une ligne alignée du ticket."""
    montant = quantite * prix_unitaire
    print(f"  {article:<20}{quantite:>4} x {prix_unitaire:>7} = {montant:>9} FCFA")


def afficher_recapitulatif(
    nombre_articles: int, brut: int, remise: int, frais: int, net_a_payer: int
) -> None:
    """Affiche le bas du ticket."""
    print("=" * LARGEUR)
    print(f"{'Nombre articles':<30}{nombre_articles:>16}")
    print(f"{'Montant brut':<30}{formater_montant(brut):>16}")
    print(f"{'Remise':<30}{formater_montant(remise):>16}")
    print(f"{'Frais':<30}{formater_montant(frais):>16}")
    print("-" * LARGEUR)
    print(f"{'NET À PAYER':<30}{formater_montant(net_a_payer):>16}")
    print("=" * LARGEUR)


# --- Partie C : programme principal
def main() -> None:
    """Enchaîne saisie des articles, remise, mode de paiement et récapitulatif."""
    print("=" * LARGEUR)
    print("CAISSE - ALIMENTATION AL BARAKA")
    print("=" * LARGEUR)

    total = 0
    nombre = 0
    while True:
        nom = input("Article (vide pour terminer) : ").strip()
        if nom == "":
            break
        prix = saisir_entier_positif("  Prix unitaire : ")
        quantite = saisir_entier_positif("  Quantité : ")
        afficher_ligne(nom, quantite, prix)
        total += prix * quantite
        nombre += 1

    if nombre == 0:
        print("Aucun article saisi : pas de ticket.")
        return

    remise = calculer_remise(total)
    net = total - remise
    mode = saisir_mode_paiement()
    if mode == "C":
        print("Montant inscrit au cahier du client.")
    frais = calculer_frais(net, mode)
    afficher_recapitulatif(nombre, total, remise, frais, net + frais)


if __name__ == "__main__":
    main()
