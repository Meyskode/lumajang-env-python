villages = [
    {"name": "pasirian", "solar_panels": 45, "active": True},
    {"name": "tempeh", "solar_panels": 12, "active": False},
    {"name": "pronojiwo", "solar_panels": 60, "active": True}
]

for village in villages:
    if village["active"] == False:
        print(f"{village['name']} has {village['solar_panels']} solar panels which are not active")
    else:
        print(f"{village['name']} has {village['solar_panels']}")
