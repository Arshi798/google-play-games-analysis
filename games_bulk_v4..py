import json

index_name = "games_v2"  

with open("games_cleaned.json", "r", encoding="utf-8") as f:
    data = json.load(f)

with open("games_bulk_v2.ndjson", "w", encoding="utf-8") as f:
    for doc in data:
        f.write(json.dumps({"index": {"_index": index_name}}) + "\n")
        f.write(json.dumps(doc, ensure_ascii=False) + "\n")

print("فایل games_bulk_v2.ndjson ساخته شد.")
