from django.db import models
from django.contrib.auth.models import User
class Personne(models.Model):
    nom = models.CharField(max_length=50)
    prenom = models.CharField(max_length=50)
    sexe = models.CharField(max_length=1, choices=[('M', 'Masculin'), ('F', 'Féminin')])
    date_naissance = models.DateField()

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        verbose_name="Compte utilisateur",
        null=True,
        blank=True
    )

    class Meta:
        abstract = True
        verbose_name_plural = "Personnes"

    def __str__(self):
        return f"{self.prenom} {self.nom}"

