"""Generate frontend JSON schema from the canonical Python schema.

Run this script to write `web/src/constants/param_schema.json` from
`config/param_schema.py` so the frontend stays in sync.
"""
import json
from pathlib import Path
from config.param_schema import PARAM_SCHEMA

OUT = Path(__file__).resolve().parents[1] / "web" / "src" / "constants" / "param_schema.json"

def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(PARAM_SCHEMA, f, indent=2, ensure_ascii=False)
    print(f"Wrote {OUT}")

if __name__ == "__main__":
    main()
