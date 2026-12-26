# Workforce Change Desk (work in progress)

A practice system for the kind of work an HR operations team does: reading requests to change a person's
location, cost centre or supervisor, checking them against written rules, applying only approved changes,
recording every step, reconciling headcount, and reporting.

**Status: Stage 0 to 3 (setup and data). Nothing here is Visa data. The company is fictional.**

## Data classes
See [docs/data_classes.md](docs/data_classes.md). OBSERVED, ASSUMED and SIMULATED data are kept apart.

## Quick start
```
python -m venv .venv
.venv/bin/pip install -r requirements.txt     # Windows: .venv\Scripts\pip
.venv/bin/python -m pytest -q                 # Windows: .venv\Scripts\python -m pytest -q
```

## Roadmap
- [x] Repository, settings, automatic tests
- [ ] Public data downloaded and profiled (OPM Federal Workforce Data)
- [ ] Synthetic company generator with planted problems
- [ ] Database, data controls, rule engine, audit log
- [ ] Case log and SLA, reconciler, orphan finder
- [ ] Review screen, dashboard, Excel report
- [ ] AI agents with evaluation
- [ ] Results table and demo video

## Limitations
See [docs/limitations.md](docs/limitations.md).
