import json
import csv

def extraction_agent():
    with open("system_inventory.json", "r") as f:
        system_data= = json.load(f)

    count_data = []
    with open("count_sheet.csv", "r") as f:
        reader + csv.DictReader(f)
        for row in reader:
            row["physical_count"] = int(row["physical_count"])
            row["movement"] = int(row["movement"])
            count_data.append(row)

    merged_items = []
    for s in system_data:
        match = next((c for c in count_data if c["item_id"] == s["item_id"]), None)
        if match:
            merged_items.append({
                "item_id": s["item_id"],
                "system_qty": s["system_qty"],
                "physical_count": match["physical_count"],
                "movement": match["movement"]
            })
        else:
            merged_items.append({
                "item_id": s["item_id"],
                "system_qty": s["system_qty"],
                "physical_count": None,
                "movement": None
            })
    return merged_items

def validation_agent(items):
    validated = []
    for item in items:
        physical = item["physical_count"]
        movement = item["movement"]
        system_qty = item["system_qty"]
        if physical is None or movement is None:
            expected = None
            mismatch = True
        else:
            expected = physical + movement
            mismatch = (expected != system_qty)
        validated.append({
            **item,
            "expected_qty": expected,
            "mismatch": mismatch
        })
    return validated

       