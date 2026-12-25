# Intelligent Maintenance Agent
Classifies maintenance complaints, assigns priority, prints JSON and stores it in SQLite.
Needs Python 3.9+. No extra packages.

    python main.py                  # run
    python view_records.py          # see saved records
    python -m unittest discover -v  # test

AI mode: copy `.env.example` to `.env` and add a Claude API key. Without a key, keyword rules are used.
See `documentation/technical.md`.
