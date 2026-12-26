# Workforce Change Desk (work in progress)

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
```

## Progress
- [x] Repository, settings and automatic tests
- [x] Data downloaded, profiled and cleaned
- [x] First June to September comparison
- [x] Written rules for checking changes
- [x] Test requests and labelled planted errors
- [ ] Approval step and audit log
- [ ] AI request reader and agents, with evaluation
- [ ] Report and demo video

AI assistance: [docs/ai_use_disclosure.md](docs/ai_use_disclosure.md)