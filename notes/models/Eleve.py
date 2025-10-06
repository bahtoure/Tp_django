from django.db import models
from .Personne import Personne
from .Niveau import Niveau

class Eleve(Personne):
	
    matricule = models.CharField(max_length=50)
    niveau = models.ForeignKey(Niveau, on_delete=models.CASCADE)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name_plural = "Eleves"
        verbose_name = "Eleve"






