from django.db import models


# Create your models here.
class Employe(models.Model):   # la table Employe
    nom = models.CharField(max_length=100)   
    email = models.EmailField()          
    poste = models.CharField(max_length=100)  
    salaire = models.DecimalField(max_digits=8 , decimal_places=2)

    def __str__(self):
        return self.nom