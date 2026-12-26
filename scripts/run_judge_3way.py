"""Run 3-way blind judging per task with checkpointing and retry."""

import json
import os
import re
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLIND_DIR = ROOT / "blind-3way"
VOTES_DIR = ROOT / "votes-3way"

RUBRIC_3WAY = """你是严格、客观的顶级 AI 评测评委。下面是一道三方匿名盲审评测题（__TID__），包含【题目】以及【方案 A】、【方案 B】、【方案 C】三个独立回答。A/B/C 顺序已独立随机打乱，切勿猜测身份，也切勿受篇幅长短影响，只看实际质量。

请严格核查：
- 推理/计算准确性（T1、T2、T8）
- 算法复杂度、边界处理、代码安全与可运行性（T3、T4、T5）
- SVG 语义分层、坐标几何合理性与细节完整度（T6）
- T7 的 8 条硬约束是否真正全部满足（逐句核对首字“深海微光生”、句数=5、每句字数∈[28,36]、术语、禁用词、无数字字母、JSON 统计是否真实）
- 架构定量估算与热点隔离方案（T9）
- 文章工程质感、字数区间与是否违背禁用词（T10）

请给出三者的打分（1-10 分，可带 0.5 分）、明确排序 `ranking`（从高到低排列 `["A","B","C"]` 的一个排列）以及最佳方案 `winner`（`A`、`B`、`C` 之一，仅在最高分确实完全难分伯仲时才可填 `TIE`）。

请**只输出一个合法的 JSON 对象**（不要输出任何多余文字）：
{"winner": "B", "ranking": ["B", "A", "C"], "score_A": 8.5, "score_B": 9.5, "score_C": 8.0, "reason": "一句话对比三者核心优劣与定档理由"}

以下是本题的三方匿名盲审材料：
"""


def extract_json(text: str) -> dict:
    text = text.strip()
    try:
        return json.loads(text)
    except Exception:
        pass
    matches = re.findall(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
    if matches:
        return json.loads(matches[0])
    start = text.find("{")
    end = text.rfind("}")
    if start != -1 and end != -1 and end > start:
        return json.loads(text[start : end + 1])
    raise ValueError(f"No valid JSON found ({len(text)} chars)")


def judge_one(tid: str, model_id: str, effort: str | None) -> tuple[str, dict]:
    content = (BLIND_DIR / f"{tid}.md").read_text(encoding="utf-8")
    prompt = RUBRIC_3WAY.replace("__TID__", tid) + "\n" + content
    cmd = [
        "claude", "-p",
        "--model", model_id,
        "--no-session-persistence",
        "--tools", "",
    ]
    if effort:
        cmd.extend(["--effort", effort])

    env = dict(os.environ)
    env["API_TIMEOUT_MS"] = "1200000"

    last_err = None
    for attempt in range(1, 4):
        proc = None
        try:
            proc = subprocess.Popen(
                cmd,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                encoding="utf-8",
                env=env,
            )
            stdout, stderr = proc.communicate(input=prompt, timeout=1200)
            if proc.returncode != 0:
                raise RuntimeError(f"rc={proc.returncode}: {stderr[:300]}")
            parsed = extract_json(stdout)
            if "winner" not in parsed and tid in parsed:
                parsed = parsed[tid]
            for k in ("winner", "score_A", "score_B", "score_C"):
                if k not in parsed:
                    raise ValueError(f"Missing key {k}: {parsed}")
            return tid, parsed
        except subprocess.TimeoutExpired:
            if proc is not None:
                proc.kill()
                proc.communicate()
            last_err = TimeoutError(f"{tid} timed out after 1200s")
            print(f"  [retry {attempt}/3] {tid}: {last_err}", flush=True)
        except Exception as e:
            last_err = e
            print(f"  [retry {attempt}/3] {tid}: {e}", flush=True)
    raise RuntimeError(f"{tid} failed after 3 attempts: {last_err}")


def main() -> None:
    if len(sys.argv) < 3:
        print("Usage: python scripts/run_judge_3way.py <judge_id> <model_id> [effort] [workers]")
        sys.exit(1)
    judge_id = sys.argv[1]
    model_id = sys.argv[2]
    effort = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != "-" else None
    workers = int(sys.argv[4]) if len(sys.argv) > 4 else 2

    VOTES_DIR.mkdir(parents=True, exist_ok=True)
    partial_file = VOTES_DIR / f"{judge_id}.partial.json"
    task_ids = [f"T{i}" for i in range(1, 11)]

    votes = {}
    if partial_file.exists():
        try:
            votes = json.loads(partial_file.read_text(encoding="utf-8"))
            print(f"Resuming {judge_id} with {len(votes)} cached tasks", flush=True)
        except Exception:
            votes = {}

    remaining = [tid for tid in task_ids if tid not in votes]
    lock = threading.Lock()

    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(judge_one, tid, model_id, effort): tid for tid in remaining}
        for f in as_completed(futs):
            tid, res = f.result()
            with lock:
                votes[tid] = res
                partial_file.write_text(json.dumps(votes, ensure_ascii=False, indent=2), encoding="utf-8")
            print(
                f"  [{judge_id}] {tid} -> {res.get('winner')} "
                f"(A:{res.get('score_A')}/B:{res.get('score_B')}/C:{res.get('score_C')})",
                flush=True,
            )

    ordered = {tid: votes[tid] for tid in task_ids}
    out_obj = {"judge_id": judge_id, "votes": ordered}
    out_file = VOTES_DIR / f"{judge_id}.json"
    out_file.write_text(json.dumps(out_obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if partial_file.exists():
        partial_file.unlink()
    print(f"OK {judge_id} -> {out_file} ({len(ordered)} tasks)")


if __name__ == "__main__":
    main()
