from django.contrib import admin
from .models import Niveau, Eleve, Enseignant, Matiere, Note
from .forms import EleveForm
from datetime import date
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin

# Personnalisation de l’en-tête admin
admin.site.site_header = "IFNTI — Administration"
admin.site.site_title = "IFNTI Admin"
admin.site.index_title = "Gestion des notes"


@admin.register(Eleve)
class EleveAdmin(admin.ModelAdmin):
    list_display = ('matricule', 'nom', 'prenom', 'niveau', 'age_display', 'user')
    list_display_links = ('matricule', 'nom')
    list_editable = ('niveau',)
    list_per_page = 20
    empty_value_display = '-vide-'
    ordering = ('nom', 'prenom')
    sortable_by = ('matricule', 'nom', 'niveau')

    list_filter = ('niveau', 'matieres')
    search_fields = ('nom', 'prenom', 'matricule')
    date_hierarchy = 'date_naissance'

    fields = (
        ('nom', 'prenom', 'sexe'),
        ('date_naissance', 'matricule', 'user'),
        ('niveau',),
        ('matieres',),
    )
    readonly_fields = ('matricule',)
    raw_id_fields = ('user',)
    filter_horizontal = ('matieres',)
    save_on_top = True
    save_as = True
    show_full_result_count = False
    view_on_site = True

    def age_display(self, obj):
        if obj.date_naissance:
            today = date.today()
            age = today.year - obj.date_naissance.year
            if (today.month, today.day) < (obj.date_naissance.month, obj.date_naissance.day):
                age -= 1
            return f"{age} ans"
        return "-"
    age_display.short_description = "Âge"

    class Media:
        css = {
            'all': ('css/custom_admin.css',)
        }
        js = ('js/custom_admin.js',)


# Autres modèles 
admin.site.register(Niveau)
admin.site.register(Enseignant)
admin.site.register(Matiere)
admin.site.register(Note)



class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'is_staff', 'date_joined')
    list_filter = ('is_staff', 'is_superuser', 'is_active')

    def afficher_nom(self, obj):
        return obj.get_full_name()
    afficher_nom.short_description = "Nom complet"

# Remplace le UserAdmin d’origine
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)
