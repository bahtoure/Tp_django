from django.db import models
from .Personne import Personne

class Enseignant(Personne):
    pass

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name_plural = "Enseignants"
        verbose_name = "Enseignant"

        