#!/usr/bin/env python3
"""Create a TITAN growth run folder with the four files the run needs.

Usage:
    python3 scripts/new_run.py "layla-price-rise"

Creates /tmp/titan/<slug>/brief.md, debate.md, answer.md, sources.md
from the templates in templates/. Refuses to overwrite an existing run.
"""
import argparse
import os
import re
import sys

TEMPLATES = {
    "brief.md": """# Brief — {slug}

## The question (one line)

## The decision it forces

## Facts (متأكد — each with a link and the date seen)
- 

## Numbers
| Item | Value | Source / how it was computed |
| --- | --- | --- |

## Competitors / comparables
| Name | Offer | Price | Proof | Source |
| --- | --- | --- | --- | --- |

## Assumptions (افتراض — with the arithmetic)
- 

## Unknowns (غير معروف — and the cheapest way to check)
- 

## The constraint that cannot move
""",
    "sources.md": """# Source ledger — {slug}

| # | Title | URL | Publisher | Date seen | Type | Claim used | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 |  |  |  |  | primary / independent / community |  | high / medium / low |
""",
    "debate.md": """# Debate — {slug}

## Seats
| Seat | Field | Why this seat | Source of its principles |
| --- | --- | --- | --- |
|  |  |  |  |

## Round 1 — opening cases (≤120 words each)
### Seat A

### Seat B

### Seat C

## Round 2 — cross-examination
- A × B: 
- B × C: 
- A × C: 

## The real disagreement (one line, two futures)

## Judgement
- Decision:
- Why it won:
- Why the other side lost:
- What would flip it (with a threshold):
- Confidence and why:
""",
    "answer.md": """# Answer — {slug}

🎯 **القرار:** 

📌 **اتأكدت:**
- 

🧾 **افتراضات:**
- 

⚔️ **المناظرة:**
- 
- 
- 

💥 **الخلاف الحقيقي:** 

⚖️ **القاضي:** 

❓ **WHAT:** 
❓ **WHY:** 
❓ **HOW:** 
❓ **HOW MUCH:** 
❓ **HOW SOON:** 

✅ **النهاردة:**
1. 
2. 
3. 

🔁 **يقلب القرار:** 
❓ **ناقص:** 
""",
}


def slugify(text):
    slug = re.sub(r"[^a-z0-9\u0600-\u06FF]+", "-", text.strip().lower()).strip("-")
    return slug or "run"


def main():
    parser = argparse.ArgumentParser(description="Create a TITAN growth run folder.")
    parser.add_argument("slug", help="short name for the question")
    parser.add_argument("--root", default=os.environ.get("TITAN_ROOT", "/tmp/titan"),
                        help="where runs live (default /tmp/titan)")
    args = parser.parse_args()

    slug = slugify(args.slug)
    run_dir = os.path.join(args.root, slug)
    if os.path.exists(run_dir):
        print(f"Run already exists: {run_dir}\nReuse it, or pick another slug.", file=sys.stderr)
        return 1

    os.makedirs(run_dir)
    for name, template in TEMPLATES.items():
        with open(os.path.join(run_dir, name), "w", encoding="utf-8") as handle:
            handle.write(template.format(slug=slug))
    print(run_dir)
    print("Next: fill brief.md and sources.md before seating the panel.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
