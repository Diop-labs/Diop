# TP 2 : ticket de caisse d'une boutique (un seul article par ticket).
BOUTIQUE = "ALIMENTATION AL BARAKA"
TAUX_REMISE = 5  # remise fidélité, en pourcentage
LARGEUR = 36


def milliers(valeur: int) -> str:
    """Écrit un entier avec une espace comme séparateur de milliers : 4845 -> '4 845'."""
    return f"{valeur:,}".replace(",", " ")


# --- Partie A : saisie
client = input("Nom du client : ").strip().title()
article = input("Article : ").strip().upper()
prix_unitaire = int(input("Prix unitaire (FCFA) : "))
quantite = int(input("Quantité : "))

# --- Partie B : calculs
montant_brut = prix_unitaire * quantite
# Remise entière en francs : on multiplie d'abord, puis on utilise la division
# entière // (pas / qui donnerait un float, pas de flottant dans de l'argent).
montant_remise = montant_brut * TAUX_REMISE // 100
net_a_payer = montant_brut - montant_remise

# --- Partie C : affichage
print("=" * LARGEUR)
print(f"{BOUTIQUE:^{LARGEUR}}")
print("=" * LARGEUR)
print(f"Client : {client}")
print("-" * LARGEUR)
print(f"{'Article':<20}: {article}")
print(f"{'Prix unitaire':<20}:{milliers(prix_unitaire):>10} FCFA")
print(f"{'Quantité':<20}:{quantite:>10}")
print(f"{'Montant brut':<20}:{milliers(montant_brut):>10} FCFA")
print(f"{f'Remise ({TAUX_REMISE} %)':<20}:{milliers(montant_remise):>10} FCFA")
print("-" * LARGEUR)
print(f"{'NET À PAYER':<20}:{milliers(net_a_payer):>10} FCFA")
print("=" * LARGEUR)
print("  Jazakoumoullahou Khayran !")
