# Task 01: Inventory lab assets (simulated practice audit)

## Inputs
- `input/practice-data.csv`: supplied, 24 event records, 6 fields, unchanged
- `input/data-dictionary.csv`: supplied field descriptions

## Setup and steps
Python 3, standard library only. From this folder run `python run_tests.py`.
It validates the input, writes `output/asset_register.csv`, runs three tests, and writes `output/validation-results.csv` and `evidence/*.log`.

## Assumptions
- Each row is an event; an asset is a unique `asset` value.
- All six fields are required. `event_id` is unique, formatted `EVENT-0000`.
- Allowed severity (low, medium, high) and decision (allow, deny, review) come from the values in the supplied data; the dictionary does not define them.
- Rows that break a rule are reported and excluded, never corrected.

## Changes (original to output)
The 24 events are grouped into one row per asset, with services, event count, severity counts and source event IDs. An `owner` column is added.

## Limitations
- The supplied files contain no owner information, so every owner is "Not supplied". No owners were invented.
- Only assets appearing in events are listed; the register may not be a complete inventory.
- No IP, MAC, OS or location data is available. No scanning was done.
- `event_type` and `decision` are validated but not summarised.

## Test data
Files in `tests/` contain one added synthetic row each (IDs EVENT-9002 and EVENT-9003). They are not part of the register.
