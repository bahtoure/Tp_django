from django.urls import path
from . import views
from .views import note

from .views.eleve import add_eleve, update_eleve, listEleves
from .views.enseignant import add_enseignant, update_enseignant, enseignants
from django.urls import path
from . import views
from .views.eleve import listeNiveauElv, notesEleves, notesSynthese

app_name = "notes" 


urlpatterns = [
    path('', views.index, name='index'),

    path('eleves/', views.eleves, name='eleves'),
    path('eleve/<int:id>/', views.eleve, name='eleve'),

    path('matieres/', views.matieres, name='matieres'),
    path('matiere/<int:id>/', views.matiere, name='matiere'),

    path('niveau/<int:id>/', views.niveau, name='niveau'),
        
    path('add_note/<int:eleve_id>/<int:matiere_id>/', note.add_note, name='add_note'),

    path('add_notes/<int:matiere_id>/', note.add_notes, name='add_notes'),

    path('add_eleve/', views.add_eleve, name='add_eleve'),
    path('update_eleve/<int:id>/', views.update_eleve, name='update_eleve'),

    path('enseignants/', views.enseignants, name='enseignants'),

    path('enseignants/', enseignants, name='enseignants'),
    path('add_enseignant/', add_enseignant, name='add_enseignant'),
    path('update_enseignant/<int:id>/', update_enseignant, name='update_enseignant'),

    path('liste_eleves/', listEleves, name='liste_eleves'),
    path("niveau/<int:niveau_id>/liste_eleves/", listeNiveauElv, name="liste_niveau_eleves"),
    path("notes_matiere/<int:matiere_id>/", notesEleves, name="notes_eleves"),

    path("synthese/", notesSynthese, name="notes_synthese"),

    
]














