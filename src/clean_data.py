# clean_data.py
"""
Clean and validate raw API data
"""

def clean_data(raw_data, config):
    cleaned = []

    expected_headers = config["data"]["expected_headers"]
    numeric_rules = config["data"]["numeric_rules"]

    for record in raw_data:

        #  Check required fields
        if not all(field in record for field in expected_headers):
            continue

        #  Apply numeric rules
        for field, rules in numeric_rules.items():
            try:
                value = record.get(field)

                if value is None:
                    record[field] = None
                    continue

                value = float(value)

                if rules["min"] is not None and value < rules["min"]:
                    continue

                if rules["max"] is not None and value > rules["max"]:
                    continue

                record[field] = value

            except (ValueError, TypeError):
                record[field] = None

        cleaned.append(record)

    if config["flags"]["verbose"]:
        print(f"Cleaned {len(cleaned)} records out of {len(raw_data)}")

    return cleaned
