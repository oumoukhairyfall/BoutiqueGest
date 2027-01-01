
# Gestion des ventes — US4 (Deguène)

def enregistrer_vente(produits: dict, lignes_vente: list) -> dict:

    if not lignes_vente:
        raise ValueError("La vente doit contenir au moins un produit.")

    demandes_cumulees = {}

    for ligne in lignes_vente:
        code = ligne["code"].strip().upper()
        qte = ligne["quantite"]

        if isinstance(qte, bool) or not isinstance(qte, int) or qte <= 0:
            raise ValueError("La quantité doit être un entier positif.")

        if code not in produits:
            raise KeyError(f"Produit {code} introuvable.")

        demandes_cumulees[code] = demandes_cumulees.get(code, 0) + qte

    for code, qte_totale in demandes_cumulees.items():
        if produits[code]["stock"] < qte_totale:
            raise ValueError("Stock insuffisant pour " + code)

    total_fcfa = 0.0

    for code, qte_totale in demandes_cumulees.items():
        produits[code]["stock"] -= qte_totale
        total_fcfa += produits[code]["prix"] * qte_totale

    return {
        "lignes": lignes_vente,
        "total_fcfa": total_fcfa
    }


