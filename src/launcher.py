from fetch_data import fetch_data
from clean_data import clean_data
from pathlib import Path
import json

def run_pipeline(config):
    if config["flags"]["verbose"]:
        print("Pipeline started.")

    raw_data = fetch_data(config)

    if config["flags"]["verbose"]:
        print("Data fetched successfully.")

    cleaned_data = clean_data(raw_data, config)

    if config["flags"]["verbose"]:
        print("Data cleaned and validated.")

    output_dir = config["paths"]["output_dir"]
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "cleaned_data.json"

    if not config["flags"]["dry_run"]:
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(cleaned_data, f, indent=4)

        if config["flags"]["verbose"]:
            print(f"Cleaned data saved to {output_file}")

    else:
        if config["flags"]["verbose"]:
            print("Dry run enabled — no file saved.")

    if config["flags"]["verbose"]:
        print("Pipeline completed.")
