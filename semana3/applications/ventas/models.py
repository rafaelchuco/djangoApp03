from django.db import models

# Create your models here.
class Direccion(models.Model):
    calle = models.CharField(max_length=100)    
    numero = models.CharField(max_length=100)
    comuna = models.CharField(max_length=100)
    ciudad = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.calle} {self.numero}, {self.comuna}, {self.ciudad}"
