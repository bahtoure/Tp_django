from django.shortcuts import render, get_object_or_404
from ..models import Eleve

def eleves(request):
    eleves = Eleve.objects.all()
    return render(request, "notes/eleves.html", {"eleves": eleves})

def eleve(request, id):
    e = get_object_or_404(Eleve, pk=id)
    return render(request, "notes/eleve.html", {"eleve": e})
