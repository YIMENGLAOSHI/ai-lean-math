# AI 数学 / Lean 4 仓库盘点

> 数据源：GitHub REST API（`/repos/{owner}/{repo}`、`codeload.github.com` 源码包）+ 本地 `grep` 统计。
> 采集日期：2026-12-20。所有数字来自当天实际下载或 API 返回，不引用新闻稿。
> 本机工具链：`lean`、`lake`、`elan` 均不存在（`which` 全部失败），因此**没有在本地编译任何仓库**；"本地验证"一栏统一为“未验证”。

## 1. 统计口径

| 指标 | 口径 |
|---|---|
| Lean 文件数 | `find … -name '*.lean' \| wc -l`，含测试、示例、vendored 依赖 |
| `sorry` 文件数 | 含 `\bsorry\b` 的 `.lean` 文件数，**含注释与测试** |
| `sorry` 次数 | `grep -o '\bsorry\b'` 的总次数 |
| `axiom` 声明 | 行首（允许缩进）为 `axiom name : …` 的行数，只统计声明，不统计引用 |
| 编译声明 | README 是否出现构建徽章/“machine-checked”/`lake build` 说明；另列 CI workflow 数 |
| 本地验证 | 本机无 Lean 工具链，全部“未验证”；有 `lakefile` 的仓库具备可验证条件，但没有执行 |

## 2. 总表

| 仓库 | star | 最近提交 | Lean 文件 | `sorry`（文件/次） | `axiom` 声明 | 编译声明 | 本地验证 |
|---|---:|---|---:|---:|---:|---|---|
| `leanprover-community/mathlib4` | 4,884 | 2026-12-20 | 9,430 | 78 / 354 | 102（`Mathlib/` 内 3） | 52 个 CI workflow；README 要求 `lake exe cache get` | 未验证 |
| `google-deepmind/formal-conjectures` | 1,560 | 2026-12-20 | 2,648 | 2,319 / 6,554 | 1 | README 挂 `build-and-docs.yml` 构建徽章；CI 8 个 | 未验证 |
| `google-deepmind/formal-papers` | 1,673 | 2026-12-11 | 43,527 | 22 / 31 | 12 | README 称 “machine-checked”；CI 2 个 | 未验证 |
| `anthropics/formal-math` | 2,557 | 2026-12-02 | 6,480 | 12 / 564 | 3 | README 称 “Machine-checked”；每个子目录独立 Lake 工程；CI 2 个 | 未验证 |
| `trishullab/PutnamBench` | 275 | 2026-12-08 | 674 | 672 / 1,018 | 0 | 仅声明基准与题目陈述；CI 1 个 | 未验证 |
| `google-deepmind/formal-quantum-computation` | 175 | 2026-11-23 | 67 | 7 / 53 | 0 | Lean 4 库，arXiv:2611.09822；CI 3 个 | 未验证 |
| `openai/miniF2F` | 438 | 2023-08-16 | 3 | 2 / 335 | 0 | 无 CI；仓库已归档；Lean 3 | 未验证 |
| `google-deepmind/formal-imo` | 39 | 2026-04-23 | 262 | 259 / 310 | 0 | 题目陈述，无证明；无 CI | 未验证 |
| `yangky11/miniF2F-lean4` | 77 | 2026-03-25 | 492 | 488 / 488 | 0 | 无 CI；Lean 4 移植 | 未验证 |
| `google-deepmind/miniF2F` | 16 | 2026-04-23 | 4 | 3 / 499 | 0 | 无 CI；Lean 4 修正版 | 未验证 |
| `zhangir-azerbayev/ProofNet` | 132 | 2024-10-14 | 131 | 121 / 2,404 | 0 | README 明确为 Lean 3 旧版，建议用 Lean 4 移植；无 CI | 未验证 |
| `rahul3613/ProofNet-lean4` | 31 | 2025-06-09 | 13 | 11 / 374 | 0 | 无 CI；Lean 4 移植 | 未验证 |
| `lean-dojo/LeanDojo` | 864 | 2026-12-20 | 2 | 1 / 1 | 0 | README 标注已弃用，指向 LeanDojo-v2；CI 2 个 | 未验证 |
| `google-research/math-opt-benchmark` | 8 | 2026-10-12 | 0 | 0 / 0 | 0 | 与 Lean 无关（数学优化基准） | 不适用 |

## 3. 分组织结果

### 3.1 openai

- 仅 `openai/miniF2F` 命中。**已归档**（2023-08-16 后无提交），Lean 3，3 个 `.lean`，`sorry` 335 次，说明它是“题目骨架 + 待证洞”的基准，不是证明库。
- 组织内未检索到 Lean 4 形式化库或定理证明工程仓库。

### 3.2 anthropics

- `anthropics/formal-math`：2,557 star，6,480 个 Lean 文件，README 自述“Machine-checked Lean 4 formalizations published by Anthropic”，每个子目录是独立 Lake 工程，按 Palomar 模板（`Challenge.lean` / `Solution.lean` / `comparator.json`）。
- `sorry` 只有 12 个文件、564 次，`axiom` 3 条；是本次盘点中“证明密度”最高的机构仓库之一。
- 没有单独的 Lean 工具链仓库或基准仓库。

### 3.3 google-deepmind

- `formal-conjectures`：2,648 个 Lean 文件，2,319 个文件含 `sorry`（6,554 次），`axiom` 1 条；README 自述“collection of formalized statements of conjectures”，挂 `build-and-docs.yml` 构建徽章，CI 8 个。它的定位是**猜想陈述库**，不是证明库。
- `formal-papers`：43,527 个 Lean 文件（2.6 GB，含 vendored 依赖），`sorry` 仅 22 个文件（31 次），`axiom` 12 条；README 自述“machine-checked … built on PaperLib”。
- `formal-quantum-computation`：67 个 Lean 文件，量子 Hoare 逻辑，`sorry` 7 个文件（53 次），CI 3 个。
- `formal-imo`：262 个文件，259 个含 `sorry`（310 次），是 IMO 题目陈述，不是解答。
- `miniF2F`（fork）：4 个文件，3 个含 `sorry`（499 次）。
- 另有 `formal-papers-2023/2024/2025/2026/1500s`、`formal-putnam-like` 等按年份/主题拆分的小仓库，结构与 `formal-papers` 同源，未逐仓展开。

### 3.4 google-research

- 以 `lean4`、`formal`、`theorem-proving`、`math` 检索，唯一相关命中是 `math-opt-benchmark`（数学优化，不含 Lean）。**该组织下没有 Lean 4 形式化仓库。**

## 4. 基准与语料库

| 名称 | 实际仓库 | 形态 | 关键读数 |
|---|---|---|---|
| mathlib4 | `leanprover-community/mathlib4` | Lean 4 数学库 | 9,430 文件；`sorry` 78 文件/354 次；`axiom` 102 条（`Mathlib/` 内仅 3 条）；52 个 CI |
| miniF2F | `openai/miniF2F`（归档）、`google-deepmind/miniF2F`、`yangky11/miniF2F-lean4` | 竞赛题基准 | 原版 Lean 3；Lean 4 移植版 488/492 文件含 `sorry` |
| ProofNet | `zhangir-azerbayev/ProofNet`、`rahul3613/ProofNet-lean4` | 本科级形式化基准 | 原版 Lean 3，121/131 文件含 `sorry`；Lean 4 移植 11/13 |
| PutnamBench | `trishullab/PutnamBench` | 竞赛题基准 | 674 文件，672 含 `sorry`（1,018 次），即“题目+待证” |
| FormalConjectures | `google-deepmind/formal-conjectures` | 猜想陈述库 | 2,648 文件，2,319 含 `sorry`（6,554 次） |
| LeanDojo | `lean-dojo/LeanDojo` | 数据抽取/交互工具 | 仅 2 个 `.lean`；README 标注弃用，指向 LeanDojo-v2 |

## 5. 能得出与不能得出的结论

**能得出**：

1. 四个组织中，只有 anthropics 与 google-deepmind 有成规模的 Lean 4 形式化仓库；openai 只有归档的 Lean 3 基准；google-research 没有。
2. 基准类仓库（miniF2F、ProofNet、PutnamBench、formal-imo、formal-conjectures）普遍以 `sorry` 为“待证洞”，`sorry` 密度高不代表证明失败，而代表**题目陈述**；不能把它们计入“已证明定理”。
3. 证明密度最高的是 `anthropics/formal-math`（12/6,480 文件含 `sorry`）与 `google-deepmind/formal-papers`（22/43,527）。
4. mathlib4 仓库级 `axiom` 102 条，但 `Mathlib/` 主库仅 3 条；其余多在测试/示例目录，统计时必须分开报。

**不能得出**：

1. 不能根据 README 的“machine-checked”推断全部定理已编译；本机无工具链，未逐仓 `lake build`。
2. 不能把 `sorry` 次数当作“未证明定理数”；一个文件可含多个 `sorry`，且注释里的 `sorry` 也被计入。
3. 不能把 star 数当作质量指标；`openai/miniF2F` 已归档，`LeanDojo` 已弃用。

## 6. 复现

```bash
export GH_TOKEN=<token>
python3 scripts/fetch_ai_lean_landscape.py --out data/ai_lean_repos.json
```

脚本逻辑：对固定仓库列表调用 `/repos/{owner}/{repo}` 取 star、`pushed_at`、`archived`；下载 `codeload` 源码包到临时目录；用 `find`/`grep` 统计 Lean 文件、`sorry`、`axiom`；不执行 `lake build`，因此输出中 `locally_verified` 一律为 `false`。
