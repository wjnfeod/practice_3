from django.db import models


class Pokemon(models.Model):
    name = models.CharField(max_length=100, unique=True)
    pokemon_id = models.IntegerField()
    image = models.URLField()
    types = models.CharField(max_length=200)
    height = models.IntegerField()
    weight = models.IntegerField()
    abilities = models.TextField()

    def __str__(self):
        return self.name
