<div align="center">

# 面向协作解析数论与组合猜想的 Lean 4 机器核验贡献

### *证明合流、内核重放预算优化与形式化拆题归约（论文 + 源码 + 溯源档案）*

**作者：** 王祎晗（Yihan Wang），西安交通大学管理学院（GitHub：[`@WESSELL0`](https://github.com/WESSELL0)） · **日期：** 2026 年 12 月 6 日 · **MSC 2020：** `11P32`, `11N32`, `68V20`, `11N05`, `11N36`, `15A03`, `05B40`

[English](README.md) · [简体中文导读](README.zh-CN.md) · [学术项目主页](https://wessell0.github.io/goldbach-lean4-contributions/) · [下载主论文 PDF](https://github.com/WESSELL0/goldbach-lean4-contributions/releases/download/paper-latest/paper.pdf) · [下载 Red-A 独立报告 PDF](https://github.com/WESSELL0/goldbach-lean4-contributions/releases/download/paper-latest/red-a-report.pdf) · [工程实战手册](PLAYBOOK.md) · [开源预检工具集](toolkit/) · [全部 56 笔提交索引](CONTRIBUTIONS.md)

[![Project Page](https://img.shields.io/badge/学术主页-GitHub%20Pages-1D4ED8?style=flat-square&logo=githubpages&logoColor=white)](https://wessell0.github.io/goldbach-lean4-contributions/)
[![Paper PDF](https://img.shields.io/badge/主论文-下载%20PDF-B91C1C?style=flat-square&logo=adobeacrobatreader&logoColor=white)](https://github.com/WESSELL0/goldbach-lean4-contributions/releases/download/paper-latest/paper.pdf)
[![Red-A Report](https://img.shields.io/badge/Red--A%20独立报告-下载%20PDF-991B1B?style=flat-square&logo=adobeacrobatreader&logoColor=white)](https://github.com/WESSELL0/goldbach-lean4-contributions/releases/download/paper-latest/red-a-report.pdf)
[![Build Paper](https://github.com/WESSELL0/goldbach-lean4-contributions/actions/workflows/build-paper.yml/badge.svg)](https://github.com/WESSELL0/goldbach-lean4-contributions/actions/workflows/build-paper.yml)
[![Lean 4](https://img.shields.io/badge/Lean%204-零%20sorry%20%7C%20仅标准公理-2F6F4E?style=flat-square&logo=lean&logoColor=white)](provenance/metadata.json)
[![Quadratic Primes](https://img.shields.io/badge/Quadratic%20Primes-%236%20%2F%2066%20(1%2C126%20pts)-0A66C2?style=flat-square)](https://www.goldbach.tech/)
[![Goldbach Points](https://img.shields.io/badge/Goldbach%20分站-1%2C592%20pts-D97706?style=flat-square)](https://www.goldbach.tech/)
[![Upstream Commits](https://img.shields.io/badge/上游%20main-56%20笔核验提交-1F2937?style=flat-square&logo=github)](https://github.com/CGandGameEngineLearner/goldbach-proofs/commits/main/?author=wessell0)
[![License](https://img.shields.io/badge/License-Apache%202.0-4B5563?style=flat-square)](LICENSE)

</div>

---

## 摘要（Abstract）

本仓库以标准美国数学会 **`amsart` 论文格式**（主论文 [`paper/main.tex`](paper/main.tex) 与 `RedAForcedCompositeLargeFactor` 独立技术报告 [`paper/red-a-report.tex`](paper/red-a-report.tex)，均由 GitHub Actions 自动编译发布）系统整理并归档了我在 **[Goldbach Research](https://www.goldbach.tech/)**（上游仓库 [`CGandGameEngineLearner/goldbach-proofs`](https://github.com/CGandGameEngineLearner/goldbach-proofs)）上全部 **56 笔已通过官方 Clean-room Lean 4 内核核验并正式合入 `main`** 的公开成果，涵盖 **18 笔完整定理证明** 与 **38 笔形式化拆题归约**，横跨全部 7 个研究专题（**Quadratic Primes 分站总榜第 6 名 / 66 人，1,126 pts**；**Goldbach 分站 1,592 pts**，2026-11-30 峰值第 10 名 / 519 人；注：平台各研究专题分站独立计分排名）。

所有形式化证明均零 `sorry`、零 `admit`、零自定义公理，仅依赖 Lean 4 标准基础公理（`propext`、`Classical.choice`、`Quot.sound`），并附带完整的机器可读溯源清单（[`provenance/formalization.yaml`](provenance/formalization.yaml) 与 [`provenance/metadata.json`](provenance/metadata.json)）。

---

## 核心主结果与定理-代码锚定表

### 代表性高分主定理

| 论文编号 | 数学陈述 | Lean 4 精确声明 | 积分 | 官方合并提交 |
|---|---|---|---:|---|
| **Theorem 2.1** *(二次素数)* | 存在 $X_0 \ge 3$，对所有 $X \ge X_0$ 且一致地对任意 $1 \le d \le \log(2+X)$、$r < d^2$、$d^2 \mid r^2+1$，存在奇数 $n \in (X, 2X]$ 满足 $n \equiv r \pmod{d^2}$ 及素数 $p \mid n^2+1$ 使 $n^{1323} < p^{1000}$ | `Conjectures.QuadraticPrimes.RedAForcedCompositeLargeFactor`（15,857 行） | **`+1,114`** | [`ff25fed9`](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/ff25fed9b65c0043b519e313b27b34270da892d4) |
| **Theorem 3.1** *(哥德巴赫)* | 存在 $\delta\in(0,1)$ 与 $T\in\mathbb{N}$，对所有 $X \ge T$，在 $[1, X]$ 中使 $6t^2+4$ 不能表为两陈素数之和的指标至多 $X^{1-\delta}$ 个 | `Conjectures.Goldbach.ChenSquareTargets` | **`+916`** | [`7d4ae00e`](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/7d4ae00ed603b3530580ed94dd15b9010e2db22d) |
| **Theorem 3.2** *(哥德巴赫)* | 对所有实数 $x \in [10^6, 10^{10}]$，成立显式切比雪夫单侧上界 $\psi(x) - x \le 0.94\sqrt{x}$ | `Conjectures.Cuts.Taska93f61f6c3eb4d1d76468480` | **`+673`** | [`79a45b49`](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/79a45b49d2cc05d553937886b5477a94cc3f3156) |

#### 证明依赖与工程架构

```mermaid
flowchart LR
    B["LpfBaseline（上游库）<br/>Merikoski / DIF 筛法 + 切换证书"] --> P1["Part1: 模 2d² 剩余类根结构"]
    P1 --> P2["Part2: 一致剩余类 Chebyshev 下界"]
    P1 --> P3["Part3: AbsCountFamily 筛法 + 统一短带"]
    P1 --> P4["Part4: 一致 Type I（Möbius + Γ₀）"]
    P1 --> P5["Part5: 一致 Type II（CRT + Cauchy-Schwarz）"]
    P2 --> P6["Part6: Skolem 对角化收尾<br/>RedAForcedCompositeLargeFactor · +1,114分"]
    P3 --> P6
    P4 --> P6
    P5 --> P6
```

```mermaid
flowchart LR
    T1["Task763de5f8（87行）"] --> C["Cut7efff205<br/>四前提形式化合流"]
    T2["Task499aafec（27行）"] --> C
    T3["Task29b8bb2a（26行）"] --> C
    T4["Taskbce67d4a（37,178行）"] --> C
    C --> R["ChenSquareTargets<br/>Theorem 2.1 · +916分（149秒核验）"]
```

```mermaid
flowchart LR
    L["Task72976370<br/>10^6 <= x <= 10^8（190 KB）"] --> A["Taska93f61f6<br/>Theorem 2.2 · +673分<br/>极简依赖零冲突拼接"]
    H["Taskf4668fac -> Task62a7d6af<br/>10^8 < x <= 10^10（1,072行）"] --> A
```

### 其余 6 大专题独立证明与形式化归约（15 笔独立证明 + 38 笔拆题）

| 研究专题 | 正式证明 | 形式化拆题 | 主要数学内容 | 归档目录 |
|---|---:|---:|---|---|
| **哥德巴赫猜想（Goldbach）** | 2 | 3 | 平方稀疏双陈例外集（`+916`）、$[10^6, 10^{10}]$ 显式 $\psi$ 上界（`+673`） | [`proofs/goldbach/`](proofs/goldbach/) |
| **对数秩猜想（Log-Rank）** | 5 | 11 | 布尔补矩阵秩界 `rank(J-M) <= rank(M)+1`；有界秩（$\le 100$）与有界列（$\le 1000$）单色矩形与覆盖界 | [`proofs/log-rank/`](proofs/log-rank/) |
| **孪生素数（Twin Primes）** | 4 | 9 | 4 笔高次素数幂污染 $o(X)$ 渐近上界（涵盖 $\Lambda(n)\Lambda(n+2)$、$6n\pm 1$ 与间距 2/4，每篇 219–254 行） | [`proofs/twin-primes/`](proofs/twin-primes/) |
| **正方形装箱（Square Packing）** | 4 | 9 | 17 单位正方形 $90^\circ$ 规范朝向、象限反射对称与中心距下界 $\|c_i - c_j\|^2 \ge 1$ | [`proofs/square-packing/`](proofs/square-packing/) |
| **无三点共线（No-Three-In-Line）** | 1 | 3 | 整点网格贪心删点引理：$|T| \le |S| + \tau(T)$ | [`proofs/no-three-in-line/`](proofs/no-three-in-line/) |
| **二次素数（Quadratic Primes）** | 2 | 2 | 一致剩余类大素因子定理 `RedAForcedCompositeLargeFactor`（`+1,114`，15,857 行）；光滑因子除数和上界 | [`proofs/quadratic-primes/`](proofs/quadratic-primes/) |
| **Joshi ABC** | 0 | 1 | 平衡区间乘法 $abc$ 界形式化拆题 | [`proofs/joshi-abc/`](proofs/joshi-abc/) |
| **总计** | **18** | **38** | **合计 56 笔上游 `main` 核验提交** | [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md) |

---

## 开源预检工具集与工程实战手册（`toolkit/` & `PLAYBOOK.md`）

我们将 56 笔零违纪（`strikes: 0`）提交背后的 Lean 4 内核预算评估与预检流程封装为了一份实战指南 **[`PLAYBOOK.md`](PLAYBOOK.md)** 与 3 个零第三方依赖的 Python 3 审计脚本（位于 [`toolkit/`](toolkit/)），可直接复用于其他 Lean 4 / Goldbach Research 贡献：

| 工具脚本 | 功能说明 | 示例命令 |
|---|---|---|
| [`toolkit/guard_check.py`](toolkit/guard_check.py) | 拦截 `sorry`/`admit`、自定义 `axiom`、`native_decide`、`maxHeartbeats`、`import Mathlib` 及 `a%b` 写法陷阱 | `python3 toolkit/guard_check.py path/to/Proof.lean` |
| [`toolkit/overlap_audit.py`](toolkit/overlap_audit.py) | 审计传递导入闭包中的全限定声明冲突，并统计 `decide +kernel` 次数以预估 20 分钟洁净室内核重放预算 | `python3 toolkit/overlap_audit.py --lean-root ../goldbach-proofs/lean ModA.lean ModB.lean` |
| [`toolkit/cut_scanner.py`](toolkit/cut_scanner.py) | 扫描 `research/gaps.json` 与 `lean/Conjectures/Cuts/`，定位仅剩 0–1 个未证前提的临界拆题节点 | `python3 toolkit/cut_scanner.py ../goldbach-proofs --max-open 1` |

---

## AI 溯源、公理审计与诚实归属声明

- **权威核验与公理边界**：所有 `.lean` 源码均原样提取自 `CGandGameEngineLearner/goldbach-proofs` `main` 分支已通过官方洁净环境 CI 的公开提交，零 `sorry`、零 `admit`、零自定义公理、账号零违纪记录（`strikes: 0`）。
- **透明 AI 披露与上游致谢**：本批成果在人类主导的 AI 形式化工作流（Antigravity / Gemini 与 Codex）下完成并署名 `@wessell0`。论文与 [`provenance/metadata.json`](provenance/metadata.json) 严格区分：
  - 其余 6 大专题的 **15 笔独立证明** 与全部 **38 笔形式化拆题归约** 为基于 Mathlib 的自包含开发；
  - 二次素数主定理 `RedAForcedCompositeLargeFactor`（15,857 行，`+1,114` 分）建立在上游 `Conjectures.QuadraticPrimes.LpfBaseline` 的 Merikoski / Deshouillers–Iwaniec–Friedlander 筛法与自守谱大筛框架之上；哥德巴赫两项主定理（Theorem 3.1 与 Theorem 3.2）在合流与内核预算优化过程中复用了上游社区已核验的筛法/解析证书（`Cut7efff205`、`Taskbce67d4a`、`Task72976370`、`Task62a7d6af`、`Taskf4668fac`）；所有导入上游模块的底层学术功劳归属对应上游贡献者。

---

## 引用格式（BibTeX / `CITATION.cff`）

可直接点击仓库右侧 **Cite this repository**，或使用以下 BibTeX：

```bibtex
@misc{wang2026goldbach,
  author       = {Wang, Yihan},
  title        = {Machine-Verified Lean 4 Contributions to Collaborative Analytic Number Theory and Combinatorics: Proof Assembly, Kernel-Budget Optimization, and Formal Reductions},
  year         = {2026},
  month        = dec,
  howpublished = {\url{https://github.com/WESSELL0/goldbach-lean4-contributions}},
  note         = {School of Management, Xi'an Jiaotong University. Preprints and 56-commit Lean 4 archive verified on CGandGameEngineLearner/goldbach-proofs (main)}
}
```

## 开源协议

本项目沿用与上游一致的 **Apache License 2.0** 协议，详见 [LICENSE](LICENSE)。
