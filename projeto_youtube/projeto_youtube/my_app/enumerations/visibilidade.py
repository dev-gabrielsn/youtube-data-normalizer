from django.db import models


class Visibilidade(models.TextChoices):
    PUBLICO = 'PUBLICO', 'Público'
    PRIVADO = 'PRIVADO', 'Privado'