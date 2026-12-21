#!/usr/bin/env python3
"""Append newly curated daily-radar GitHub repos to awesome-cn-creator-skills.

Pure Python 3 standard library. Idempotent via catalog.json keys.
Commits & pushes to origin/main only when at least one new item is inserted.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

CST = dt.timezone(dt.timedelta(hours=8))
REPO_DIR = Path(__file__).resolve().parent.parent
README_PATH = REPO_DIR / "README.md"
CATALOG_PATH = REPO_DIR / "catalog.json"
VALID_CATEGORIES = ("media", "feishu", "video", "agent")


def today_cst() -> str:
    return dt.datetime.now(CST).date().isoformat()


def load_catalog() -> dict[str, Any]:
    if not CATALOG_PATH.exists():
        return {"schema_version": 1, "updated_at": today_cst(), "items": []}
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def normalize_item(raw: dict[str, Any], date_str: str) -> dict[str, str] | None:
    full_name = str(raw.get("full_name") or "").strip().strip("/")
    url = str(raw.get("url") or "").strip()
    desc = str(raw.get("description_zh") or "").strip().replace("\n", " ")
    cat = str(raw.get("category") or "agent").strip()
    lic = str(raw.get("license") or "").strip()
    if not full_name or not url or not desc:
        return None
    if cat not in VALID_CATEGORIES:
        cat = "agent"
    suffix_parts = []
    if lic and lic.upper() not in ("NOASSERTION", "NONE"):
        suffix_parts.append(lic)
    if suffix_parts:
        line = f"- [{full_name}]({url}) — {desc}（{' / '.join(suffix_parts)}）"
    else:
        line = f"- [{full_name}]({url}) — {desc}"
    return {
        "key": f"gh:{full_name}",
        "name": full_name,
        "url": url,
        "category": cat,
        "added_date": date_str,
        "line": line,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Append daily picks to awesome-cn-creator-skills")
    parser.add_argument("--items-json", required=True, help="JSON array string or path to a JSON file")
    parser.add_argument("--date", default=None, help="Override YYYY-MM-DD")
    parser.add_argument("--no-push", action="store_true", help="Do not git commit/push")
    args = parser.parse_args()

    raw_arg = args.items_json.strip()
    if raw_arg.startswith("["):
        raw_items = json.loads(raw_arg)
    else:
        raw_items = json.loads(Path(raw_arg).read_text(encoding="utf-8"))
    if not isinstance(raw_items, list):
        raise SystemExit("items-json must be a JSON array")

    date_str = args.date or today_cst()
    catalog = load_catalog()
    existing_keys = {str(x.get("key") or "") for x in catalog.get("items", [])}
    readme = README_PATH.read_text(encoding="utf-8")

    added: list[dict[str, str]] = []
    for raw in raw_items:
        if not isinstance(raw, dict):
            continue
        item = normalize_item(raw, date_str)
        if not item:
            continue
        if item["key"] in existing_keys or item["url"] in readme:
            continue
        marker = f"<!-- CATEGORY:{item['category']} -->"
        if marker not in readme:
            continue
        readme = readme.replace(marker, f"{item['line']}\n{marker}", 1)
        catalog.setdefault("items", []).append(
            {
                "key": item["key"],
                "name": item["name"],
                "url": item["url"],
                "category": item["category"],
                "added_date": item["added_date"],
            }
        )
        existing_keys.add(item["key"])
        added.append(item)

    if not added:
        print(json.dumps({"ok": True, "added": 0, "pushed": False, "message": "No new items to append"}, ensure_ascii=False))
        return 0

    catalog["updated_at"] = date_str
    README_PATH.write_text(readme, encoding="utf-8")
    CATALOG_PATH.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    pushed = False
    if not args.no_push:
        subprocess.run(["git", "-C", str(REPO_DIR), "add", "README.md", "catalog.json"], check=True)
        status = subprocess.run(
            ["git", "-C", str(REPO_DIR), "diff", "--cached", "--quiet"],
            check=False,
        )
        if status.returncode != 0:
            subprocess.run(
                ["git", "-C", str(REPO_DIR), "commit", "-m", f"chore: daily radar update {date_str}"],
                check=True,
            )
            subprocess.run(
                ["git", "-C", str(REPO_DIR), "push", "origin", "main"],
                check=True,
            )
            pushed = True

    print(
        json.dumps(
            {
                "ok": True,
                "added": len(added),
                "names": [x["name"] for x in added],
                "pushed": pushed,
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
