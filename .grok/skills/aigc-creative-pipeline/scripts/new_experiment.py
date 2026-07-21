#!/usr/bin/env python3
"""Scaffold an experiments/YYYY-MM-DD-<slug>/ tree for aigc-creative-pipeline."""

from __future__ import annotations

import argparse
import re
import shutil
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[4]  # Wallpaper-maker repo root
SKILL = Path(__file__).resolve().parents[1]
TEMPLATES = SKILL / "templates"
EXPERIMENTS = ROOT / "experiments"
TZ = ZoneInfo("Asia/Shanghai")


def slugify(text: str) -> str:
    s = text.strip().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-")
    if not s:
        raise SystemExit("slug empty after normalize")
    return s[:64]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--slug", required=True, help="kebab-case experiment slug")
    parser.add_argument("--hypothesis", default="", help="one-line hypothesis")
    parser.add_argument(
        "--formula-id",
        default="",
        help="optional winning formula id, e.g. edo-ukiyo-e-assemble",
    )
    parser.add_argument(
        "--date",
        default="",
        help="YYYY-MM-DD (default: today Asia/Shanghai)",
    )
    parser.add_argument(
        "--kind",
        choices=("brainstorm", "runs"),
        default="brainstorm",
        help="brainstorm → experiments/brainstorm/ (default); runs → experiments/runs/",
    )
    args = parser.parse_args()

    day = args.date or datetime.now(TZ).strftime("%Y-%m-%d")
    slug = slugify(args.slug)
    exp_id = f"{day}-{slug}"
    dest = EXPERIMENTS / args.kind / exp_id
    if dest.exists():
        raise SystemExit(f"already exists: {dest}")

    if args.kind == "brainstorm":
        for sub in ("templates",):
            (dest / sub).mkdir(parents=True)
    else:
        for sub in ("ideas", "prompts", "assets", "export", "metrics"):
            (dest / sub).mkdir(parents=True)

    now = datetime.now(TZ).isoformat(timespec="seconds")

    exp_src = (TEMPLATES / "experiment.yaml").read_text(encoding="utf-8")
    exp_src = exp_src.replace("2026-07-13-example-slug", exp_id)
    exp_src = exp_src.replace(
        'created_at: "2026-07-13T00:00:00+08:00"',
        f'created_at: "{now}"',
    )
    if args.hypothesis:
        exp_src = re.sub(
            r"hypothesis: >\n  If we.*?(?=\n\nformula_id)",
            f"hypothesis: >\n  {args.hypothesis.strip()}\n",
            exp_src,
            count=1,
            flags=re.S,
        )
    if args.formula_id:
        exp_src = re.sub(
            r'formula_id: ".*?"',
            f'formula_id: "{args.formula_id}"',
            exp_src,
            count=1,
        )
    (dest / "experiment.yaml").write_text(exp_src, encoding="utf-8")

    if args.kind == "brainstorm":
        (dest / "DELIVERY.md").write_text(
            f"# {exp_id}\n\n"
            f"## Hypothesis\n\n{args.hypothesis or '(fill in)'}\n\n"
            f"## Templates\n\nAdd files under `templates/` and list them here.\n\n"
            f"See root `prompt_guide.md`.\n",
            encoding="utf-8",
        )
        readme_body = (
            f"# {exp_id}\n\nScaffolded brainstorm pack.\n\n"
            f"- Edit `experiment.yaml`\n"
            f"- Add `templates/01-….txt` (GPT-Image-2 short prompts)\n"
            f"- Fill `DELIVERY.md`\n"
            f"- See root `prompt_guide.md`\n"
        )
    else:
        for name in ("idea-spec.json", "batch-manifest.json", "x-caption.md", "curation.yaml"):
            src = TEMPLATES / name
            if not src.exists():
                continue
            text = src.read_text(encoding="utf-8").replace("2026-07-13-example-slug", exp_id)
            if name == "idea-spec.json":
                (dest / "ideas" / "idea-spec.example.json").write_text(text, encoding="utf-8")
            elif name == "batch-manifest.json":
                (dest / "export" / "manifest.json").write_text(text, encoding="utf-8")
            elif name == "x-caption.md":
                (dest / "export" / "caption.md").write_text(text, encoding="utf-8")
            elif name == "curation.yaml":
                (dest / "curation.yaml").write_text(text, encoding="utf-8")
        readme_body = (
            f"# {exp_id}\n\nScaffolded local run.\n\n"
            f"- Edit `experiment.yaml`\n"
            f"- Fill `ideas/` and `prompts/`\n"
            f"- Generate into `assets/`\n"
            f"- Curate → export → metrics\n"
        )

    (dest / "README.md").write_text(readme_body, encoding="utf-8")
    print(dest)


if __name__ == "__main__":
    main()
