"""Rule-based (keyword) classification. No AI is used here."""
import re

KEYWORDS = {
    "Mechanical": ["motor", "overheat", "conveyor", "belt", "bearing", "gear", "noise", "vibrat", "leak", "pump", "jam"],
    "Electrical": ["wire", "wiring", "spark", "short circuit", "voltage", "power", "fuse", "breaker", "electric", "shock"],
    "Sensor": ["sensor", "probe", "reading", "detector", "calibrat", "thermocouple"],
}
HIGH = ["burning", "smoke", "fire", "spark", "shock", "explo", "overheat", "gas leak", "injur"]
MEDIUM = ["noise", "vibrat", "not responding", "not working", "stopped", "leak", "fault", "fail", "incorrect", "trip", "jam"]


def _count(text, words):
    return sum(1 for w in words if re.search(r"\b" + re.escape(w), text))


def classify(complaint):
    text = complaint.lower()
    scores = {name: _count(text, words) for name, words in KEYWORDS.items()}
    if scores["Sensor"]:  # a named sensor is the faulty part
        category = "Sensor"
    else:
        category = max(scores, key=scores.get)
        if scores[category] == 0:
            category = "Unknown"
    priority = "High" if _count(text, HIGH) else "Medium" if _count(text, MEDIUM) else "Low"
    return category, priority
