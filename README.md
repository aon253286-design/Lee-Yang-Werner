# Lee–Yang zeros on covers of K₃,₄ and Werner-state bounds

AI-assisted research notes, exact computational checks and two Lean 4 algebraic lemmas. These are research drafts. Priority and independent peer review remain open.

## 研究结果

| 问题 | 结论 | 验证范围 |
|---|---|---|
| 等耦合 K₃,₄ 的连通三层覆盖 | 单边三循环接线在所有正耦合下使首零点最大，按接线对称性唯一 | 112 类接线，111 个结式的精确符号检查 |
| 三行分别同权的 K₃,₄ | 同一长循环下，同一顶点移位两条边比一条边更早出现首零点 | 任意循环长度 ≥ 2。Lean 只验证两个代数引理 |
| Werner 端点 | 双侧共同码支撑、最小距离大于码长一半时，给出秩至多二的定量下界 | 包含取等例与边界反例。一般端点问题未解决 |

## 阅读顺序

- [计算辅助证明与分裂覆盖比较](Research-Review.md)
- [高温展开、枚举与证书设计](AI-Math-Physics.md)
- [Werner 端点的码支撑下界](physics/review.md)
- [Lean 源码](review/Split.lean) 与 [命题对应审计](review/translation.md)

[Watanabe 的覆盖猜想](https://arxiv.org/abs/2612.02542) 是第一项研究的出发点。已知的 Werner 局部支撑消去判据见 [Tomar 引理 6.1](https://hexagonmath.org/pdf/2611.00466v1)，仅作背景。

## 复算

Python 3.12，Lean 4.28.0。请保留 Python 的 assert 检查。第一条脚本会从图接线开始再生成数据。已有数据时可跳过该脚本，直接执行后面的核验。

```sh
python -m pip install -r requirements.txt
sh ising/run.sh
(cd ising && python audit.py && python extreme.py)
python review/check.py
python physics/check.py
sh review/lean.sh
```

预期得到 46,466 个连通编码、112 类、161 处内部结式根和 111 个严格极值比较。Lean 的 splitGap 与 threeRows 仅覆盖代数正性。图到矩阵的推导、首零点排序及枚举未在 Lean 中形式化。

欢迎指出反例、遗漏的先行文献或复算差异。请一并给出图接线编码或相关命题及参数。
