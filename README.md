# web端neon chat high/neon task测评

> **[在线交互式评测报告 & 实机 Demo 对比](https://leonhart999.github.io/web-neon-chat-high-vs-neon-task-eval/)** · 可直接在浏览器运行 T5 物理引擎与查看 T6 矢量插画对比。

这是一组面向 **`gemini-neon` (high effort)** 与 **`gemini-neon-task`** 的双盲端到端评测实验。题目参考了 LiveBench 2.0、LMArena、Artificial Analysis、SWE-bench / LiveCodeBench、Vals Index 以及 Matthew Berman / AI Explained (SimpleBench) / Simon Willison 等评测维度，覆盖 10 个独立任务。

所有作答由独立并行子代理在无联网、无交叉可见条件下完成；完成后由脚本对每道题独立随机打乱 A/B 顺序并隔离映射表，再交由 **10 位并行盲审评委**（3 × `neon-task`、3 × `neon`、2 × `helium-task`、2 × `helium-high`）独立打分投票，最后统一解盲计分。

---

## 总成绩

| 模型 | 胜出任务数 | 总得票（满分 100） | 平局 | 折算积分（平局各 0.5） | 10 题均分（满分 10） |
|---|---:|---:|---:|---:|---:|
| **neon high** (`gemini-neon`, `effort=high`) | **9 / 10** | **91** | 3 | **92.5** | **9.33** |
| **neon-task** (`gemini-neon-task`) | 1 / 10 | 6 | 3 | 7.5 | 8.54 |

---

## 十题明细

| 题号 | 评测维度（参考风格） | neon high 票数 (均分) | neon-task 票数 (均分) | 平局 | 胜者 | 原始作答 |
|---|---|---:|---:|---:|---|---|
| **T1** | 空间与物理常识陷阱 (SimpleBench) | **10** (9.50) | 0 (8.60) | 0 | **neon high** | [high](outputs/neon-high/T1.md) / [task](outputs/neon-task/T1.md) |
| **T2** | 竞赛组合数学与概率 (AIME / LiveBench) | **10** (9.50) | 0 (9.00) | 0 | **neon high** | [high](outputs/neon-high/T2.md) / [task](outputs/neon-task/T2.md) |
| **T3** | 在线滑动窗口加权中位数 (LiveCodeBench) | **10** (9.50) | 0 (8.50) | 0 | **neon high** | [high](outputs/neon-high/T3.md) / [task](outputs/neon-task/T3.md) |
| **T4** | 异步限流缓存代理审计与重构 (SWE-bench / 安全) | **10** (9.45) | 0 (7.70) | 0 | **neon high** | [high](outputs/neon-high/T4.md) / [task](outputs/neon-task/T4.md) |
| **T5** | 旋转正六边形内多球物理引擎 HTML (Matthew Berman) | **10** (9.35) | 0 (8.40) | 0 | **neon high** | [Demo A](https://leonhart999.github.io/web-neon-chat-high-vs-neon-task-eval/demos/t5-neon-high.html) / [Demo B](https://leonhart999.github.io/web-neon-chat-high-vs-neon-task-eval/demos/t5-neon-task.html) |
| **T6** | 手写矢量插画 SVG (Simon Willison) | **10** (9.25) | 0 (8.10) | 0 | **neon high** | [SVG high](demos/t6-neon-high.svg) / [SVG task](demos/t6-neon-task.svg) |
| **T7** | 八重硬约束写作 + JSON 校验 (IFEval) | **7** (9.40) | 0 (9.05) | 3 | **neon high** | [high](outputs/neon-high/T7.md) / [task](outputs/neon-task/T7.md) |
| **T8** | SaaS 季度转化率悖论与异常诊断 (Vals / Data) | **10** (9.50) | 0 (8.75) | 0 | **neon high** | [high](outputs/neon-high/T8.md) / [task](outputs/neon-task/T8.md) |
| **T9** | 10万 QPS 多租户实时告警引擎 (System Design) | **10** (9.35) | 0 (8.60) | 0 | **neon high** | [high](outputs/neon-high/T9.md) / [task](outputs/neon-task/T9.md) |
| **T10** | 工程专栏随笔与反 AI 味写作 (LMArena Text) | 4 (8.50) | **6** (8.70) | 0 | **neon-task** | [high](outputs/neon-high/T10.md) / [task](outputs/neon-task/T10.md) |

---

## 视觉作品直出对比

### T6：手写 SVG（黄昏悬崖灯塔与骑车机械猫头鹰信使）

| `neon high`（10 票 · 均分 9.25） | `neon-task`（0 票 · 均分 8.10） |
|---|---|
| [demos/t6-neon-high.svg] | [demos/t6-neon-task.svg] |

- `neon high` 按画家算法把远侧肢体放在车架后方，链条采用精确外公切圆弧闭合，齿轮与灯塔层次更完整。
- `neon-task` 将整只猫头鹰叠放在自行车图层之上，远侧机械腿遮挡车架，且双腿长度存在约 33% 偏差。

### T5：单文件旋转正六边形物理引擎

- 在线试玩 `neon high` 版本：[demos/t5-neon-high.html](https://leonhart999.github.io/web-neon-chat-high-vs-neon-task-eval/demos/t5-neon-high.html)
- 在线试玩 `neon-task` 版本：[demos/t5-neon-task.html](https://leonhart999.github.io/web-neon-chat-high-vs-neon-task-eval/demos/t5-neon-task.html)

---

## 评委组交叉一致性

为排除同模型家族自偏置，评审团由 4 组共 10 位独立评委组成：

| 评委组（人数 × 10 题） | 投给 neon high | 投给 neon-task | 平局 |
|---|---:|---:|---:|
| `neon-task` ×3（30 票） | 27 | 1 | 2 |
| `neon` ×3（30 票） | 28 | 1 | 1 |
| `helium-task` ×2（20 票） | 18 | 2 | 0 |
| `helium-high` ×2（20 票） | 18 | 2 | 0 |

四组评委在 T1–T6、T8、T9 八道推理/算法/审计/设计题上给出 **80/80 全票**给 `neon high`；唯一逆转项为 T10（反模板化专栏随笔），跨家族的 4 位 `helium` 评委全部投给了 `neon-task`，最终 `neon-task` 以 6:4 胜出。

---

## 关键发现

1. **分差最大的环节**：T4 异步限流缓存代理代码审计与重构（+1.75 分）、T6 手写 SVG 3D 遮挡与几何精度（+1.15 分）、T3 加权滑动窗口中位数算法常数优化与对抗测试（+1.00 分）。`neon-task` 在核心方向上大多正确（总均分 8.54，T1/T2/T7/T8 零硬伤），但长链路代码重构与边界收敛上更容易残留次级缺陷。
2. **文风差异**：在 T10 观点写作中，`neon-task` 行文更松弛连贯、工程一线细节更自然，反而压过了结构感更重的 `neon high`。
3. **耗时权衡**：实测 `neon-task` 并行跑完 10 题约 2–4 分钟且零超时；`neon high` 思考深度更重，并发队列下耗时长出一个数量级。日常高频编码与写作优先用 `neon-task`，复杂代码审计、系统架构、高难度算法和精密推理切 `neon high` 收益最明显。

---

## 仓库结构与复现

```text
.
├── index.html             # GitHub Pages 交互式评测展示页
├── tasks.json             # 10 道评测题目原文
├── outputs/
│   ├── neon-high/         # neon high 原始作答 (T1–T10)
│   └── neon-task/         # neon-task 原始作答 (T1–T10)
├── demos/                 # 从 T5/T6 提取的可运行 HTML 与 SVG
├── votes/                 # 10 位盲审评委原始投票 JSON
├── data/
│   ├── secret_mapping.json # 本轮随机盲审 A/B 映射表
│   └── final_results.json  # 解盲汇总统计与评委理由
└── scripts/
    ├── prepare_blind.py   # 随机打乱 A/B 生成匿名盲审卷
    ├── run_judge.py       # 逐题断点保存 + 重试盲审脚本
    └── tally_votes.py     # 解盲计分与汇总脚本
```

本地重新验证统计结果：

```bash
python scripts/tally_votes.py
```
