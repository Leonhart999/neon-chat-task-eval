"""Unblind and aggregate all judge vote files into data/final_results.json."""

import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECRET_MAP = ROOT / "data" / "secret_mapping.json"
VOTES_DIR = ROOT / "votes"
OUT_FILE = ROOT / "data" / "final_results.json"


def extract_json(text: str) -> dict:
    text = text.strip()
    try:
        return json.loads(text)
    except Exception:
        pass
    m = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
    if m:
        return json.loads(m.group(1))
    start = text.find("{")
    end = text.rfind("}")
    if start != -1 and end != -1 and end > start:
        return json.loads(text[start : end + 1])
    raise ValueError("No valid JSON found")


def main() -> None:
    mapping = json.loads(SECRET_MAP.read_text(encoding="utf-8"))
    tasks = [f"T{i}" for i in range(1, 11)]

    judge_files = sorted(p for p in VOTES_DIR.glob("*.json") if not p.name.endswith(".partial.json"))
    judges = {}
    for p in judge_files:
        data = extract_json(p.read_text(encoding="utf-8"))
        jid = data.get("judge_id") or p.stem
        judges[jid] = data["votes"]

    summary = {
        "per_task": {},
        "overall": {
            "neon-high": {"votes": 0, "ties": 0, "points": 0.0, "score_sum": 0.0, "score_n": 0, "tasks_won": 0},
            "neon-task": {"votes": 0, "ties": 0, "points": 0.0, "score_sum": 0.0, "score_n": 0, "tasks_won": 0},
            "task_ties": 0,
        },
        "by_judge_group": defaultdict(lambda: {"neon-high": 0, "neon-task": 0, "ties": 0}),
    }

    for tid in tasks:
        a_model = mapping[tid]["A"]
        b_model = mapping[tid]["B"]
        rec = {
            "mapping": mapping[tid],
            "neon-high": {"votes": 0, "scores": []},
            "neon-task": {"votes": 0, "scores": []},
            "ties": 0,
            "judge_details": {},
        }
        for jid, vmap in judges.items():
            if tid not in vmap:
                continue
            v = vmap[tid]
            w = str(v.get("winner", "")).strip().upper()
            s_a = float(v.get("score_A", 0))
            s_b = float(v.get("score_B", 0))

            rec[a_model]["scores"].append(s_a)
            rec[b_model]["scores"].append(s_b)
            summary["overall"][a_model]["score_sum"] += s_a
            summary["overall"][a_model]["score_n"] += 1
            summary["overall"][b_model]["score_sum"] += s_b
            summary["overall"][b_model]["score_n"] += 1

            if jid.startswith("neon-task"):
                grp = "neon-task"
            elif jid.startswith("neon"):
                grp = "neon"
            elif jid.startswith("helium-task"):
                grp = "helium-task"
            elif jid.startswith("helium-high"):
                grp = "helium-high"
            else:
                grp = "other"

            if w == "A":
                winner_model = a_model
                rec[a_model]["votes"] += 1
                summary["overall"][a_model]["votes"] += 1
                summary["overall"][a_model]["points"] += 1.0
                summary["by_judge_group"][grp][a_model] += 1
            elif w == "B":
                winner_model = b_model
                rec[b_model]["votes"] += 1
                summary["overall"][b_model]["votes"] += 1
                summary["overall"][b_model]["points"] += 1.0
                summary["by_judge_group"][grp][b_model] += 1
            else:
                winner_model = "TIE"
                rec["ties"] += 1
                summary["overall"]["neon-high"]["ties"] += 1
                summary["overall"]["neon-task"]["ties"] += 1
                summary["overall"]["neon-high"]["points"] += 0.5
                summary["overall"]["neon-task"]["points"] += 0.5
                summary["by_judge_group"][grp]["ties"] += 1

            rec["judge_details"][jid] = {
                "winner_model": winner_model,
                "neon-high_score": s_a if a_model == "neon-high" else s_b,
                "neon-task_score": s_a if a_model == "neon-task" else s_b,
                "reason": v.get("reason", ""),
            }

        nh_v = rec["neon-high"]["votes"]
        nt_v = rec["neon-task"]["votes"]
        if nh_v > nt_v:
            rec["task_winner"] = "neon-high"
            summary["overall"]["neon-high"]["tasks_won"] += 1
        elif nt_v > nh_v:
            rec["task_winner"] = "neon-task"
            summary["overall"]["neon-task"]["tasks_won"] += 1
        else:
            rec["task_winner"] = "TIE"
            summary["overall"]["task_ties"] += 1

        rec["neon-high"]["avg_score"] = round(sum(rec["neon-high"]["scores"]) / max(1, len(rec["neon-high"]["scores"])), 2)
        rec["neon-task"]["avg_score"] = round(sum(rec["neon-task"]["scores"]) / max(1, len(rec["neon-task"]["scores"])), 2)
        summary["per_task"][tid] = rec

    for m in ("neon-high", "neon-task"):
        n = max(1, summary["overall"][m]["score_n"])
        summary["overall"][m]["avg_score"] = round(summary["overall"][m]["score_sum"] / n, 2)

    summary["by_judge_group"] = dict(summary["by_judge_group"])
    OUT_FILE.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    for tid in tasks:
        r = summary["per_task"][tid]
        print(
            f"{tid}: neon-high {r['neon-high']['votes']} (avg {r['neon-high']['avg_score']}) vs "
            f"neon-task {r['neon-task']['votes']} (avg {r['neon-task']['avg_score']}) | "
            f"tie {r['ties']} -> {r['task_winner']}"
        )


if __name__ == "__main__":
    main()
