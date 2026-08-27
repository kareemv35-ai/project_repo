import csv 
import json 
import urllib.request 
from pathlib import Path 
def retrieve_data(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(request) as response: 
        return json.loads(response.read().decode('utf-8'))
def process_records(raw_json_file):
    features = raw_json_file.get("features", [])
    processed_rows = []
    
    for r in features:
        props = r.get("properties", {})
        geom = r.get("geometry", {}).get("coordinates", [None, None, None])
        row = {
            "event_id": r.get("id"),
            "magnitude": props.get("mag"),
            "place": props.get("place"),
            "time_epoch": props.get("time"),
            "longitude": geom[0] if len(geom) > 0 else None,
            "latitude": geom[1] if len(geom) > 1 else None,
            "depth": geom[2] if len(geom) > 2 else None,
        }
        processed_rows.append(row)
    return processed_rows
def clean_data(processed_rows):
    cleaned_rows = []
    for row in processed_rows:
        if row["longitude"] is None or row["latitude"] is None or row["magnitude"] is None:
            continue
        mag = row["magnitude"]
        depth = row["depth"] if row["depth"] is not None else 0.0
        
        if mag >= 6.0:
            risk_level = "Critical"
        elif mag >= 4.5 and depth < 50.0:
            risk_level = "High"
        elif mag >= 3.0:
            risk_level = "Medium"
        else:
            risk_level = "Low"
        clean_row = row.copy()
        clean_row["risk_level"] = risk_level
        cleaned_rows.append(clean_row)
    return cleaned_rows
def csv_file(rows, final_path, field_name):
    final_path.parent.mkdir(parents=True, exist_ok=True)
    with open(final_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=field_name)
        writer.writeheader()
        writer.writerows(rows)
def main():
    url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson"
    raw_data_path = Path("data/raw/usgs_earthquakes_raw.csv")
    cleaned_data_path = Path("data/processed/usgs_earthquakes_cleaned.csv")
    header_raw = ["event_id", "magnitude", "place", "time_epoch", "longitude", "latitude", "depth"]
    header_new = header_raw + ["risk_level"]
    raw_json_file = retrieve_data(url)
    processed_rows = process_records(raw_json_file)
    csv_file(processed_rows, raw_data_path, header_raw)    
    cleaned_rows = clean_data(processed_rows)
    csv_file(cleaned_rows, cleaned_data_path, header_new)

if __name__ == "__main__":
    main()