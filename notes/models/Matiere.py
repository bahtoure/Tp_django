from django.db import models
from .Enseignant import Enseignant
from .Niveau import Niveau

class Matiere(models.Model):
    nom = models.CharField(max_length=50,unique=True)
    enseignant = models.ForeignKey(Enseignant, on_delete=models.CASCADE)
    niveau = models.ManyToManyField(Niveau)
    
    
    def __str__(self):
        return self.nom

    class Meta:
        verbose_name_plural = "Matieres"
        verbose_name = "Matiere"
