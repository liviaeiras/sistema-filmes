from django.urls import path
from . import views

urlpatterns = [
    path('filmes/', views.listar_filmes),
    path('filmes/assistidos/', views.filmes_assistidos),
]