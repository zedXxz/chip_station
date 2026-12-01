# 芯站专家知识库索引

> 本知识库由 2026-10-25 联网检索整理而来，收录数字后端周边软件与脚本工具的公开教程要点。
> **使用约定：回答中涉及下列软件时，须标注软件功能**（格式：`软件名（功能：…）`）。

| 文件 | 软件功能标注 |
|---|---|
| [innovus.md](innovus.md) | Cadence Innovus（功能：数字后端布局布线与时序实现平台——init_design 导入 / floorplan / 电源规划 / placement / CCOpt 时钟树综合 / NanoRoute 布线 / optDesign 时序优化 / ECO） |
| [calibre.md](calibre.md) | Siemens Calibre（功能：版图物理验证签核——DRC 设计规则检查 / LVS 版图原理图一致性 / xRC 寄生参数提取 / PERC 电气规则 / metal fill） |
| [skipper.md](skipper.md) | Synopsys Skipper（功能：超大规模 GDS/OASIS 版图查看与编辑——chip-finishing 阶段的数据检查、LVL 对比、DRC 结果反标、IP merge） |
| [redhawk.md](redhawk.md) | ANSYS RedHawk / RedHawk-SC（功能：电源完整性签核——静态/动态 IR 压降、电迁移 EM 分析、PDN 等效电阻、3DIC 热电耦合） |
| [shell.md](shell.md) | Linux Shell / grep·sed·awk（功能：命令行环境与日志/报告文本批处理） |
| [python-tcl.md](python-tcl.md) | Python（功能：报告解析、数据处理、回归与流程自动化）；Tcl（功能：EDA 工具内建脚本语言，驱动 Innovus/Calibre 等工具流程） |

## 检索日期与来源类型
- 检索日期：2026-10-25（innovus.md 为 2026-11-14 新增；qa-references/ 为 2026-11-29 新增）
- 来源类型：Cadence/官方手册公开摘录、高校实验教程、CSDN/微信公众号技术专栏、pdVerse 等 PD 工程师社区
- 注意：各来源对应工具版本不同，引用时注意版本前提；不确定处须向用户说明。

## 问答参考来源库 `qa-references/`（2026-11-29）

由《芯片后端问答参考来源汇总》（119 个问题 / 508 条引用 / 389 个去重网址）整理而来，合并重复与镜像后 **375 条**，按芯站全流程阶段表分为 16 类。索引见 [qa-references/README.md](qa-references/README.md)，机器可读版为 `qa-references/qa-references.json`。

| 文件 | 分类 | 条目数 |
|---|---|---|
| [01-init-data-prep.md](qa-references/01-init-data-prep.md) | 数据准备与初始化 | 16 |
| [02-floorplan.md](qa-references/02-floorplan.md) | Floorplan 规划 | 19 |
| [03-powerplan-ir-em.md](qa-references/03-powerplan-ir-em.md) | 电源规划与 IR/EM | 17 |
| [04-placement-congestion.md](qa-references/04-placement-congestion.md) | Placement 与拥塞 | 11 |
| [05-cts.md](qa-references/05-cts.md) | CTS 时钟树综合 | 16 |
| [06-routing.md](qa-references/06-routing.md) | Routing 布线 | 29 |
| [07-sta-constraints.md](qa-references/07-sta-constraints.md) | 时序约束与 STA | 48 |
| [08-timing-closure-eco.md](qa-references/08-timing-closure-eco.md) | 时序收敛与 ECO | 29 |
| [09-hier-lef-abstract.md](qa-references/09-hier-lef-abstract.md) | 层次化与 LEF 抽象 | 32 |
| [10-pv-drc-lvs-pex.md](qa-references/10-pv-drc-lvs-pex.md) | 物理验证 DRC/LVS/PEX | 18 |
| [11-extraction-signoff.md](qa-references/11-extraction-signoff.md) | 寄生提取与签核衔接 | 20 |
| [12-gds-tapeout.md](qa-references/12-gds-tapeout.md) | GDS Out 与 Tapeout | 15 |
| [13-low-power-power.md](qa-references/13-low-power-power.md) | 低功耗与功耗分析 | 15 |
| [14-errors-runtime.md](qa-references/14-errors-runtime.md) | 报错消息与运行环境 | 18 |
| [15-scripts-commands.md](qa-references/15-scripts-commands.md) | 脚本与命令参考 | 42 |
| [16-flow-overview-basics-ip.md](qa-references/16-flow-overview-basics-ip.md) | 流程总览、基础概念与 IP | 30 |

- 每条结构：标题 / 分类 / 标签（关键词）/ 摘要 / 关键要点 / 原文链接（含镜像）/ 引用问题（含原问题标题）/ 可信度。
- 摘要与要点来自原汇总的标题标注与引用问题上下文，未重新抓取原文；只用于定位出处，文章细节须打开原文链接核对。
- 标「⚠ 含 AI 生成内容，需实测」或「⚠ 含未核实命令」的条目不得作为命令参数依据。
