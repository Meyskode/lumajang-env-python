rivers = {
    "bondoyudo": 120,
    "mujur": 250,
    "rejali": 95
}

for river, levels in rivers.items():
    if levels > 200:
        print(f"FLOOD ALERT IN {river} ({levels}cm)")
    else:
        print(f"Water level in {river} normal ({levels}cm)")
