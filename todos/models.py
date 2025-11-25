from django.db import models


"""Modèle représentant une tâche à faire (Todo).Pour chaque tâche, on stocke un titre,
un statut (terminé ou non), et une note associée optionnelle."""

class Todo(models.Model):

    """Titre de la tâche."""
    title = models.CharField(max_length=255)

    """Statut de la tâche : True si terminée, False sinon."""
    status = models.BooleanField(default=False)

    """Clé étrangère vers le modèle Note, permettant d'associer une note à la tâche."""
    note = models.ForeignKey('notes.Note', on_delete=models.SET_NULL, null=True, blank=True, related_name='todos')


    """Représentation en chaîne de caractères de l'objet Todo."""
    def __str__(self):
        return self.title

