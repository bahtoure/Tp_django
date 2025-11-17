from django.shortcuts import render, get_object_or_404, redirect
from ..models import Enseignant
from ..forms.EnseignantForm import EnseignantForm

def enseignants(request):
    enseignants = Enseignant.objects.all()
    return render(request, "notes/enseignants.html", {"enseignants": enseignants})


def add_enseignant(request):
    if request.method == 'POST':
        form = EnseignantForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/notes/enseignants/')
    else:
        form = EnseignantForm()
    return render(request, 'notes/add_enseignant.html', {'form': form})


def update_enseignant(request, id):
    enseignant = get_object_or_404(Enseignant, id=id)
    if request.method == 'POST':
        form = EnseignantForm(request.POST, instance=enseignant)
        if form.is_valid():
            form.save()
            return redirect('/notes/enseignants/')
    else:
        form = EnseignantForm(instance=enseignant)
    return render(request, 'notes/update_enseignant.html', {'form': form})
