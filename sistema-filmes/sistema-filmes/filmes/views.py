from django.shortcuts import render

from django.http import JsonResponse
from .models import Filme

def listar_filmes(request):
    filmes = Filme.objects.all().values()
    return JsonResponse(list(filmes), safe=False)

def filmes_assistidos(request):
    filmes = Filme.objects.filter(status='ASSISTIDO').values()
    return JsonResponse(list(filmes), safe=False)
