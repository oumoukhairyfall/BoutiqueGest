"""Règles métier de BoutiqueGest (US1 à US5)."""
import hashlib
import hmac


class ErreurMetier(Exception):
    pass


def hacher(mot_de_passe, sel):
    return hashlib.pbkdf2_hmac("sha256", mot_de_passe.encode(), sel, 100_000)


class Boutique:
    def __init__(self):
        self.utilisateurs = {}
        self.produits = {}

    # US1 - connexion
    def creer_utilisateur(self, login, mot_de_passe, sel):
        self.utilisateurs[login] = (sel, hacher(mot_de_passe, sel))

    def connecter(self, login, mot_de_passe):
        if login not in self.utilisateurs:
            return False
        sel, empreinte = self.utilisateurs[login]
        return hmac.compare_digest(empreinte, hacher(mot_de_passe, sel))

     # US2 - produits
    def ajouter_produit(self, code, nom, prix, seuil=5):
        if code in self.produits:
            raise ErreurMetier("Code produit déjà utilisé")
        if not nom:
            raise ErreurMetier("Nom obligatoire")
        if prix <= 0:
            raise ErreurMetier("Prix invalide")
        self.produits[code] = {"nom": nom, "prix": prix, "stock": 0, "seuil": seuil}

    def _produit(self, code):
        if code not in self.produits:
            raise ErreurMetier("Produit inconnu")
        return self.produits[code]

    @staticmethod
    def _verifier_quantite(quantite):
        if type(quantite) is not int or quantite <= 0:
            raise ErreurMetier("Quantité invalide")

    # US3 - entrée en stock
    def entrer_stock(self, code, quantite):
        produit = self._produit(code)
        self._verifier_quantite(quantite)
        produit["stock"] += quantite

    # US4 - vente
    def vendre(self, lignes):
        """lignes : liste de (code, quantité). Retourne le total en FCFA."""
        if not lignes:
            raise ErreurMetier("Vente vide")
        demandes = {}
        for code, quantite in lignes:
            self._verifier_quantite(quantite)
            demandes[code] = demandes.get(code, 0) + quantite
        for code, quantite in demandes.items():
            if quantite > self._produit(code)["stock"]:
                raise ErreurMetier("Stock insuffisant")
        total = 0
        for code, quantite in demandes.items():
            produit = self.produits[code]
            produit["stock"] -= quantite
            total += produit["prix"] * quantite
        return total

    # US5 - alerte de stock bas
    def produits_en_alerte(self):
        return [c for c, p in self.produits.items() if p["stock"] < p["seuil"]]
