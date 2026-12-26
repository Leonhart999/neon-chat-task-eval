"""Prepare 3-way randomized blind evaluation sheets (A/B/C) for neon-high, neon-task, and astra-6.2-ultra."""

import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TASKS_FILE = ROOT / "tasks.json"
MODELS = {
    "neon-high": ROOT / "outputs" / "neon-high",
    "neon-task": ROOT / "outputs" / "neon-task",
    "astra-6.2-ultra": ROOT / "outputs" / "astra-6.2-ultra",
}
BLIND_DIR = ROOT / "blind-3way"
SECRET_MAP = ROOT / "data" / "secret_mapping_3way.json"


def main() -> None:
    tasks = json.loads(TASKS_FILE.read_text(encoding="utf-8"))
    BLIND_DIR.mkdir(parents=True, exist_ok=True)
    rng = random.SystemRandom()

    missing = []
    for t in tasks:
        tid = t["id"]
        for m, d in MODELS.items():
            if not (d / f"{tid}.md").exists():
                missing.append(f"{m}/{tid}.md")
    if missing:
        print("MISSING:", ", ".join(missing))
        raise SystemExit(1)

    mapping = {}
    for t in tasks:
        tid = t["id"]
        order = list(MODELS.keys())
        rng.shuffle(order)
        labels = ["A", "B", "C"]
        m_map = {labels[i]: order[i] for i in range(3)}
        mapping[tid] = m_map

        parts = [
            f"## {tid}: {t['title']}（{t['category']}）\n",
            f"### 题目\n{t['prompt']}\n",
        ]
        for lb in labels:
            txt = (MODELS[m_map[lb]] / f"{tid}.md").read_text(encoding="utf-8").strip()
            parts.append(f"### 方案 {lb}\n{txt}\n")
        parts.append("---\n")
        (BLIND_DIR / f"{tid}.md").write_text("\n".join(parts), encoding="utf-8")

    SECRET_MAP.write_text(json.dumps(mapping, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"OK: Prepared {len(tasks)} 3-way blind tasks in {BLIND_DIR}")


if __name__ == "__main__":
    main()
