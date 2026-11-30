<div align="center">

# Goldbach Research — Lean 4 形式化数学贡献档案

**已通过官方 Clean-room 内核核验并合并至 [`CGandGameEngineLearner/goldbach-proofs`](https://github.com/CGandGameEngineLearner/goldbach-proofs) `main` 分支的公开成果归档**

[English](README.md) · [简体中文](README.zh-CN.md) · [全部 55 笔核验提交索引](CONTRIBUTIONS.md)

[![Lean 4](https://img.shields.io/badge/Lean%204-形式化验证-2F6F4E?style=flat-square&logo=lean&logoColor=white)](https://lean-lang.org/)
[![Leaderboard](https://img.shields.io/badge/Goldbach%20Research-总榜%20Top%2010%20%2F%20519-0A66C2?style=flat-square)](https://www.goldbach.tech/)
[![Points](https://img.shields.io/badge/官方积分-%2B1%2C592%20pts-D97706?style=flat-square)](https://www.goldbach.tech/)
[![Upstream Commits](https://img.shields.io/badge/上游%20main-55%20笔核验提交-1F2937?style=flat-square&logo=github)](https://github.com/CGandGameEngineLearner/goldbach-proofs/commits/main/?author=wessell0)
[![License](https://img.shields.io/badge/License-Apache%202.0-4B5563?style=flat-square)](LICENSE)

</div>

---

## 成果概览

本仓库用于归档我在 **[Goldbach Research](https://www.goldbach.tech/)**（开源形式化数学协作平台，上游仓库 `CGandGameEngineLearner/goldbach-proofs`）上所有**已通过官方权威 Lean 4 洁净环境核验并正式合入 `main`** 的公开成果。每一笔合并提交均经过官方内核级完整检查（零 `sorry`、零 `admit`、零自定义公理）。

- **GitHub 署名账号**：[`@WESSELL0`](https://github.com/WESSELL0)（`wessell0`）
- **官网总榜成绩**：**第 10 名 / 共 519 位贡献者**（All-Time 总榜 **`+1,592` pts**，统计截至 2026-11-30）
- **上游 `main` 正式合并提交**：共 **55 笔**（**17 笔**正式定理/引理证明 + **38 笔**形式化拆题归约），横跨全部 **7 个**研究专题
- **官方提交记录直达**：[`commits/main/?author=wessell0`](https://github.com/CGandGameEngineLearner/goldbach-proofs/commits/main/?author=wessell0)

---

## 代表性高分成果

### 1. 平方稀疏目标 $6t^2 + 4$ 上的双陈素数表示幂次节省例外集（`+916` 分）

- **任务编号**：`L-goldbach-chen-square-targets`
- **Lean 模块**：`Conjectures.Goldbach.ChenSquareTargets`
- **官方合并提交**：[`7d4ae00e`](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/7d4ae00ed603b3530580ed94dd15b9010e2db22d)
- **归档源码**：[`proofs/goldbach/proofs/ChenSquareTargets.lean`](proofs/goldbach/proofs/ChenSquareTargets.lean)

**数学内容**：记 $\text{chen}(p)$ 表示 $p$ 为素数且 $p + 2$ 至多有两个素因子（计重数）。证明存在 $\delta \in (0, 1)$ 与阈值 $T \in \mathbb{N}$，使得对任意 $X \ge T$，在 $[1, X]$ 中使 $6t^2 + 4$ 无法表示为两个陈素数之和的指标 $t$ 至多有 $X^{1 - \delta}$ 个。

```mermaid
flowchart LR
    T1["Task763de5f8<br/>指标与筛选桥接引理"] --> C["Cut7efff205<br/>四前提形式化合流"]
    T2["Task499aafec<br/>容许剩余类检验"] --> C
    T3["Task29b8bb2a<br/>二进覆盖上界"] --> C
    T4["Taskbce67d4a<br/>解析筛法核心输入"] --> C
    C --> R["ChenSquareTargets<br/>+916 分 · 149秒通过内核核验"]
```

---

### 2. 筛法区间 $[10^6, 10^{10}]$ 上的显式切比雪夫 $\psi$ 函数单侧上界（`+673` 分）

- **任务编号**：`L-goldbach-cut-a93f61f6c3eb4d1d76468480`
- **Lean 模块**：`Conjectures.Cuts.Taska93f61f6c3eb4d1d76468480`
- **官方合并提交**：[`79a45b49`](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/79a45b49d2cc05d553937886b5477a94cc3f3156)
- **归档源码**：[`proofs/goldbach/proofs/Taska93f61f6c3eb4d1d76468480.lean`](proofs/goldbach/proofs/Taska93f61f6c3eb4d1d76468480.lean)

**数学内容**：对所有实数 $x \in [10^6, 10^{10}]$，成立显式误差上界：

$$\psi(x) - x \le 0.94 \sqrt{x}.$$

**工程亮点**：在 $[10^6, 10^{10}]$ 上直接组合大型 `decide +kernel` 筛法证书极易触发官方 20 分钟内核重放超时限制。本证明通过零命名空间冲突审计与极简依赖导入（剔除冗余 `import Mathlib` 膨胀），精准拼接轻量级 190 KB 的 `[10^6, 10^8]` 证书（`Task72976370`）与 1,072 行的快速 `(10^8, 10^10]` 证书（`Taskf4668fac`），一次性通过官方洁净环境内核核验。

```mermaid
flowchart LR
    L["Task72976370<br/>10^6 <= x <= 10^8（190 KB）"] --> A["Taska93f61f6<br/>10^6 <= x <= 10^10<br/>+673 分 · 正式通过"]
    H["Taskf4668fac<br/>10^8 < x <= 10^10（1,072 行）"] --> A
```

---

## 七大研究专题贡献分布

| 研究专题 | 正式证明 | 形式化拆题 | 合计 | 源码目录 |
|---|---:|---:|---:|---|
| **哥德巴赫猜想（Goldbach）** | 2 | 3 | **5** | [`proofs/goldbach/`](proofs/goldbach/) |
| **对数秩猜想（Log-Rank）** | 5 | 11 | **16** | [`proofs/log-rank/`](proofs/log-rank/) |
| **孪生素数（Twin Primes）** | 4 | 9 | **13** | [`proofs/twin-primes/`](proofs/twin-primes/) |
| **正方形装箱（Square Packing）** | 4 | 9 | **13** | [`proofs/square-packing/`](proofs/square-packing/) |
| **无三点共线（No-Three-In-Line）** | 1 | 3 | **4** | [`proofs/no-three-in-line/`](proofs/no-three-in-line/) |
| **二次素数（Quadratic Primes）** | 1 | 2 | **3** | [`proofs/quadratic-primes/`](proofs/quadratic-primes/) |
| **Joshi ABC** | 0 | 1 | **1** | [`proofs/joshi-abc/`](proofs/joshi-abc/) |
| **总计** | **17** | **38** | **55** | 完整清单见 [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md) |

---

## 仓库目录结构

```text
.
├── README.md               # 英文主页（含双语导航）
├── README.zh-CN.md         # 简体中文完整说明
├── CONTRIBUTIONS.md        # 全部 55 笔核验提交速查索引（附官方 commit 链接）
├── LICENSE                 # Apache 2.0 开源协议（与上游一致）
└── proofs/
    ├── goldbach/           # 哥德巴赫主证明（+916、+673）与拆题
    ├── log-rank/           # 布尔矩阵秩与单色矩形相关证明及拆题
    ├── twin-primes/        # 孪生素数筛法与素数间距归约
    ├── square-packing/     # 17 正方形装箱排除引理与拆题
    ├── no-three-in-line/   # 格点共线归约
    ├── quadratic-primes/   # n^2 + 1 素因子下界归约
    └── joshi-abc/          # abc 高度不等式拆题
```

---

## 核验与开源合规说明

- 本仓库 `proofs/` 中收录的所有 `.lean` 文件，均严格提取自上游仓库 `CGandGameEngineLearner/goldbach-proofs` `main` 分支中**已公开合并的核验提交**，不包含任何未通过审核的草稿或保密在审文件。
- 如需完整复现内核检查，请克隆上游仓库 [`CGandGameEngineLearner/goldbach-proofs`](https://github.com/CGandGameEngineLearner/goldbach-proofs) 并按 [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md) 中对应的 Lean 模块路径进行编译核验。

## 开源协议

本项目遵循与上游一致的 **Apache License 2.0** 协议，详见 [LICENSE](LICENSE)。
