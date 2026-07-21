# Lesson 10 code
import random

adjectives = [
    "dark",
    "brightly lit",
    "dank",
    "dry",
    "humid",
    "spooky",
    "massive",
    "huge",
    "spacious",
    "eerie",
]

adjectives_2 = ["grungy", "pleasant", "warm", "cold", "hot", "evil feeling"]

types = [
    "cavern",
    "gatehouse",
    "storeroom",
    "greathall",
    "kitchen",
    "solarium",
    "chapel",
    "crypt",
    "catacomb",
    "armory",
]

features = [
    "treasure chest",
    "skeleton of an adventurer",
    "glowing orb",
    "strange mist",
    "sunken grave",
    "crumbling statue",
    "tree covered in white flowers",
]


def create_room():
    room_type = random.choice(types)
    adj_1 = random.choice(adjectives)
    adj_2 = random.choice(adjectives_2)
    feature = random.choice(features)
    description = f"""you find yourself in a {adj_1}, {adj_2} {room_type}.  
In the room you can see a {feature}"""
    return description






