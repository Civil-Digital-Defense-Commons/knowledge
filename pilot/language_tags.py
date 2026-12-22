"""RFC 5646 tag validation against the bundled IANA registry."""
import re
from collections import defaultdict
from pathlib import Path

REGISTRY = Path(__file__).parent / "reference/language-subtag-registry.txt"
entries = defaultdict(dict)
ranges = defaultdict(list)
for block in REGISTRY.read_text(encoding="utf-8").lower().split("%%")[1:]:
    fields = dict(line.split(": ", 1) for line in block.splitlines()
                  if ": " in line and not line.startswith(" "))
    kind = fields["type"]
    key = fields.get("subtag") or fields["tag"]
    if ".." in key:
        ranges[kind].append(key.split(".."))
    else:
        entries[kind][key] = fields.get("prefix")

TAG = re.compile(
    r"(?P<language>[a-z]{2,8})(?P<extlang>(?:-[a-z]{3}){0,3})"
    r"(?:-(?P<script>[a-z]{4}))?(?:-(?P<region>[a-z]{2}|[0-9]{3}))?"
    r"(?P<variant>(?:-(?:[a-z0-9]{5,8}|[0-9][a-z0-9]{3}))*)"
    r"(?P<extension>(?:-[0-9a-wy-z](?:-[a-z0-9]{2,8})+)*)"
    r"(?:-x(?:-[a-z0-9]{1,8})+)?"
)


def registered(kind, value):
    return value in entries[kind] or any(
        len(value) == len(low) and low <= value <= high
        for low, high in ranges[kind]
    )


def valid_tag(value):
    if not isinstance(value, str) or not value.isascii():
        return False
    value = value.lower()
    if value in entries["grandfathered"] or value in entries["redundant"]:
        return True
    if value.startswith("x-"):
        return bool(re.fullmatch(r"x(?:-[a-z0-9]{1,8})+", value))
    match = TAG.fullmatch(value)
    if not match:
        return False
    for kind in ("language", "script", "region"):
        part = match[kind]
        if part and not registered(kind, part):
            return False
    extlangs = match["extlang"].split("-")[1:]
    if extlangs and (len(extlangs) != 1 or
                     entries["extlang"].get(extlangs[0]) != match["language"]):
        return False
    variants = match["variant"].split("-")[1:]
    if len(variants) != len(set(variants)) or any(
        not registered("variant", part) for part in variants
    ):
        return False
    # Registered BCP 47 extension singletons (RFC 6067 and RFC 6497).
    singletons = [p for p in match["extension"].split("-") if len(p) == 1]
    return len(singletons) == len(set(singletons)) and set(singletons) <= {"t", "u"}
