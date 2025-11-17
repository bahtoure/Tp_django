from django.db import models
from .Personne import Personne
from .Niveau import Niveau
from .Matiere import Matiere
from django.contrib.auth.models import User

class Eleve(Personne):
	
    matricule = models.CharField(max_length=50)
    niveau = models.ForeignKey(Niveau, on_delete=models.CASCADE)
    matieres = models.ManyToManyField(Matiere,blank=True,
    verbose_name="Matières suivies (peut etre vide)"
)

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        verbose_name="Compte utilisateur",
        null=True,
        blank=True
    )
    def __str__(self):
        return self.nom

    class Meta:
        verbose_name_plural = "Eleves"
        verbose_name = "Eleve"


    def save(self, *args, **kwargs):
        
        if not self.matricule:
            self.matricule = (
                self.nom[:2].upper()
                + self.prenom[:2].upper()
                + self.sexe[0].upper()
                + str(self.date_naissance.year)
            )

        super().save(*args, **kwargs)

        if self.niveau and not self.matieres.exists():
            matieres_du_niveau = Matiere.objects.filter(niveau=self.niveau)
            self.matieres.set(matieres_du_niveau)









            