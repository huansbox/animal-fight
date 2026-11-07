#!/usr/bin/env python3
"""Build the reviewed V2.0 prompt JSONL for the second 32 print cards."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "card" / "img-prompt" / "animal-print-v2-second-32.md"
OUTPUT = ROOT / "card" / "img-prompt" / "animal-print-v2-second-32.jsonl"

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

COMMON_RE = re.compile(
    r"^## 共用 V2\.0 規格.*?^```text\n(?P<prompt>.*?)\n```",
    re.MULTILINE | re.DOTALL,
)
ENTRY_RE = re.compile(
    r"^#{2,4}\s+\d+\.\s+.*?（(?P<id>[a-z0-9_]+)）.*?\n"
    r"(?P<section>.*?)"
    r"(?=^#{2,4}\s+\d+\.|^## [ABC]：|^## Prompt 審核|\Z)",
    re.MULTILINE | re.DOTALL,
)
CODE_RE = re.compile(r"```text\n(?P<prompt>.*?)\n```", re.DOTALL)


def extract_prompts(markdown: str) -> dict[str, str]:
    common_match = COMMON_RE.search(markdown)
    if not common_match:
        raise ValueError("找不到共用 V2.0 Prompt 區塊")
    common = common_match.group("prompt").strip()

    prompts: dict[str, str] = {}
    for entry in ENTRY_RE.finditer(markdown):
        animal_id = entry.group("id")
        code_match = CODE_RE.search(entry.group("section"))
        if not code_match:
            raise ValueError(f"{animal_id} 找不到個別 Prompt code block")
        if animal_id in prompts:
            raise ValueError(f"重複 id：{animal_id}")
        individual = code_match.group("prompt").strip()
        prompts[animal_id] = f"{common}\n\n{individual}"
    return prompts


def validate(prompts: dict[str, str]) -> None:
    actual_ids = tuple(prompts)
    if actual_ids != EXPECTED_IDS:
        missing = sorted(set(EXPECTED_IDS) - set(actual_ids))
        extra = sorted(set(actual_ids) - set(EXPECTED_IDS))
        raise ValueError(
            f"Prompt id／順序不符；missing={missing}, extra={extra}, actual={actual_ids}"
        )

    for animal_id, prompt in prompts.items():
        if "Subject/action:" not in prompt or "Avoid:" not in prompt:
            raise ValueError(f"{animal_id} 缺少 Subject/action 或 Avoid")
        forbidden = ("coloring book style", "--ar", "--v ")
        found = [term for term in forbidden if term in prompt]
        if found:
            raise ValueError(f"{animal_id} 含舊 Prompt 詞彙：{found}")


def main() -> None:
    markdown = SOURCE.read_text(encoding="utf-8")
    prompts = extract_prompts(markdown)
    validate(prompts)
    lines = [
        json.dumps({"id": animal_id, "prompt": prompts[animal_id]}, ensure_ascii=False)
        for animal_id in EXPECTED_IDS
    ]
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {len(lines)} prompts to {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
