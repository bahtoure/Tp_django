from django.shortcuts import render, get_object_or_404
from ..models import Eleve, Niveau, Matiere, Note
from Templating_ifnti.controleur_notes import generate_pdf_notes
from Templating_ifnti.controleur_synthese import generate_pdf_synthese



from django.http import FileResponse, Http404
from Templating_ifnti.controleur import generate_pdf
from django.shortcuts import render

from ..forms.EleveForm import EleveForm
from django.shortcuts import redirect
import os


def eleves(request):
    eleves = Eleve.objects.all()
    return render(request, "notes/eleves.html", {"eleves": eleves})

def eleve(request, id):
    e = get_object_or_404(Eleve, pk=id)
    return render(request, "notes/eleve.html", {"eleve": e})



def add_eleve(request):
    if request.method == 'POST':
        form = EleveForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/notes/eleves/')
    else:
        form = EleveForm()
    return render(request, 'notes/add_eleve.html', {'form': form})

def update_eleve(request, id):
    eleve = get_object_or_404(Eleve, id=id)
    if request.method == 'POST':
        form = EleveForm(request.POST, instance=eleve)
        if form.is_valid():
            form.save()
            return redirect('/notes/eleves/')
    else:
        form = EleveForm(instance=eleve)
    return render(request, 'notes/update_eleve.html', {'form': form})


def listEleves(request):
    
    #  Récupérer tous les élèves
    context = {"eleves": Eleve.objects.all()}

    generate_pdf(context)

    #  Définir le chemin du fichier généré
    pdf_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "out", "liste_eleves.pdf")

    #  Vérifier que le PDF a bien été créé
    if not os.path.exists(pdf_path):
        raise Http404("Le fichier PDF n'existe pas.")

    #  Retourner le PDF dans le navigateur
    return FileResponse(open(pdf_path, "rb"), content_type="application/pdf")



def listeNiveauElv(request, niveau_id):
    # Récupérer le niveau choisi
    niveau = get_object_or_404(Niveau, pk=niveau_id)

    # Récupérer les élèves du niveau
    eleves = Eleve.objects.filter(niveau=niveau)

    # Préparer le contexte pour le PDF
    context = {
        "titre": f"LISTE DES ELEVES DU NIVEAU {niveau.nom}",  # titre dynamique
        "eleves": eleves,
    }

    # Génération du PDF
    generate_pdf(context)

    # Chemin du PDF généré
    pdf_path = "out/liste_eleves.pdf"

    if not os.path.exists(pdf_path):
        raise Http404("Le fichier PDF n'existe pas.")

    return FileResponse(open(pdf_path, "rb"), content_type="application/pdf")


def notesEleves(request, matiere_id):
    # Charger la matière
    try:
        matiere = Matiere.objects.get(id=matiere_id)
    except Matiere.DoesNotExist:
        raise Http404("Matière introuvable")

    # Récupérer toutes les notes associées
    notes = Note.objects.filter(matiere=matiere)

    # Construire une liste propre pour le contexte
    data_notes = []
    for note in notes:
        data_notes.append({
            "matricule": note.eleve.matricule,
            "nom": note.eleve.nom,
            "prenom": note.eleve.prenom,
            "note": note.valeur if note.valeur else "",
            "moyenne": note.valeur if note.valeur else "",
        })

    # template LaTeX
    context = {
        "matiere": matiere.nom,
        "notes": data_notes,
    }

    # PDF via le nouveau contrôleur
    pdf_path = generate_pdf_notes(context)

    # Vérifier si le PDF existe
    if not os.path.exists(pdf_path):
        raise Http404("PDF non généré")

    #  Retourner le PDF
    return FileResponse(open(pdf_path, "rb"), content_type="application/pdf")



def notesSynthese(request):
    # Charger tous les élèves
    eleves = Eleve.objects.all()

    # Construire la synthèse pour chaque élève
    data_eleves = []

    for e in eleves:
        # Récupérer toutes ses notes
        notes = Note.objects.filter(eleve=e)

        moyennes = {}
        for note in notes:
            mat = note.matiere.nom
            if mat not in moyennes:
                moyennes[mat] = []
            moyennes[mat].append(note.valeur)

        # Calculer la moyenne finale par matière
        moyennes_finales = {
            mat: sum(vals) / len(vals) for mat, vals in moyennes.items()
        }

        data_eleves.append({
            "matricule": e.matricule,
            "nom": e.nom,
            "prenom": e.prenom,
            "moyennes": moyennes_finales
        })

    context = {
        "eleves": data_eleves
    }

    #  PDF
    pdf_path = generate_pdf_synthese(context)

    return FileResponse(open(pdf_path, "rb"), content_type="application/pdf")
