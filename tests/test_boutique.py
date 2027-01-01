import unittest

from boutique import Boutique, ErreurMetier


class TestBoutique(unittest.TestCase):
    def setUp(self):
        self.b = Boutique()
        self.b.ajouter_produit("RIZ", "Riz 5 kg", 3500)
        self.b.entrer_stock("RIZ", 10)

    def test_total_vente(self):
        self.assertEqual(self.b.vendre([("RIZ", 3)]), 10500)
        self.assertEqual(self.b.produits["RIZ"]["stock"], 7)

    def test_entree_quantite_invalide(self):
        for quantite in (0, -4, 2.5):
            with self.subTest(quantite=quantite):
                with self.assertRaises(ErreurMetier):
                    self.b.entrer_stock("RIZ", quantite)
        self.assertEqual(self.b.produits["RIZ"]["stock"], 10)

    def test_vente_stock_insuffisant(self):
        with self.assertRaises(ErreurMetier):
            self.b.vendre([("RIZ", 11)])
        self.assertEqual(self.b.produits["RIZ"]["stock"], 10)

    def test_vente_lignes_repetees(self):
        with self.assertRaises(ErreurMetier):
            self.b.vendre([("RIZ", 6), ("RIZ", 6)])
        self.assertEqual(self.b.produits["RIZ"]["stock"], 10)
if __name__ == "__main__":
    unittest.main()
