from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("add/", views.add_pokemon, name="add_pokemon"),
    path("delete/<int:pokemon_id>/", views.delete_pokemon, name="delete_pokemon"),
    path("pokemon/<int:pokemon_id>/", views.pokemon_detail, name="pokemon_detail"),
]
