#!/usr/bin/env python3
"""Build the 117×170 mm print HTML for the reviewed second 32-card wave."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "card" / "animal-cards-v2-first-16-half-label.html"
DATA = ROOT / "game" / "digital" / "data" / "animals.json"
OUTPUT = ROOT / "card" / "animal-cards-v2-second-32-half-label.html"

EXPECTED_IDS = (
    "owl",
    "pangolin",
    "dolphin",
    "komodo",
    "gorilla",
    "arctic_fox",
    "camel",
    "porcupine",
    "rhino_beetle",
    "meerkat",
    "poison_dart_frog",
    "great_white_shark",
    "rhinoceros",
    "mimic_octopus",
    "koala",
    "ostrich",
    "orca",
    "hippopotamus",
    "humpback_whale",
    "tiger",
    "muskox",
    "python",
    "electric_eel",
    "mantis_shrimp",
    "falcon",
    "impala",
    "brown_bear",
    "naked_mole_rat",
    "gibbon",
    "raccoon",
    "pelican",
    "raven",
)

CARD_FIELDS = ("id", "name", "en", "stats", "skillName", "skillDesc", "skillBonus")
ANIMALS_RE = re.compile(
    r"        const animals = \[\n.*?\n        \];",
    re.DOTALL,
)


def load_cards() -> list[dict[str, object]]:
    animals = {
        animal["id"]: animal
        for animal in json.loads(DATA.read_text(encoding="utf-8"))
    }
    missing = [animal_id for animal_id in EXPECTED_IDS if animal_id not in animals]
    if missing:
        raise ValueError(f"Canonical animal data is missing ids: {missing}")

    cards = []
    for animal_id in EXPECTED_IDS:
        animal = animals[animal_id]
        card = {field: animal[field] for field in CARD_FIELDS}
        card["en"] = str(card["en"]).upper()
        cards.append(card)
    return cards


def format_animals(cards: list[dict[str, object]]) -> str:
    lines = [
        "            "
        + json.dumps(card, ensure_ascii=False, separators=(", ", ": "))
        for card in cards
    ]
    return "        const animals = [\n" + ",\n".join(lines) + "\n        ];"


def main() -> None:
    html = SOURCE.read_text(encoding="utf-8")
    html = html.replace(
        "動物卡 V2 首批 16 張｜A4 二分標籤",
        "動物卡 V2 第二批 32 張｜A4 二分標籤",
    )
    html = html.replace(
        "動物卡 V2 首批 16 張｜8 頁 A4 橫式｜每頁 2 張｜卡面 117×170mm｜100% 實際大小",
        "動物卡 V2 第二批 32 張｜16 頁 A4 橫式｜每頁 2 張｜卡面 117×170mm｜100% 實際大小",
    )
    image_rule = """        .image-wrap img {
            width: 100%;
            height: 100%;
            display: block;
            filter: grayscale(1) contrast(1.08);
            object-fit: cover;
            object-position: center;
        }
"""
    image_rule_with_fit = image_rule + """
        .image-wrap img.fit-contain {
            object-fit: contain;
        }
"""
    if image_rule not in html:
        raise ValueError("Could not find the source image CSS rule")
    html = html.replace(image_rule, image_rule_with_fit, 1)

    image_alt_line = '            image.alt = `${animal.name}${animal.skillName}圖片`;'
    if image_alt_line not in html:
        raise ValueError("Could not find the source image setup")
    html = html.replace(
        image_alt_line,
        image_alt_line
        + '\n            image.classList.toggle("fit-contain", animal.id === "pelican");',
        1,
    )
    html, count = ANIMALS_RE.subn(format_animals(load_cards()), html, count=1)
    if count != 1:
        raise ValueError("Could not replace the source animals array exactly once")
    OUTPUT.write_text(html, encoding="utf-8")
    print(f"Wrote {len(EXPECTED_IDS)} cards to {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
