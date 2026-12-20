# INDEX

| 文件 | 内容 | 数据来源 |
|---|---|---|
| [docs/ai_lean_landscape.md](docs/ai_lean_landscape.md) | 四个组织 + 六个基准/语料库的仓库盘点：star、最近提交、Lean 文件数、`sorry`/`axiom`、编译声明、本地验证状态 | GitHub API + 源码包 `grep` |
| [docs/interface_gap_conjectures.md](docs/interface_gap_conjectures.md) | IF1–IF3 六个缺失字段的猜想：对象、依据、差别、判据、计算、被推翻的后果；末尾对照盘点 | 接口文档 + 本轮盘点 |
| [scripts/fetch_ai_lean_landscape.py](scripts/fetch_ai_lean_landscape.py) | 采集脚本：元数据、Lean 文件数、`sorry`/`axiom` 统计 | GitHub REST API |
| [data/ai_lean_repos.json](data/ai_lean_repos.json) | 2026-12-20 的采集结果 | 同上 |

## 阅读顺序

1. 先看盘点文档第 2 节总表，确认哪些仓库有证明、哪些只是题目陈述；
2. 再看缺口猜想末尾的对照表，确认六个缺口是否已有人做到；
3. 需要复核数字时，按盘点文档第 6 节重跑脚本。

## 边界

- 本仓库不包含物理仿真、索网数据或 TOE-SYLVA 源码。
- 接口构造的完整定义在 [CDSI/docs/interface_construction.md](https://github.com/YIMENGLAOSHI/CDSI/blob/main/docs/interface_construction.md)。
