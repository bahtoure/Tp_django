from django.shortcuts import render
from ..models import Eleve, Enseignant, Matiere, Niveau, Note

def index(request):
    context = {
        'nb_eleves': Eleve.objects.count(),
        'nb_enseignants': Enseignant.objects.count(),
        'nb_matieres': Matiere.objects.count(),
        'nb_niveaux': Niveau.objects.count(),
    }
    return render(request, 'notes/index.html', context)
