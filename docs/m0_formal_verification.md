# M0 形式化判定回路：本机首个已编译验证产物

> 对象：[proof-kernel-m0](https://github.com/YIMENGLAOSHI/proof-kernel-m0) @ `6edcead`。
> 结论：在**本机**（Lean 4.37.1，x86_64-w64-windows-gnu）编译通过，判定定理公理集为空。
> 口径：按本仓库 README 的规则，只有看到定理名与编译结果才写“已证明”——本文两者都给。

## 1. 做了什么

一条最小闭环：证书（Z 上带符号边界矩阵 + 候选秩/Betti）→ Python 独立预筛
（`fractions` 精确 ℚ 消元）→ **Lean 内核重算并裁决**（`rfl`/`decide`，无 mathlib、无 `sorry`、
无 `native_decide`）→ 阴性对照（3 条被篡改伪定理必须逐条编译失败）。

## 2. 已验证的判定（定理名逐一列出）

| 判定 | 定理名 | 结果 |
|---|---|---|
| S² 三角剖分（四面体）复形条件 | `Tetra.complex_ok` | 内核通过 |
| 内核重算秩 | `Tetra.rank_d1 = 3`，`Tetra.rank_d2 = 3` | 内核通过 |
| Euler–Poincaré `χ = b₀−b₁+b₂ = 2` | `Tetra.euler_poincare` | 内核通过 |
| CDSI 之病反例：真 `b₁=0` 而 `E−V+comp=3` | `Tetra.naive_rule_refuted : 0 ≠ 3` | **内核盖章的反例** |
| RP² 换系数域（挠检测） | `RP2F3.rule_swap_detected : b₁(𝔽₂)=1 ≠ b₁(𝔽₃)=0` | 内核通过 |
| 病规则通过单例测试的机制留档 | `RP2F2.naive_rule_coincides` | 内核通过 |
| 阴性对照 N1/N2/N3 | `lean/Tamper.lean` 三条伪定理 | 全部被拒（行号命中） |

`#print axioms` 对以上关键定理全部输出 `does not depend on any axioms`。
审计过程发现核心库 `List.getD` 实现引入 `Classical.choice`（经它的一切命题变脏），
已用纯结构递归 `atD` 替代——这条“实现细节级”泄漏正是硬裁判才能抓到的东西。

## 3. 与本仓库缺口的关系

- 对 `interface_gap_conjectures.md`：M0 提供的是**判定基础设施**（秩/同调/公理审计），
  G1–G6 六条缺口的对象（泊松括号分类、约束代数、`R_b` 态射、`d_u`、`c_pred`、`A`）
  **仍未被形式化**，对照表结论不变（0/6 已做到）。
- 对 `ai_lean_landscape.md`：该盘点中的“未验证”口径**继续有效**；M0 验证的是自建复形，
  不是被盘点仓库的声明。

## 4. 可证伪与复现

```bash
git clone https://github.com/YIMENGLAOSHI/proof-kernel-m0
cd proof-kernel-m0 && python3 tools/check.py   # 全绿退出码 0
lean lean/M0.lean                              # 0 error + 六行空公理集
lean lean/Tamper.lean                          # 预期恰好三条 error
```

下一步（该仓库 README 已写明）：M1 独立秩证书（子式见证），M2 反例侧批量闭环，
M3 “换约束规则”生成器。
