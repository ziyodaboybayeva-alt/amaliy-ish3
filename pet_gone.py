def pet_gone(stolen_items, pet_name):
    formatted = pet_name.capitalize()
    if pet_name in stolen_items:
        return f"{formatted} is gone..."
    return f"{formatted} is here!"



items1 = {"tv": 30, "timmy": 20, "stereo": 50}
print(pet_gone(items1, "timmy"))   

items2 = {"tv": 30, "stereo": 50}
print(pet_gone(items2, "timmy"))   

items3 = {}
print(pet_gone(items3, "timmy"))   




