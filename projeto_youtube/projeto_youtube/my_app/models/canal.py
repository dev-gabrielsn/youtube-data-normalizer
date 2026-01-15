from django.db import models
from django.core.validators import MinLengthValidator




class Canal(models.Model):
    canal_id = models.CharField(unique=True,
                                help_text='Canal ID',
                                verbose_name='Canal ID',
                                max_length=12,
                                validators=[MinLengthValidator(12)])

    canal_nome = models.CharField(max_length=100,
                                  help_text='Nome do Canal',
                                  verbose_name='Nome do Canal')

    canal_inscritos = models.PositiveIntegerField(default=0,
                                                  help_text='Canal Inscritos',
                                                  verbose_name='Canal Inscritos')

    def __str__(self):
        return self.canal_nome