"""Unblind and aggregate all 3-way judge vote files into data/final_results_3way.json."""

import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECRET_MAP = ROOT / "data" / "secret_mapping_3way.json"
VOTES_DIR = ROOT / "votes-3way"
OUT_FILE = ROOT / "data" / "final_results_3way.json"
MODELS = ["neon-high", "neon-task", "astra-6.2-ultra"]


def judge_group(jid: str) -> str:
    if jid.startswith("neon-task"):
        return "neon-task"
    if jid.startswith("neon"):
        return "neon"
    if jid.startswith("helium-task"):
        return "helium-task"
    if jid.startswith("helium-high"):
        return "helium-high"
    if jid.startswith("astra"):
        return "astra-6.2"
    return "other"


def main() -> None:
    mapping = json.loads(SECRET_MAP.read_text(encoding="utf-8"))
    tasks = [f"T{i}" for i in range(1, 11)]

    judge_files = sorted(
        p for p in VOTES_DIR.iterdir()
        if p.suffix == ".json" and not p.name.endswith(".partial.json")
    )
    print(f"Found {len(judge_files)} 3-way vote files:")
    judges = {}
    for p in judge_files:
        data = json.loads(p.read_text(encoding="utf-8"))
        jid = data.get("judge_id") or p.stem
        judges[jid] = data["votes"]
        print(f"  [OK] {p.name} -> {jid} ({len(data['votes'])} tasks)")

    overall = {
        m: {"first_votes": 0, "ties": 0, "borda": 0.0, "score_sum": 0.0, "score_n": 0, "tasks_won": 0}
        for m in MODELS
    }
    by_group = defaultdict(lambda: {m: {"first_votes": 0, "score_sum": 0.0, "n": 0} for m in MODELS})
    per_task = {}

    for tid in tasks:
        m_map = mapping[tid]
        rec = {
            "mapping": m_map,
            "models": {m: {"first_votes": 0, "borda": 0.0, "scores": []} for m in MODELS},
            "ties": 0,
            "judge_details": {},
        }
        for jid, vmap in judges.items():
            if tid not in vmap:
                continue
            v = vmap[tid]
            scores_by_label = {
                "A": float(v["score_A"]),
                "B": float(v["score_B"]),
                "C": float(v["score_C"]),
            }
            scores_by_model = {m_map[lb]: scores_by_label[lb] for lb in ("A", "B", "C")}
            grp = judge_group(jid)

            for m, sc in scores_by_model.items():
                rec["models"][m]["scores"].append(sc)
                overall[m]["score_sum"] += sc
                overall[m]["score_n"] += 1
                by_group[grp][m]["score_sum"] += sc
                by_group[grp][m]["n"] += 1

            w_lb = str(v.get("winner", "")).strip().upper()
            if w_lb in m_map:
                w_model = m_map[w_lb]
                rec["models"][w_model]["first_votes"] += 1
                overall[w_model]["first_votes"] += 1
                by_group[grp][w_model]["first_votes"] += 1
            else:
                w_model = "TIE"
                rec["ties"] += 1
                for m in MODELS:
                    overall[m]["ties"] += 1

            rk = v.get("ranking")
            if isinstance(rk, list) and sorted(rk) == ["A", "B", "C"]:
                borda_pts = {m_map[rk[0]]: 3.0, m_map[rk[1]]: 2.0, m_map[rk[2]]: 1.0}
            else:
                ordered = sorted(MODELS, key=lambda m: scores_by_model[m], reverse=True)
                borda_pts = {ordered[0]: 3.0, ordered[1]: 2.0, ordered[2]: 1.0}
            for m, pts in borda_pts.items():
                rec["models"][m]["borda"] += pts
                overall[m]["borda"] += pts

            rec["judge_details"][jid] = {
                "winner_model": w_model,
                "scores": scores_by_model,
                "ranking_models": [m_map[lb] for lb in rk] if isinstance(rk, list) and sorted(rk) == ["A", "B", "C"] else None,
                "reason": v.get("reason", ""),
            }

        for m in MODELS:
            sc_list = rec["models"][m]["scores"]
            rec["models"][m]["avg_score"] = round(sum(sc_list) / max(1, len(sc_list)), 2)

        best_key = max(
            (rec["models"][m]["avg_score"], rec["models"][m]["first_votes"], rec["models"][m]["borda"])
            for m in MODELS
        )
        winners = [
            m for m in MODELS
            if (rec["models"][m]["avg_score"], rec["models"][m]["first_votes"], rec["models"][m]["borda"]) == best_key
        ]
        if len(winners) == 1:
            rec["task_winner"] = winners[0]
            overall[winners[0]]["tasks_won"] += 1
        else:
            rec["task_winner"] = "TIE(" + "/".join(winners) + ")"
        per_task[tid] = rec

    for m in MODELS:
        overall[m]["avg_score"] = round(overall[m]["score_sum"] / max(1, overall[m]["score_n"]), 2)

    by_group_out = {}
    for grp, gmap in by_group.items():
        by_group_out[grp] = {
            m: {
                "first_votes": gmap[m]["first_votes"],
                "avg_score": round(gmap[m]["score_sum"] / max(1, gmap[m]["n"]), 2),
            }
            for m in MODELS
        }

    out = {"per_task": per_task, "overall": overall, "by_judge_group": by_group_out}
    OUT_FILE.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print("\n=== 3-WAY SUMMARY ===")
    for tid in tasks:
        r = per_task[tid]
        parts = [
            f"{m}: {r['models'][m]['avg_score']} ({r['models'][m]['first_votes']} first)"
            for m in MODELS
        ]
        print(f"{tid}: " + " | ".join(parts) + f" -> {r['task_winner']}")


if __name__ == "__main__":
    main()
