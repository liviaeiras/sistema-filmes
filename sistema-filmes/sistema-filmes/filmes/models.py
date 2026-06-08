from django.db import models

from django.db import models

class Filme(models.Model):

    GENERO_CHOICES = [
        ('ACAO', 'Ação'),
        ('COMEDIA', 'Comédia'),
        ('DRAMA', 'Drama'),
        ('TERROR', 'Terror'),
        ('FICCAO', 'Ficção Científica'),
        ('ANIMACAO', 'Animação'),
        ('DOCUMENTARIO', 'Documentário'),
    ]

    STATUS_CHOICES = [
        ('ASSISTIDO', 'Assistido'),
        ('QUERO_VER', 'Quero Ver'),
        ('ASSISTINDO', 'Assistindo'),
    ]

    titulo = models.CharField(max_length=200)
    sinopse = models.TextField(blank=True)
    genero = models.CharField(max_length=20, choices=GENERO_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='QUERO_VER')
    avaliacao = models.FloatField(default=0.0)
    ano_lancamento = models.IntegerField()

    def __str__(self):
        return self.titulo
