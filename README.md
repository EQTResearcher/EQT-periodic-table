# 第二张周期表 · The Second Periodic Table
### 配套代码与数据 · Companion code and data

本仓库是科普书《**第二张周期表：用频率轴重排宇宙的力与物质**》的配套资源，
提供书中那张「能量子·质量子周期表」所需的全部材料，供任何人**复算、核对、运行、扩展**。

This repository accompanies the popular-science book *The Second Periodic Table:
Reordering the Universe's Forces and Matter Along a Frequency Axis*. It contains
everything you need to **reproduce, check, run, and extend** the Energon & Masson
periodic tables described in the book.

仓库地址 / Repository: https://github.com/EQTResearcher/EQT-periodic-table

> 本书第六章的核心承诺：这张表的可信度不靠作者拍胸脯，而靠**任何人都能重复、能检查**
> 的方法。这个仓库就是这个承诺的兑现。**若此处数字与书中不符，以重算结果为准。**
>
> The book's core promise (Chapter 6): the table's credibility rests not on the author's
> say-so but on a method **anyone can repeat and check**. If a number here disagrees with
> the book, the recomputed value wins.

---

## 仓库内容 / What's inside

```
EQT-periodic-table/
├── eqt_table.html                  交互式周期表（浏览器直接打开，离线可用）
│                                   Interactive table (open in any browser, offline)
├── code/
│   ├── compute_frequencies.py      从 PDG 质量重算每一个等效频率（对应附录 B）
│   │                               Recompute every equivalent frequency from PDG masses
│   ├── make_table_vertical_en.py   生成 6×9 竖版图（英文）/ vertical table (English)
│   ├── make_table_vertical_cn.py   生成 6×9 竖版图（中文）/ vertical table (Chinese)
│   └── make_table_landscape_cn.py  生成横版图（中文）/ landscape table (Chinese)
├── data/
│   ├── particles_en.json           粒子数据（英文标签）/ particle data, English
│   └── particles_cn.json           粒子数据（中文标签）/ particle data, Chinese
├── figures/
│   ├── table_vertical_6x9_en.svg   可缩放矢量图 / print-ready vector figures
│   ├── table_vertical_6x9_cn.svg
│   └── table_landscape_cn.svg
├── requirements.txt
└── LICENSE
```

## 快速开始 / Quick start

**只想看表？** 用任意浏览器打开 `eqt_table.html`，无需安装、无需联网。
**Just want to explore?** Open `eqt_table.html` in any browser. No install, no internet.

**想自己核对数字？ / Verify the numbers yourself:**
```bash
cd code
python3 compute_frequencies.py
```
用 **ƒ = mc²/h** 从权威质量重算每一个等效频率，可与书中附录 A 逐一比对。
Recomputes every equivalent frequency from authoritative masses; compare to Appendix A.

**想重新生成图？ / Regenerate the figures:**
```bash
cd code
pip install -r ../requirements.txt
python3 make_table_vertical_en.py
```

## 唯一的公式 / The one formula

```
ƒ = mc² / h
```
把普朗克 `E = hƒ` 与爱因斯坦 `E = mc²` 接起来，任何有质量的粒子都对应频率轴上一个确定的点。
质量取自 PDG 2024，物理常数取 CODATA 精确定义值。

Combine Planck's `E = hƒ` with Einstein's `E = mc²`: any particle with mass maps to one
definite point on the frequency axis. Masses from PDG 2024; constants are CODATA defined values.

## 数据来源 / Data provenance

- **质量 Masses**: Particle Data Group (PDG) 2024（中微子取上限 / neutrinos as upper limits）
- **常数 Constants**: CODATA — `h = 6.62607015e-34 J·s`, `c = 299792458 m/s`, `1 eV = 1.602176634e-19 J`
- 频率全部由程序**计算**得出，绝不手填 / frequencies are computed, never hand-typed.

## 参与改进 / Contributing

EQT 不要你**相信**它，它要你**检验**它。发现错误、质量更新、或更好的画法？欢迎提 issue 或 PR。
**证伪某个具体主张，也是贡献，而非冒犯。**

EQT does not ask you to *believe* it — it asks you to *test* it. Found an error or a better
approach? Open an issue or pull request. Disproving a specific claim is a contribution.

## 协议 / License

MIT License — 可自由使用、修改、分享。See `LICENSE`.
