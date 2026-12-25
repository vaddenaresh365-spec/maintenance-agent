"""Intelligent Maintenance Agent."""
import json
import os
import sqlite3
from pathlib import Path

from classifier import classify
from database import DB_FILE, save
from models import Complaint
from prompt import ask_ai

ROOT = Path(__file__).parent


def load_env():
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8-sig").splitlines():
            key, sep, value = line.partition("=")
            if sep and value.strip():
                os.environ.setdefault(key.strip(), value.strip())


def process(text):
    if os.getenv("ANTHROPIC_API_KEY"):
        try:
            return Complaint(text, *ask_ai(text)), "AI"
        except Exception as error:  # network, key or bad response
            print(f"AI unavailable ({error}). Using rules.")
    return Complaint(text, *classify(text)), "Rules"


def main():
    load_env()
    while True:
        try:
            text = input("\nEnter complaint (or 'exit'): ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if text.lower() == "exit":
            break
        if not text:
            print("Complaint cannot be empty.")
            continue
        item, method = process(text)
        print(json.dumps(item.to_dict(), indent=4))
        try:
            number = save(item, method, ROOT / DB_FILE)
            print(f"Saved successfully. ID: {number} (classified by: {method})")
        except sqlite3.Error as error:
            print(f"Database error: {error}")


if __name__ == "__main__":
    main()
