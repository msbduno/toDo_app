from rest_framework import serializers
from .models import Note
from todos.models import Todo

""" Sérialiseur pour le modèle Note, incluant les tâches associées.
Permet de convertir les instances de Note en formats JSON/XML pour l'API REST. """

class NoteSerializer(serializers.ModelSerializer):
    todos = serializers.PrimaryKeyRelatedField(many=True, read_only=True)

    class Meta:
        """Modèle et champs à inclure dans le sérialiseur."""
        model = Note
        fields = ['id', 'content', 'todos']