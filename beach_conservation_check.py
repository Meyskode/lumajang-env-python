beaches = [
    {"name": "watu pecak", "turtles": 35, "clean": True},
    {"name": "bambang", "turtles": 8, "clean": False}
]

for beach in beaches:
    if beach["clean"] == False:
        print(f"{beach['name']} needs a beach cleanup")
    else:
        print(f"{beach['name']} has {beach['turtles']} turtles!")
