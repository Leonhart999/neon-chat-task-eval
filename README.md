# web端 neon chat high / neon task / Astra 6.2 ultra 测评

> **[在线交互式评测报告 & 实机 Demo 对比](https://leonhart999.github.io/neon-chat-task-eval/)** · 支持一键切换「12 评委三方全量 / 去自偏置原 10 评委 / 原二方基线」，可直接在浏览器运行三模型 T5 物理引擎与查看 T6 矢量插画对比。

这是一组面向 **`gemini-neon` (high effort)**、**`gemini-neon-task`** 与 **`Astra 6.2 ultra`** 的三方双盲端到端评测实验。题目参考了 LiveBench 2.0、LMArena、Artificial Analysis、SWE-bench / LiveCodeBench、Vals Index 以及 Matthew Berman / AI Explained (SimpleBench) / Simon Willison 等评测维度，覆盖 10 个独立任务。

所有作答在无联网、无交叉可见条件下独立完成；完成后由脚本对每道题独立随机打乱 A/B/C 顺序并隔离映射表，再交由 **12 位并行盲审评委**（3 × `neon`、3 × `neon-task`、2 × `helium-high`、2 × `helium-task`、2 × `astra-6.2`）独立打分、排序与投票，最后统一解盲计分。

---

## 三方盲审总成绩（12 位评委）

| 模型 | 胜出任务数 | 第一名得票（共 120） | Borda 积分 | 10 题均分（满分 10） | 去自偏置对照（原 10 评委：首票 / Borda / 均分） |
|---|---:|---:|---:|---:|---|
| **neon high** (`gemini-neon`, `effort=high`) | **7 / 10** | **70** | **294** | **9.00** | **7 / 10 胜** · 69 首票 · 261 分 · **9.10** |
| **Astra 6.2 ultra** (`astra-6.2-ultra`) | 3 / 10 | 48 | 241 | 8.82 | **3 / 10 胜** · 31 首票 · 187 分 · 8.64 |
| **neon-task** (`gemini-neon-task`) | 0 / 10 | 2 | 185 | 8.35 | 0 / 10 胜 · 0 首票 · 152 分 · 8.30 |

> Borda 积分按每位评委对 A/B/C 的排序记分（第一名 3 分、第二名 2 分、第三名 1 分）。即便剔除 2 位同源 `astra-6.2` 评委，10 题胜负格局（7 : 3 : 0）与总排名顺序完全不变。

---

## 十题三方明细

| 题号 | 评测维度（参考风格） | neon high 首票 (均分) | Astra 6.2 ultra 首票 (均分) | neon-task 首票 (均分) | 胜者 | 原始作答 |
|---|---|---:|---:|---:|---|---|
| **T1** | 空间与物理常识陷阱 (SimpleBench) | **10** (9.46) | 2 (8.62) | 0 (8.92) | **neon high** | [high](outputs/neon-high/T1.md) / [astra](outputs/astra-6.2-ultra/T1.md) / [task](outputs/neon-task/T1.md) |
| **T2** | 竞赛组合数学与概率 (AIME / LiveBench) | **10** (9.42) | 2 (8.75) | 0 (9.08) | **neon high** | [high](outputs/neon-high/T2.md) / [astra](outputs/astra-6.2-ultra/T2.md) / [task](outputs/neon-task/T2.md) |
| **T3** | 在线滑动窗口加权中位数 (LiveCodeBench) | **9** (8.88) | 3 (8.54) | 0 (8.12) | **neon high** | [high](outputs/neon-high/T3.md) / [astra](outputs/astra-6.2-ultra/T3.md) / [task](outputs/neon-task/T3.md) |
| **T4** | 异步限流缓存代理审计与重构 (SWE-bench / 安全) | **10** (9.08) | 2 (8.54) | 0 (7.58) | **neon high** | [high](outputs/neon-high/T4.md) / [astra](outputs/astra-6.2-ultra/T4.md) / [task](outputs/neon-task/T4.md) |
| **T5** | 旋转正六边形内多球物理引擎 HTML (Matthew Berman) | **10** (9.33) | 1 (8.83) | 1 (8.38) | **neon high** | [Demo high](https://leonhart999.github.io/neon-chat-task-eval/demos/t5-neon-high.html) / [Demo astra](https://leonhart999.github.io/neon-chat-task-eval/demos/t5-astra-6.2-ultra.html) / [Demo task](https://leonhart999.github.io/neon-chat-task-eval/demos/t5-neon-task.html) |
| **T6** | 手写矢量插画 SVG (Simon Willison) | **11** (9.38) | 0 (8.12) | 1 (8.33) | **neon high** | [SVG high](demos/t6-neon-high.svg) / [SVG astra](demos/t6-astra-6.2-ultra.svg) / [SVG task](demos/t6-neon-task.svg) |
| **T7** | 八重硬约束写作 + JSON 校验 (IFEval) | 0 (8.79) | **12** (9.58) | 0 (8.29) | **Astra 6.2 ultra** | [high](outputs/neon-high/T7.md) / [astra](outputs/astra-6.2-ultra/T7.md) / [task](outputs/neon-task/T7.md) |
| **T8** | SaaS 季度转化率悖论与异常诊断 (Vals / Data) | **10** (9.33) | 2 (8.33) | 0 (8.50) | **neon high** | [high](outputs/neon-high/T8.md) / [astra](outputs/astra-6.2-ultra/T8.md) / [task](outputs/neon-task/T8.md) |
| **T9** | 10万 QPS 多租户实时告警引擎 (System Design) | 0 (8.33) | **12** (9.42) | 0 (8.04) | **Astra 6.2 ultra** | [high](outputs/neon-high/T9.md) / [astra](outputs/astra-6.2-ultra/T9.md) / [task](outputs/neon-task/T9.md) |
| **T10** | 工程专栏随笔与反 AI 味写作 (LMArena Text) | 0 (8.04) | **12** (9.50) | 0 (8.21) | **Astra 6.2 ultra** | [high](outputs/neon-high/T10.md) / [astra](outputs/astra-6.2-ultra/T10.md) / [task](outputs/neon-task/T10.md) |

---

## 视觉作品三方直出对比

### T6：手写 SVG（黄昏悬崖灯塔与骑车机械猫头鹰信使）

| `neon high`（11 首票 · 均分 9.38） | `Astra 6.2 ultra`（0 首票 · 均分 8.12） | `neon-task`（1 首票 · 均分 8.33） |
|---|---|---|
| ![neon high T6 SVG](demos/t6-neon-high.svg) | ![Astra 6.2 ultra T6 SVG](demos/t6-astra-6.2-ultra.svg) | ![neon-task T6 SVG](demos/t6-neon-task.svg) |

- `neon high` 按画家算法将远侧肢体置于车架后方，链条采用外公切圆弧精确闭合，灯塔、机械齿轮与人物比例整体最协调。
- `Astra 6.2 ultra` 画面元素齐全、光影氛围完整，但在细节几何精度与前后层遮挡处理上略逊于 `neon high`。
- `neon-task` 将整只猫头鹰叠放在自行车图层之上，远侧机械腿遮挡车架，且双腿长度存在约 33% 偏差。

### T5：单文件旋转正六边形物理引擎

- 在线试玩 `neon high` 版本：[demos/t5-neon-high.html](https://leonhart999.github.io/neon-chat-task-eval/demos/t5-neon-high.html)（56.6 KB，10 首票 · 均分 9.33）
- 在线试玩 `Astra 6.2 ultra` 版本：[demos/t5-astra-6.2-ultra.html](https://leonhart999.github.io/neon-chat-task-eval/demos/t5-astra-6.2-ultra.html)（17.4 KB，1 首票 · 均分 8.83）
- 在线试玩 `neon-task` 版本：[demos/t5-neon-task.html](https://leonhart999.github.io/neon-chat-task-eval/demos/t5-neon-task.html)（47.3 KB，1 首票 · 均分 8.38）

---

## 12 位评委分组交叉一致性与自偏置检验

为检验同家族自偏置，三方评审团由 5 组共 12 位独立盲审评委组成：

| 评委组（人数 × 10 题） | 投给 neon high（首票 / 均分） | 投给 Astra 6.2 ultra（首票 / 均分） | 投给 neon-task（首票 / 均分） |
|---|---:|---:|---:|
| `neon` ×3（30 票） | **21** (9.05) | 9 (8.48) | 0 (8.15) |
| `neon-task` ×3（30 票） | **21** (9.23) | 9 (8.67) | 0 (8.57) |
| `helium-high` ×2（20 票） | **14** (8.93) | 6 (8.62) | 0 (8.00) |
| `helium-task` ×2（20 票） | **13** (9.12) | 7 (8.88) | 0 (8.45) |
| `astra-6.2` ×2（20 票） | 1 (8.55) | **17** (9.72) | 2 (8.55) |

- **跨家族高度一致**：非 `astra-6.2` 的原 10 位评委（6 位 `neon` 家族 + 4 位跨家族 `helium`）呈现出极高的一致性（7:3 格局），在 **T7、T9、T10** 三题上 **10/10 全票**投给 `Astra 6.2 ultra`，在 **T1、T2、T4、T5、T6、T8** 六题上 **10/10 全票**投给 `neon high`（T3 为 9:1）。
- **可量化的同源偏置**：2 位 `astra-6.2` 评委给出了 **17/20** 首票给自家模型（均分高达 9.72，比另两家高出 1.17 分），明显存在同家族风格偏置。但即便将这两位评委完全剔除，三方总榜排名（`neon high` 9.10 > `Astra 6.2 ultra` 8.64 > `neon-task` 8.30）与十题胜负归属（7 : 3 : 0）完全不受影响。

---

## 深度分析：三模型的能力画像与分工建议

### 1. 明显的能力分化：7 : 3 不是偶然波动，而是能力象限分工

- **`neon high` 统治强逻辑、精密代码与空间几何（T1–T6、T8，共 7 胜）**：在空间常识陷阱（T1）、竞赛组合概率（T2）、无误差高精度算法（T3）、高危异步代码审计重构（T4）、物理仿真（T5）、手写 SVG 分层几何（T6）以及辛普森悖论数据诊断（T8）上，`neon high` 凭借交卷前的深度推演与自我审计持续保持 0.4–1.0 分的稳定优势。
- **`Astra 6.2 ultra` 在硬约束指令遵循、系统架构与工程写作上全票碾压（T7、T9、T10，三题 12/12 全票）**：
  - **T7（八重硬约束 + JSON 自检）**：所有 12 位评委全票认可 `Astra 6.2 ultra` 对字数区间、藏头、禁用词、无数字字母与 JSON 真实统计的精准履约。
  - **T9（10 万 QPS 告警引擎架构）**：方案纵深、定量估算与热点隔离设计力压在二方盲审中夺冠的 `neon high`（9.42 vs. 8.33）。
  - **T10（反 AI 味工程专栏随笔）**：文风凝练自然、工程一线细节写实，不仅大幅领先 `neon high`（9.50 vs. 8.04），也明显超过此前在二方盲审中逆转 T10 的 `neon-task`（8.21）。
- **`neon-task` 的定位边界**：单轮闭卷（One-shot）赛制拿掉了工具执行与测试反馈闭环，对主打低延迟与 Agent 工具循环的 `neon-task` 最不利；但在 T1、T2、T6、T8 上其均分仍略高于 `Astra 6.2 ultra`，基础推理盘依旧扎实。

### 2. 日常分工建议

- **`neon high`（算法 / 安全审计 / 精密生成主力）**：适合高难度数学与逻辑推导、高危代码安全审计与重构、高精度算法实现，以及需要一次成型的前端仿真/矢量图生成。
- **`Astra 6.2 ultra`（架构设计 / 硬约束文本 / 深度写作主力）**：适合大型分布式系统架构评审与方案撰写、多维强约束格式生成，以及高质量技术专栏、产品文档与长文写作。
- **`neon-task`（高频 Agent 执行工程师）**：并行耗时低一个数量级，适合日常高频编码（配合单测与编译闭环快速收敛细节）、多子代理并行批量任务。

---

<details>
<summary><strong>历史基线：原二方盲审结果（neon high vs. neon-task，10 位评委）</strong></summary>

在引入 `Astra 6.2 ultra` 之前，本仓库首轮进行了 `neon high` vs. `neon-task` 的 10 评委成对盲审（原始数据保留在 `votes/` 与 `data/final_results.json`）：

| 模型 | 胜出任务数 | 总得票（满分 100） | 平局 | 折算积分（平局各 0.5） | 10 题均分（满分 10） |
|---|---:|---:|---:|---:|---:|
| **neon high** (`gemini-neon`, `effort=high`) | **9 / 10** | **91** | 3 | **92.5** | **9.33** |
| **neon-task** (`gemini-neon-task`) | 1 / 10（T10，6:4） | 6 | 3 | 7.5 | 8.54 |

- 均分差距仅 0.79，但在成对二选一盲审下被放大为 91:6；唯一逆转项为 T10（跨家族 4 位 `helium` 评委全票投给 `neon-task`）。
- 可通过 `python scripts/tally_votes.py` 复现首轮二方统计结果，或在在线报告页顶部切换至「二方基线」视图。

</details>

---

## 仓库结构与复现

```text
.
├── index.html                  # GitHub Pages 交互式评测展示页（支持三方/去自偏置/二方切换）
├── tasks.json                  # 10 道评测题目原文
├── outputs/
│   ├── neon-high/              # neon high 原始作答 (T1–T10)
│   ├── neon-task/              # neon-task 原始作答 (T1–T10)
│   └── astra-6.2-ultra/        # Astra 6.2 ultra 原始作答 (T1–T10)
├── demos/                      # 从 T5/T6 提取的三模型可运行 HTML 与 SVG
├── votes/                      # 首轮二方 10 位盲审评委原始投票 JSON
├── votes-3way/                 # 三方 12 位盲审评委原始投票 JSON
├── data/
│   ├── secret_mapping.json     # 首轮二方随机盲审 A/B 映射表
│   ├── final_results.json      # 首轮二方解盲汇总统计与评委理由
│   ├── secret_mapping_3way.json# 三方随机盲审 A/B/C 映射表
│   └── final_results_3way.json # 三方解盲汇总统计与评委理由
└── scripts/
    ├── prepare_blind.py        # 二方随机打乱 A/B 生成匿名盲审卷
    ├── run_judge.py            # 二方逐题断点保存 + 重试盲审脚本
    ├── tally_votes.py          # 二方解盲计分与汇总脚本
    ├── prepare_blind_3way.py   # 三方随机打乱 A/B/C 生成匿名盲审卷
    ├── run_judge_3way.py       # 三方逐题断点保存 + 重试盲审脚本
    └── tally_votes_3way.py     # 三方解盲计分与汇总脚本
```

本地重新验证三方 / 二方统计结果：

```bash
python scripts/tally_votes_3way.py
python scripts/tally_votes.py
```
