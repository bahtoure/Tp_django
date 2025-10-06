from django.shortcuts import render, get_object_or_404
from ..models import Matiere  

def matieres(request):
    matieres = Matiere.objects.prefetch_related("niveau", "enseignant")
    return render(request, "notes/matieres.html", {"matieres": matieres})

def matiere(request, id):
    m = get_object_or_404(Matiere.objects.prefetch_related("niveau", "enseignant"), pk=id)
    return render(request, "notes/matiere.html", {"matiere": m})
