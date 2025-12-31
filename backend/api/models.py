from django.db import models

class Categorie(models.Model):
    nom = models.CharField(max_length=100)

class Parfum(models.Model):
    nom = models.CharField(max_length=150)
    description = models.TextField()
    prix = models.DecimalField(max_digits=7, decimal_places=2)
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE)

class Client(models.Model):
    nom = models.CharField(max_length=120)
    email = models.EmailField()

class Commande(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    parfum = models.ForeignKey(Parfum, on_delete=models.CASCADE)
    quantite = models.IntegerField()
    date_commande = models.DateTimeField(auto_now_add=True)

    @property
    def total(self):
        return self.parfum.prix * self.quantite

