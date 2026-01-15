from django.utils.timezone import now
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, MinValueValidator, RegexValidator
from django.db import models
from . import Canal
from . import Categoria
from . import Playlist
from ..enumerations.visibilidade import Visibilidade
from . import BaseModel
from ..managers import VideoQuerySet
from ..validators.idioma import validate_idioma


class Video(BaseModel):
    video_id = models.CharField(max_length=11,
                                unique=True,
                                validators=[MinLengthValidator(11)],
                                help_text='Video ID',
                                verbose_name='Video ID')

    canal = models.ForeignKey(Canal, on_delete=models.CASCADE)
    categorias = models.ManyToManyField(Categoria, verbose_name='Categorias')
    playlist = models.ForeignKey(Playlist, on_delete=models.SET_NULL, null=True, blank=True)

    url = models.URLField(unique=True,
                          help_text='Link do video',
                          verbose_name='URL',
                          max_length=200)

    titulo = models.CharField(max_length=100,
                              help_text='Titulo',
                              verbose_name='Titulo')

    likes = models.PositiveIntegerField(default=0,
                                        help_text='Quantidade de likes',
                                        verbose_name='Likes')

    dislikes = models.PositiveIntegerField(default=0,
                                           help_text='Quantidade de dislikes',
                                           verbose_name='Dislikes')

    salvos = models.PositiveIntegerField(default=0,
                                         help_text='Quantidade de salvos',
                                         verbose_name='Salvos')

    downloads = models.PositiveIntegerField(default=0,
                                            help_text='Quantidade de downloads',
                                            verbose_name='Downloads')

    duracao = models.TimeField(auto_now=False,
                               auto_now_add=False,
                               verbose_name='Durção',
                               help_text='Duração do vídeo')

    comentarios = models.PositiveIntegerField(default=0,
                                              blank=True,
                                              help_text='Quantidade de comentários do vídeo',
                                              verbose_name='Comentários')

    qualidade_px = models.PositiveIntegerField(default=0,
                                               validators=[MinValueValidator(144)],
                                               verbose_name='Resolução',
                                               help_text='Resolução do vídeo em Pixels')

    palavras_chave = models.JSONField(default=list,
                                      help_text='Palavras Chave',
                                      verbose_name='Palavras Chave')

    descricao = models.TextField(help_text='Descrição',
                                 verbose_name='Descrição',
                                 blank = True,
                                 null = True)

    data_postagem = models.DateField(auto_now=False,
                                     auto_now_add=False,
                                     verbose_name='Data da Postagem',
                                     help_text='Data da Postagem')

    visibilidade = models.CharField(choices=Visibilidade,
                                    help_text='Visibilidade',
                                    max_length=11,
                                    verbose_name='Visibilidade')

    idioma = models.CharField(max_length=5,
                              validators=[
                                  MinLengthValidator(2),
                                  validate_idioma
                              ],
                              help_text='Idioma',
                              verbose_name='Idioma',
                              blank=True, null=True)

    objects = VideoQuerySet.as_manager()

    def __str__(self):
        return f"{self.titulo} - {self.canal}"

    def clean(self):
        super().clean()
        if self.data_postagem > now().date():
            raise ValidationError(
                {"data_postagem": "A data de postagem não pode estar no futuro."}
            )
        if self.idioma:
            # Normaliza o idioma no modelo "pt-BR"
            valor = self.idioma.strip().replace("_", "-")
            partes = valor.split("-")
            if len(partes) == 1:
                self.idioma = partes[0].lower()
            elif len(partes) == 2:
                idioma = partes[0].lower()
                pais = partes[1].upper()
                self.idioma = f"{idioma}-{pais}"

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)