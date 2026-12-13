import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MEMORY_PATH = BASE_DIR / "memory.json"


def load_memory():
    """Load persistent user facts from disk; return an empty profile if absent."""
    if not MEMORY_PATH.exists():
        return {}
    try:
        with MEMORY_PATH.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, dict) else {}
    except (json.JSONDecodeError, OSError):
        return {}


def save_memory(memory):
    """Write the current memory dictionary to disk."""
    with MEMORY_PATH.open("w", encoding="utf-8") as file:
        json.dump(memory, file, ensure_ascii=False, indent=2)


def clear_memory():
    """Delete all saved user facts."""
    save_memory({})


def merge_memories(memory, new_facts):
    """Merge newly extracted facts without discarding earlier list-like facts."""
    merged = dict(memory)
    multi_value_keys = {"interests", "learning", "languages", "skills", "goals"}

    for key, value in new_facts.items():
        if key not in multi_value_keys or key not in merged:
            merged[key] = value
            continue

        existing_values = merged[key] if isinstance(merged[key], list) else [merged[key]]
        new_values = value if isinstance(value, list) else [value]
        merged[key] = list(dict.fromkeys(existing_values + new_values))

    return merged


def extract_memories(text):
    """
    Extract common profile facts explicitly stated in the user's message.
    """
    facts = {}
    value_end = r"(?=\s+(?:and|but)\s+(?:i|my|enjoy|like|love|am|want|speak)\b|[,!?;.]|$)"

    # Generic "my X is Y" statements support profile fields beyond a fixed list.
    for match in re.finditer(
        rf"\bmy\s+([A-Za-z][A-Za-z _'-]{{0,30}}?)\s+is\s+([^,.!?;]+?){value_end}",
        text,
        flags=re.IGNORECASE,
    ):
        key = re.sub(r"\W+", "_", match.group(1).strip().lower()).strip("_")
        value = match.group(2).strip()
        if key and value:
            facts[key] = value.title() if key == "name" else value

    patterns = {
        "age": r"\bi am\s+(\d{1,3})\s+years? old\b",
        "location": rf"\bi (?:live|reside) in\s+(.+?){value_end}|\bi am from\s+(.+?){value_end}|\bi am based in\s+(.+?){value_end}",
        "profession": rf"\bi am an?\s+(.+?){value_end}|\bi work as an?\s+(.+?){value_end}|\bmy profession is\s+(.+?){value_end}",
        "learning": rf"\bi am (?:learning|studying)\s+(.+?){value_end}",
        "interests": rf"\bi (?:am interested in|like|love|enjoy|am passionate about)\s+(.+?){value_end}|\band (?:like|love|enjoy)\s+(.+?){value_end}|\bmy hobbies are\s+(.+?){value_end}|\bmy hobby is\s+(.+?){value_end}",
        "preferences": rf"\bi prefer\s+(.+?){value_end}",
        "languages": rf"\bi speak\s+(.+?){value_end}",
        "skills": rf"\bi (?:know|work with)\s+(.+?){value_end}",
        "goals": rf"\bi want to\s+(.+?){value_end}|\bmy goal is to\s+(.+?){value_end}",
        "education": rf"\bi studied\s+(.+?){value_end}",
    }
    for key, pattern in patterns.items():
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            value = next((group for group in match.groups() if group), "").strip()
            if value and not (
                key == "profession"
                and re.match(r"^(learning|studying|interested in)\b", value, re.I)
            ):
                facts[key] = value

    return facts
