

# Create your models here.

from django.db import models

class Pelicula(models.Model):
    titulo = models.CharField(max_length=150)
    imagen = models.ImageField(upload_to='peliculas/')

    def __str__(self):
        return self.titulo