# Simulated Sensor Monitor — Interface Definition (Task 01)

## 1. Overview & Workflow
This project defines the virtual sensor interfaces, engineering units, data schema, and validation rules for a simulated embedded sensor monitor.

**Original-to-Output Workflow:**
1. **Inputs:** `practice-data.csv` (24 baseline records across `voltage`, `current`, and `temperature` sensors) and `data-dictionary.csv` (field definitions).
2. **Processing (`validate_interface.py`):** Reads the unmodified input records, appends two clearly labeled synthetic test records (`SAMPLE-SYN-001` and `SAMPLE-SYN-002`), maps engineering units, and validates data types, ranges, and missing values without altering raw readings.
3. **Outputs:** 
   - `interface-spec.md`: Formal specification of fields, units, hardware limits, and missing-value policies.
   - `working-output.csv`: Full dataset with assigned units and per-row validation status.
   - `validation-template.csv`: Test execution log documenting expected vs. observed results.

## 2. Setup & How to Reproduce
**Prerequisites:** Python 3.x (uses only built-in `csv` and `datetime` libraries; no external packages required).

**Steps:**
1. Place `practice-data.csv` and `validate_interface.py` in the same local working directory.
2. Open a terminal in that directory and run:
   ```bash
   python validate_interface.py
   ```
3. Inspect the terminal output for the three key validation cases (`SAMPLE-0001`, `SAMPLE-SYN-001`, and `SAMPLE-SYN-002`) and open `working-output.csv` to view all 26 processed rows.

## 3. Input Assumptions
- **Units:** Standard DC embedded system units were assigned based on the sample value ranges (`6` to `92`): Volts (`V`) for `voltage`, Amperes (`A`) for `current`, and Degrees Celsius (`°C`) for `temperature`.
- **Operating Bounds:** Hardware limits are defined as `0.0–100.0 V`, `0.0–100.0 A`, and `-40.0–125.0 °C`.
- **Thresholds & Timing:** The `threshold` field represents an upper operational limit in the same unit as `value`. All timestamps are in ISO 8601 UTC format (`YYYY-MM-DDTHH:MM:SSZ`) at hourly intervals.
- **Data Integrity:** Missing or blank sensor readings are never replaced with `0` or interpolated; they remain empty and are explicitly flagged.

## 4. Limitations
- **Static Validation Only:** Validates schema, units, and physical sensor bounds, but does not enforce state-machine transitions (e.g., changing `status` from `open` to `pending` when `value > threshold`).
- **Simulated Inputs:** Synthetic edge cases are injected via script rather than live hardware interrupts, so ADC noise, clock drift, and bus latency are not modeled.
