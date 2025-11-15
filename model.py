# meu_app/models.py
from django.db import models

class UploadImagem(models.Model):
    titulo = models.CharField(max_length=100)
    # 'upload_to' define um subdiretório dentro de MEDIA_ROOT
    imagem = models.ImageField(upload_to='uploads/')

    def __str__(self):
        return self.titulo