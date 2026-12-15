import requests

from django.shortcuts import render, redirect, get_object_or_404
from .models import Pokemon


def index(request):
    team = Pokemon.objects.all()

    return render(request, "team/index.html", {
        "team": team,
    })


def add_pokemon(request):
    if request.method == "POST":
        name = request.POST.get("name", "").lower().strip()

        if name:
            url = f"https://pokeapi.co/api/v2/pokemon/{name}/"
            response = requests.get(url)

            if response.status_code == 200:
                data = response.json()

                types = ", ".join(
                    item["type"]["name"]
                    for item in data["types"]
                )

                abilities = ", ".join(
                    item["ability"]["name"]
                    for item in data["abilities"]
                )

                Pokemon.objects.get_or_create(
                    name=data["name"],
                    defaults={
                        "pokemon_id": data["id"],
                        "image": data["sprites"]["front_default"] or "",
                        "types": types,
                        "height": data["height"],
                        "weight": data["weight"],
                        "abilities": abilities,
                    }
                )

    return redirect("index")


def delete_pokemon(request, pokemon_id):
    pokemon = get_object_or_404(Pokemon, id=pokemon_id)

    if request.method == "POST":
        pokemon.delete()

    return redirect("index")


def pokemon_detail(request, pokemon_id):
    pokemon = get_object_or_404(Pokemon, id=pokemon_id)

    return render(request, "team/detail.html", {
        "pokemon": pokemon,
    })
