# Virtual Sensor Interface Specification
**Project:** Simulated Sensor Monitor (Task 01)  
**Supported Formats:** CSV (`practice-data.csv`), JSON (`mock-input.json`)

## 1. Data Schema & Field Rules

| Field Name | Data Type | Format / Unit | Constraints & Rules | Missing Value Policy |
| :--- | :--- | :--- | :--- | :--- |
| `sample_id` | String | `SAMPLE-XXXX` | Required, unique text identifier (preserve leading zeros). | Reject record (`ERR_MISSING_ID`). |
| `timestamp` | String | ISO 8601 UTC (`YYYY-MM-DDTHH:MM:SSZ`) | Required, valid chronological UTC timestamp. | Reject record (`ERR_INVALID_TIME`). |
| `sensor` | String (Enum) | Lowercase text | Must be one of: `voltage`, `current`, `temperature`. | Reject record (`ERR_UNKNOWN_SENSOR`). |
| `value` | Float / Int | Sensor-dependent (see Section 2) | Must be numeric and within valid hardware operating range. | **Do not replace.** Preserve blank/null and flag `ERR_MISSING_VALUE`. |
| `threshold` | Float / Int | Matches `value` unit | Must be numeric and within the sensor's valid operating range. | Flag `ERR_MISSING_THRESHOLD`. |
| `status` | String (Enum) | Lowercase text | Must be one of: `open`, `pending`, `closed`. | Flag `ERR_INVALID_STATUS`. |

## 2. Virtual Sensor Units & Operating Limits
Based on the sample readings (`6` to `92`) in `practice-data.csv`, the virtual hardware interfaces are defined as follows:

| Sensor ID | Physical Quantity | Unit | Symbol | Valid Hardware Range | Threshold Meaning |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `voltage` | DC Bus Voltage | Volts | `V` | `0.0 V` to `100.0 V` | Upper warning/trip limit (`V`) |
| `current` | Load Current | Amperes | `A` | `0.0 A` to `100.0 A` | Upper overcurrent limit (`A`) |
| `temperature` | Board Temperature | Degrees Celsius | `°C` | `-40.0 °C` to `125.0 °C` | Upper thermal limit (`°C`) |

## 3. Operational State Definitions (`status`)
* `open`: Sensor channel is active and monitoring normally.
* `pending`: Reading has crossed or approached a condition requiring review/acknowledgment.
* `closed`: Monitoring cycle or alert ticket for that sample is closed.
