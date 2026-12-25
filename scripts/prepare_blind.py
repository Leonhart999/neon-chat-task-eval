"""Anonymize model outputs into per-task randomized A/B blind bundles."""

import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TASKS_FILE = ROOT / "tasks.json"
RAW_HIGH = ROOT / "outputs" / "neon-high"
RAW_TASK = ROOT / "outputs" / "neon-task"
BLIND_DIR = ROOT / "blind"
SECRET_MAP = ROOT / "data" / "secret_mapping.json"


def main() -> None:
    tasks = json.loads(TASKS_FILE.read_text(encoding="utf-8"))
    BLIND_DIR.mkdir(parents=True, exist_ok=True)
    SECRET_MAP.parent.mkdir(parents=True, exist_ok=True)
    rng = random.SystemRandom()

    missing = []
    for t in tasks:
        tid = t["id"]
        if not (RAW_HIGH / f"{tid}.md").exists():
            missing.append(f"outputs/neon-high/{tid}.md")
        if not (RAW_TASK / f"{tid}.md").exists():
            missing.append(f"outputs/neon-task/{tid}.md")
    if missing:
        raise SystemExit(f"Missing files: {', '.join(missing)}")

    mapping = {}
    for t in tasks:
        tid = t["id"]
        high_txt = (RAW_HIGH / f"{tid}.md").read_text(encoding="utf-8").strip()
        task_txt = (RAW_TASK / f"{tid}.md").read_text(encoding="utf-8").strip()

        if rng.choice([True, False]):
            a_model, b_model = "neon-high", "neon-task"
            a_txt, b_txt = high_txt, task_txt
        else:
            a_model, b_model = "neon-task", "neon-high"
            a_txt, b_txt = task_txt, high_txt

        mapping[tid] = {"A": a_model, "B": b_model}
        task_md = (
            f"## {tid}: {t['title']}（{t['category']}）\n\n"
            f"### 题目\n{t['prompt']}\n\n"
            f"### 方案 A\n{a_txt}\n\n"
            f"### 方案 B\n{b_txt}\n\n"
            f"---\n"
        )
        (BLIND_DIR / f"{tid}.md").write_text(task_md, encoding="utf-8")

    SECRET_MAP.write_text(json.dumps(mapping, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Prepared {len(tasks)} blind task files in {BLIND_DIR}")


if __name__ == "__main__":
    main()
