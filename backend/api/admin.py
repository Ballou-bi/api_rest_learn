from django.contrib import admin
from .models import Categorie, Parfum, Client, Commande

@admin.register(Commande)
class CommandeAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "client",
        "parfum",
        "quantite",
        "date_commande",
        "total_affiche",  # affichera notre propriété
    )
    list_filter = ("date_commande", "client")
    search_fields = ("client__nom", "parfum__nom")
    ordering = ("-date_commande",)

    def total_affiche(self, obj):
        return obj.total
    total_affiche.short_description = "Total"

# Enregistre les autres modèles
admin.site.register(Categorie)
admin.site.register(Parfum)
admin.site.register(Client)
