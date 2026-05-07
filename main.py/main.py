import json
import csv

def extraction_agent():
    with open("system_inventory.json", "r") as f:
        system_data = json.load(f)

    count_data = []
    with open("count_sheet.csv", "r") as f:
        reader = csv.DictReader(f)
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

def drafting_agent(validated_items):
    notes = []
    for item in validated_items:
        if item["mismatch"]:
            note = (
            f"Item {item['item_id']} mismatch:\n"
            f"  System Quantity: {item['system_qty']}\n"
            f"  Physical Count: {item['physical_count']}\n"
            f"  Movement: {item['movement']}\n"
            f"  Expected: {item['expected_qty']}\n"
             )
            notes.append(note)
    return notes


def run_pipeline():
    items = extraction_agent()
    print("=== Extracted Items ===")
    for i in items:
        print(i)
    print()
    
    validated = validation_agent(items)
    print("=== Validated Items ===")
    for v in validated:
        print(v)
    print()

    notes = drafting_agent(validated)
    print("=== Audit Exception Notes ===")
    if not notes:
        print("No mismatches detected.")
    else:
        for n in notes:
            print(n)
            print("=" *40)

if __name__ == "__main__":
    run_pipeline()
    
