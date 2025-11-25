"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from todos.views import TodoViewSet
from notes.views import NoteViewSet

"""Configuration des routes de l'API REST en utilisant DefaultRouter de Django REST Framework."""

"""Initialisation du routeur par défaut."""
router = DefaultRouter()

"""Enregistrement des ViewSets pour les modèles Todo et Note."""
router.register(r'todos', TodoViewSet, basename='todo')
router.register(r'notes', NoteViewSet, basename='note')

"""Définition des URL patterns pour l'administration et l'API."""
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]