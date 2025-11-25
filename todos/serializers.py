from rest_framework import serializers
from .models import Todo

""" Sérialiseur pour le modèle Todo.
Permet de convertir les instances de Todo en formats JSON/XML pour l'API REST. """

class TodoSerializer(serializers.ModelSerializer):
    class Meta:
        """Modèle et champs à inclure dans le sérialiseur."""
        model = Todo
        fields = ['id', 'title', 'status', 'note']