from django.contrib import admin

from .models import (Client,
    chauffeur,
    Vehicule,
    Destination,
    Type_service,
    Tarification,
    Expedition,
    tournee,
    Facture,
    Tracking,
    incident,
    Reclamation)



# Register your models here.

admin.site.register(Client)
admin.site.register(chauffeur)
admin.site.register(Vehicule)
admin.site.register(Destination)
admin.site.register(Type_service)
admin.site.register(Tarification)
admin.site.register(Expedition)
admin.site.register(tournee)
admin.site.register(Facture)
admin.site.register(Tracking)
admin.site.register(incident)
admin.site.register(Reclamation)