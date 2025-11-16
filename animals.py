import random

ANIMALS=[
    {"name":"Cat","sound":"Meow"},
    {"name":"Cow","sound":"Mo"},
    {"name":"Dog","sound":"Haw-Haw"},
    {"name":"Bird","sound":"Chich"}
]

def random_animal():
    return random.choice(ANIMALS)


def get_sound(animal):
    return animal["sound"]

def get_name(animal):
    return animal["name"]


