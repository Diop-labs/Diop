# TP 3 : caisse avec plusieurs articles, remise selon le total et mode de paiement.
SEUIL_REMISE_1 = 20_000   # à partir de ce montant : remise de TAUX_REMISE_1 %
TAUX_REMISE_1 = 5
SEUIL_REMISE_2 = 50_000   # à partir de ce montant : remise de TAUX_REMISE_2 %
TAUX_REMISE_2 = 10
FRAIS_MOBILE = 1          # frais du paiement mobile, en %
LARGEUR = 56

print("=" * LARGEUR)
print("CAISSE - ALIMENTATION AL BARAKA")
print("=" * LARGEUR)

# --- Partie A : saisie des articles (on ne sait pas combien il y en aura : while)
montant_total = 0
nombre_articles = 0

while True:
    nom = input("Article (vide pour terminer) : ").strip()
    if nom == "":
        break
    prix_unitaire = int(input("  Prix unitaire : "))
    quantite = int(input("  Quantité : "))

    if prix_unitaire <= 0 or quantite <= 0:
        print("  Prix et quantité doivent être strictement positifs : article ignoré.")
        continue

    montant = prix_unitaire * quantite
    montant_total += montant
    nombre_articles += 1
    print(f"  {nom:<20}{quantite:>4} x {prix_unitaire:>7} = {montant:>9} FCFA")

# --- Question 8 : aucun article saisi -> pas de récapitulatif absurde
if nombre_articles == 0:
    print("Aucun article saisi : pas de ticket.")
else:
    # --- Partie B : remise
    if montant_total >= SEUIL_REMISE_2:
        taux = TAUX_REMISE_2
    elif montant_total >= SEUIL_REMISE_1:
        taux = TAUX_REMISE_1
    else:
        taux = 0
    remise = montant_total * taux // 100
    net = montant_total - remise

    # --- Partie C : mode de paiement
    while True:
        mode = input("Mode de paiement (E espèces, M mobile, C crédit) : ").strip().upper()
        if mode in ("E", "M", "C"):
            break
        print("Réponse invalide : tapez E, M ou C.")

    frais = 0
    match mode:
        case "E":
            pass  # espèces : rien ne change
        case "M":
            frais = net * FRAIS_MOBILE // 100
        case "C":
            print("Montant inscrit au cahier du client.")

    net_a_payer = net + frais

    print("=" * LARGEUR)
    print(f"{'Nombre d' + chr(39) + 'articles':<30}{nombre_articles:>16}")
    print(f"{'Montant brut':<30}{montant_total:>12} FCFA")
    print(f"{f'Remise ({taux} %)':<30}{remise:>12} FCFA")
    print(f"{f'Frais ({FRAIS_MOBILE} %)':<30}{frais:>12} FCFA")
    print("-" * LARGEUR)
    print(f"{'NET À PAYER':<30}{net_a_payer:>12} FCFA")
    print("=" * LARGEUR)
