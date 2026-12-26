# Workforce Change Desk

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Tests](https://img.shields.io/badge/tests-pytest-green)
![Data](https://img.shields.io/badge/data-UK%20Open%20Government%20Licence-orange)
![AI](https://img.shields.io/badge/AI-local%20LLM%20Ollama-purple)
![Status](https://img.shields.io/badge/status-version%201-lightgrey)
![GitHub Actions](https://img.shields.io/badge/topic-github--actions-lightgrey)
![LLM](https://img.shields.io/badge/topic-llm-purple)
![Ollama](https://img.shields.io/badge/topic-ollama-purple)
![Human in the loop](https://img.shields.io/badge/topic-human--in--the--loop-purple)
![Data quality](https://img.shields.io/badge/topic-data--quality-orange)
![Data validation](https://img.shields.io/badge/topic-data--validation-orange)
![Data cleaning](https://img.shields.io/badge/topic-data--cleaning-orange)
![Audit log](https://img.shields.io/badge/topic-audit--log-red)
![Workforce data](https://img.shields.io/badge/topic-workforce--data-teal)
![HR analytics](https://img.shields.io/badge/topic-hr--analytics-teal)
![Open data](https://img.shields.io/badge/topic-open--data-yellow)

[Watch the 2-minute demo](https://youtu.be/rc41IcaQJK0) (captions only, no sound)

A practice project on checking and controlling changes to posts and managers.

**This is not Visa data.** It uses public UK government data and has no
connection to any employer.

## Data
Ministry of Defence organogram, National Armaments Director Group,
30 June and 30 September 2026:
[dataset on data.gov.uk](https://www.data.gov.uk/dataset/17a8d7f3-2c30-4e09-92f8-6a59911a607d/mod-organogram-of-staff-roles-salaries-national-armaments-director-group-nadg).
Contains public sector information licensed under the Open Government Licence v3.0.

Raw files are not stored here. Names, phone numbers and emails are removed
before analysis.

## What version 1 does
- Cleans the data and compares June with September
- Checks for broken records
- Matches manager changes to approved requests (simulated)
- Approves, rejects or blocks a change and writes an audit log
- Reads a change message with a local AI model (off by default)

## Results
- Senior posts: 307 in June, 312 in September. 73 have a different manager post.
- 270 posts showed a new unit name, which looks mostly like labelling.
- Planted errors: rules caught 20 of 25 and missed all 5 wrong managers.
- AI reader on 15 simulated messages: 12 correct, 1 wrong, 2 passed to a person.

Details: [findings](docs/findings.md) and [limitations](docs/limitations.md)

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
.\.venv\Scripts\python -m pytest -q
```

For the AI test, install Ollama, run `ollama pull qwen2.5:3b`, then
`.\.venv\Scripts\python scripts\evaluate_reader.py`.

AI assistance: [disclosure](docs/ai_use_disclosure.md)
