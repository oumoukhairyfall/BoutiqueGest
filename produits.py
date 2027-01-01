

def ajouter_produit(produits, code, nom, prix, seuil_alerte=5):
    code = code.strip().upper()
    if not code or code in produits:
        raise ValueError("Code vide ou déjà utilisé.")
    if not nom or not nom.strip():
        raise ValueError("Le nom est obligatoire.")
    if prix <= 0:
        raise ValueError("Le prix doit être positif.")
    produits[code] = {"code": code, "nom": nom.strip(), "prix": prix,
                      "stock": 0, "seuil_alerte": seuil_alerte}
    return produits[code]


def lister_produits(produits):
    return list(produits.values())


def modifier_produit(produits, code, nom=None, prix=None):
    produit = produits[code.strip().upper()]
    if nom is not None and not nom.strip():
        raise ValueError("Le nom est obligatoire.")
    if prix is not None and prix <= 0:
        raise ValueError("Le prix doit être positif.")
    if nom is not None:
        produit["nom"] = nom.strip()
    if prix is not None:
        produit["prix"] = prix
    return produit


def supprimer_produit(produits, code):
    return produits.pop(code.strip().upper())


if _name_ == "_main_":
    catalogue = {}
    print("CT03 :", ajouter_produit(catalogue, "P001", "Riz 5kg", 3500))
    try:
        ajouter_produit(catalogue, "P002", "   ", 100)
    except ValueError as e:
        print("CT04 :", e)