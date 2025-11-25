from django.db import models

""" Modèle de Note pour stocker des notes textuelles."""

class Note(models.Model):
    """"Contenu de la note."""
    content = models.TextField()

    """Représentation en chaîne de caractères de l'objet Note."""
    def __str__(self):
        return self.content[:100]


class Todo:
    pass