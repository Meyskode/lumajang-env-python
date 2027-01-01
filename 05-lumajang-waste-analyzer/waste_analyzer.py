waste_logs = [
    {"kecamatan": "Candipuro", "type": "organic", "kg": 34.5},
    {"kecamatan": "Lumajang", "type": "plastic", "kg": 22.0},
    {"kecamatan": "Pasirian", "type": "organic", "kg": 29.0},
    {"kecamatan": "Candipuro", "type": "plastic", "kg": 11.5},
    {"kecamatan": "Tempeh", "type": "ewaste", "kg": 3.8},
    {"kecamatan": "Lumajang", "type": "ewaste", "kg": 5.4},
]

def summarize_by_type(logs):
    total = {}
    for log in logs:
        category = log["type"]
        total[category] = total.get(category, 0) + log["kg"]
    return total

def summarize_by_kecamatan(logs):
    by_area = {}
    for log in logs:
        area = log["kecamatan"]
        by_area[area] = by_area.get(area, 0) + log["kg"]
    return by_area

type_summary = summarize_by_type(waste_logs)
area_summary = summarize_by_kecamatan(waste_logs)
grand_total = sum(type_summary.values())

print("Waste by category (kg):", type_summary)
print("Waste by kecamatan (kg):", area_summary)
print(f"Total combined waste: {grand_total:.1f} kg")
