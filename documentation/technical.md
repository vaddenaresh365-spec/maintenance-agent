# Technical notes
Flow: input (main.py) -> AI (prompt.py) or rules (classifier.py) -> validation (models.py) -> SQLite (database.py).

## Assumptions
- One English complaint per entry, describing one problem.
- A named sensor makes the category Sensor. Motor overheating is treated as Mechanical.

## Limitations
- Keyword rules do not understand negation ("no smoke") or spelling mistakes.
- AI mode sends complaint text to an external API and may vary between runs.

## Future improvements
Web interface, status tracking, notifications, multiple languages.

## Sample
Input: The motor is overheating and producing a burning smell.
Output: {"complaint": "...", "category": "Mechanical", "priority": "High"}
