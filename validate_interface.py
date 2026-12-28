import csv
from datetime import datetime

SENSOR_SPECS = {
    "voltage": {"unit": "V", "min": 0.0, "max": 100.0},
    "current": {"unit": "A", "min": 0.0, "max": 100.0},
    "temperature": {"unit": "°C", "min": -40.0, "max": 125.0},
}
VALID_STATUSES = {"open", "pending", "closed"}

def validate_row(row):
    errors = []
    if not row.get("sample_id", "").strip():
        errors.append("ERR_MISSING_ID")
    try:
        datetime.strptime(row["timestamp"], "%Y-%m-%dT%H:%M:%SZ")
    except (ValueError, KeyError):
        errors.append("ERR_INVALID_TIME")
    sensor = row.get("sensor", "").strip()
    if sensor not in SENSOR_SPECS:
        errors.append("ERR_UNKNOWN_SENSOR")
    raw_val = row.get("value", "").strip()
    if raw_val == "":
        errors.append("ERR_MISSING_VALUE")
    else:
        try:
            val = float(raw_val)
            if sensor in SENSOR_SPECS:
                bounds = SENSOR_SPECS[sensor]
                if not (bounds["min"] <= val <= bounds["max"]):
                    errors.append(f"ERR_OUT_OF_RANGE ({val} {bounds['unit']})")
        except ValueError:
            errors.append("ERR_NON_NUMERIC_VALUE")
    raw_thresh = row.get("threshold", "").strip()
    if raw_thresh == "":
        errors.append("ERR_MISSING_THRESHOLD")
    else:
        try:
            float(raw_thresh)
        except ValueError:
            errors.append("ERR_NON_NUMERIC_THRESHOLD")
    if row.get("status", "").strip() not in VALID_STATUSES:
        errors.append("ERR_INVALID_STATUS")

    unit = SENSOR_SPECS[sensor]["unit"] if sensor in SENSOR_SPECS else "N/A"
    result = "PASS" if not errors else "FAIL: " + "; ".join(errors)
    return unit, result

with open("practice-data.csv", mode="r", newline="", encoding="utf-8") as infile:
    records = list(csv.DictReader(infile))

synthetic_cases = [
    {
        "sample_id": "SAMPLE-SYN-001",
        "timestamp": "2026-01-02T08:00:00Z",
        "sensor": "voltage",
        "value": "",
        "threshold": "50",
        "status": "open"
    },
    {
        "sample_id": "SAMPLE-SYN-002",
        "timestamp": "2026-01-02T09:00:00Z",
        "sensor": "temperature",
        "value": "250",
        "threshold": "55",
        "status": "pending"
    }
]

all_records = records + synthetic_cases
fieldnames = ["sample_id", "timestamp", "sensor", "value", "unit", "threshold", "status", "validation_result"]

with open("working-output.csv", mode="w", newline="", encoding="utf-8") as outfile:
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()
    for r in all_records:
        unit, res = validate_row(r)
        r_out = dict(r)
        r_out["unit"] = unit
        r_out["validation_result"] = res
        writer.writerow(r_out)
        if r["sample_id"] in {"SAMPLE-0001", "SAMPLE-SYN-001", "SAMPLE-SYN-002"}:
            print(f"{r['sample_id']} | sensor={r['sensor']} | value='{r['value']}' -> {res}")
