# ai-lean-math

> [!NOTE]
> **📌 仓库状态** · 🟢 活跃 · `Python` · 最近推送 2026-12-24 · 提交历史见 [commits](https://github.com/YIMENGLAOSHI/ai-lean-math/commits/main) · **地基线 · TOE-SYLVA**
> 🏠 [账户主页](https://github.com/YIMENGLAOSHI) ｜ 🗂 [全目录 garden-index](https://github.com/YIMENGLAOSHI/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/YIMENGLAOSHI/garden-registry)

AI 数学与 Lean 4 生态盘点 + 接口缺口猜想。

本仓库只做两件事：

1. 用 GitHub API 与实际源码统计，盘点 AI 数学/Lean 4 相关仓库的规模、`sorry`/`axiom` 密度与编译声明；
2. 把 TOE-SYLVA ↔ CDSI 接口构造中缺失的字段写成可证伪猜想，并对照上述盘点判断是否已有人做到。

**不在这里做物理仿真。** 索网、分形临界结构、数值复核等内容在 `YIMENGLAOSHI/CDSI`，本仓库不复制、不镜像。

## 结构

```
docs/ai_lean_landscape.md          仓库盘点
docs/interface_gap_conjectures.md  接口缺口猜想
docs/m0_formal_verification.md     M0 形式化判定回路（本机已编译验证）
scripts/fetch_ai_lean_landscape.py 盘点数据采集脚本
data/ai_lean_repos.json            采集结果（2026-12-20）
INDEX.md                           索引与阅读顺序
```

## 口径

- 仓库数据来自 GitHub REST API 与 `codeload` 源码包，不引用新闻描述。
- `sorry`/`axiom` 用 `grep` 统计，含注释与测试文件；口径写在盘点文档第 1 节。
- 本机没有 Lean 工具链，所有“编译”结论均为“未验证”；只有在看到定理名或编译结果时才写“已证明”。
- 2026-12-21 更新：本机已装 Lean 4.37.1，并产出首个经本机编译的判定回路 `YIMENGLAOSHI/proof-kernel-m0`（见 `docs/m0_formal_verification.md`）。这不改变既有盘点文档对被检索仓库的“未验证”口径——M0 验证的是自建复形。

## 复现

```bash
export GH_TOKEN=<token>
python3 scripts/fetch_ai_lean_landscape.py --out data/ai_lean_repos.json
```

脚本只读公开仓库，不写入任何被检索仓库。
