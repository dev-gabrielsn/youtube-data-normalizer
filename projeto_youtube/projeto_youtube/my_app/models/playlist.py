from django.core.validators import MinLengthValidator
from django.db import models


class Playlist(models.Model):
    playlist_id = models.CharField(max_length=11,
                                   unique=True,
                                   validators=[MinLengthValidator(11)],
                                   verbose_name='Playlist ID',
                                   help_text='Insira o ID do Playlist')

    nome = models.CharField(max_length=255,
                            verbose_name='Nome do Playlist',
                            help_text='Insira o nome do Playlist')

    def __str__(self):
        return f"{self.playlist_id} - {self.playlist_nome}"

    def clean(self):
        self.nome = self.nome.strip().lower()