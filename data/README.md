# Data folder

The CSV files in `raw` and `processed` are not stored in GitHub (see `.gitignore`).

1. Download the four files from data.gov.uk (link in the main README) into `data/raw`.
2. Run `scripts/clean_data.py` to create copies in `data/processed` without
   names, phone numbers or emails.
3. Run `scripts/compare_data.py` to compare June with September.
