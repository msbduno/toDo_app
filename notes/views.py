from rest_framework import viewsets
from .models import Note
from .serializers import NoteSerializer

""" ViewSet pour le modèle Note, permettant les opérations CRUD via l'API REST."""

class NoteViewSet(viewsets.ModelViewSet):

    """Récupère tous les objets Note et utilise le sérialiseur NoteSerializer."""
    queryset = Note.objects.all()
    """Sérialiseur utilisé pour les opérations sur les objets Note."""
    serializer_class = NoteSerializer
