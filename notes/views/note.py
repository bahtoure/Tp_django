from django.shortcuts import render, get_object_or_404, redirect
from ..models import Note, Eleve, Matiere
from ..forms.NoteForm import NoteForm 

def add_note(request, eleve_id, matiere_id):
    eleve = get_object_or_404(Eleve, id=eleve_id)
    matiere = get_object_or_404(Matiere, id=matiere_id)

    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid(): 
            note = form.save(commit=False)
            note.eleve = eleve
            note.matiere = matiere
            note.save()
            return redirect(f"/notes/eleve/{eleve.id}/")
    else:
        form = NoteForm()

    return render(request, "notes/add_note.html", {"form": form, "eleve": eleve, "matiere": matiere})


def add_notes(request, matiere_id):
    matiere = get_object_or_404(Matiere, id=matiere_id)
    eleves = Eleve.objects.filter(matieres=matiere)

    if request.method == "POST":
        for eleve in eleves:
            valeur = request.POST.get(f"note_{eleve.id}")
            if valeur:
                Note.objects.create(eleve=eleve, matiere=matiere, valeur=float(valeur))
        return redirect("/notes/matieres/")

    return render(request, "notes/add_notes.html", {"matiere": matiere, "eleves": eleves})



