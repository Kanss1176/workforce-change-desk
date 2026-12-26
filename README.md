# Workforce Change Desk

A practice project on workforce data operations: checking and controlling
changes to positions, managers, units and office locations.

**This is not Visa data.** It uses public UK government data and has no
connection to any employer.

## Data
Ministry of Defence organogram, National Armaments Director Group,
30 June and 30 September 2026:
[dataset on data.gov.uk](https://www.data.gov.uk/dataset/17a8d7f3-2c30-4e09-92f8-6a59911a607d/mod-organogram-of-staff-roles-salaries-national-armaments-director-group-nadg).
Contains public sector information licensed under the Open Government Licence v3.0.

Raw files are not stored in this repository. Names, phone numbers and emails
are removed before analysis.

## First results
- Senior posts: 307 in June, 312 in September.
- Manager post changed for 73 posts and office region for 9.
- 270 posts showed a new unit name. This looks like a labelling change,
  not 270 moves.

Details and limits: [docs/findings.md](docs/findings.md)

## Run it (Windows)
Download the four CSV files into `data/raw`, then:

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python scripts\clean_data.py
.\.venv\Scripts\python scripts\compare_data.py
.\.venv\Scripts\python scripts\check_data.py
.\.venv\Scripts\python scripts\plant_errors.py
.\.venv\Scripts\python scripts\test_requests.py
```

## What version 1 does
- Cleans the data and removes personal details
- Compares June with September
- Checks for broken records
- Matches manager changes to approved requests (simulated)

## Possible next steps
- Approval step and audit log
- AI request reader

AI assistance: [docs/ai_use_disclosure.md](docs/ai_use_disclosure.md)
## What version 1 does
- Cleans the data and removes personal details
- Compares June with September
- Checks for broken records
- Matches manager changes to approved requests (simulated)
- Approves, rejects or blocks a change and writes an audit log
- Reads a change message with a local AI model (off by default)

## AI reader result
On 15 simulated messages: 12 correct, 1 wrong suggestion, 2 valid requests
passed to a person. Details: [docs/findings.md](docs/findings.md)

To repeat it, install Ollama, run `ollama pull qwen2.5:3b`, then
`.\.venv\Scripts\python scripts\evaluate_reader.py`.

AI assistance: [docs/ai_use_disclosure.md](docs/ai_use_disclosure.md)
[Watch the 2-minute demo](https://youtu.be/rc41IcaQJK0) (captions only, no sound)