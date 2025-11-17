from django import forms
from notes.models import Eleve, Matiere  

class EleveForm(forms.ModelForm):
    class Meta:
        model = Eleve
        fields = ["matricule", "nom", "prenom", "sexe", "date_naissance", "matieres", "niveau", "user"]
        labels = {
            "matricule": "Matricule",
            "nom": "Nom",
            "prenom": "Prénom",
            "sexe": "Sexe",
            "date_naissance": "Date de naissance",
            "matieres": "Matière",
            "niveau": "Niveau",
            "user": "Utilisateur"
        }

    def clean_nom(self):
        nom = self.cleaned_data.get("nom")
        if any(char.isdigit() for char in nom):
            raise forms.ValidationError("Le nom ne doit pas contenir de chiffres.")
        return nom

    def clean_prenom(self):
        prenom = self.cleaned_data.get("prenom")
        if any(char.isdigit() for char in prenom):
            raise forms.ValidationError("Le prénom ne doit pas contenir de chiffres.")
        return prenom
