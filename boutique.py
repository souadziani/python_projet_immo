class Produit:

    def __init__(self, nom, prix, stock):
        self.nom = nom
        self.prix = prix
        self.stock = stock

    def etat_stock(self):
        if self.stock == 0:
            return "Rupture"
        elif self.stock < 5:
            return "Stock Faible"
        else:
            return "Disponible"

    def valeur_stock(self):
        return self.prix * self.stock


ecran = Produit("Écran", 189.00, 4)

print(ecran.nom)
print(ecran.stock)
print(ecran.etat_stock())
print(ecran.valeur_stock())