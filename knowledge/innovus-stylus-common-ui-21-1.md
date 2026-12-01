# Innovus 21.1 Block Implementation with Stylus Common UI 知识库索引

**软件功能标注：Cadence Innovus（功能：数字后端布局布线与时序实现——设计导入、floorplan、电源规划、placement、MMMC、RC 提取与时序分析、PPA 优化、CCOpt、NanoRoute、ECO、验证与数据输出）**

> 整理日期：2026-11-23  
> 原始资料：`InnovusBlkStylus_21_1.secured.lect(1).pdf`，Cadence Course Version 21.1，Lecture Manual Revision 1.0，2021-06-04。  
> 资料范围：697 个 PDF 文件页，26 个 Module；正文印刷页码与 PDF 文件页序相差 4 页，即 **PDF p.N = 印刷页 + 4**。  
> 内容性质：按原目录整理的中文知识卡，不替代对应版本的 Innovus User Guide / Text Command Reference。保留原 Module 编号、英文术语、命令与菜单入口；不大段复制原文。  
> 使用限制：原资料带有 Cadence 版权及分发限制，本知识库仅用于用户本地专家检索与内部学习，不应作为公开资料重新分发。

## 1. 适用范围与溯源规则

### 1.1 本资料明确覆盖

- **Innovus 21.1 Stylus Common UI**，课程明确说明全部内容基于 **Stylus Common UI、Flowkit 和 Metrics**。[PDF p.21]
- 设计数据以 **LEF/DEF flow 与 Innovus database format** 为主；本课程不以 **OpenAccess (OA) database format** 为主，OA 主要用于 mixed-signal designs。[PDF p.35]
- Block implementation 全流程：设计导入、环境定制、对象选择、高亮与 floorplan，到 power planning/routing、placement、scan、early global route、MMMC、RC/timing、PPA、clock tree、detail route、wire editing、SI、metal fill、verification、ECO、write-out、advanced nodes、database access 和 Stylus Flow Generation。
- 详细笔记中的 `[PDF p.N]` 均指原 PDF 的文件页序，不是印刷页码；印刷页码另在目录索引中保留。

### 1.2 不应直接外推

- 不把本卡的 GUI 菜单、默认行为、命令选项或许可证规则未经验证套到其他 Innovus 版本。
- 不把 Stylus Common UI 与 Legacy UI 的命令、属性或脚本混在同一个可直接运行的代码块中。
- 不根据“下划线/驼峰”外观机械判断 UI；同一功能必须依据对应版本文档或模式内 `help` 核实。
- `read_db` 可读取在 Legacy 或 Stylus mode 中保存的数据库，这一原文说明**不等于**两套 UI 的所有命令、属性和流程均可互换。[PDF p.27]
- 原 PDF 的界面截图和示意图未全部转写；仅靠图形才能确认的字段、布局或状态，应回到所列 PDF 页核对，不凭经验补写。

## 2. Stylus Common UI 的核心特性（原文明确）

1. **Synthesis-to-signoff 一致性**：在 Genus Synthesis、Innovus Place & Route、Tempus Signoff 间提供一致的 commands、objects、reports、metrics 和 flows。[PDF p.17]
2. **复用与交换**：支持 script reuse、core commands 的一致行为、相近的关键报告与 metrics 格式，并通过 common objects/commands 改善产品间数据交换。[PDF p.17]
3. **统一访问与初始化**：使用 `get_db` / `set_db` 访问对象，统一 initialization 与 MMMC settings、commands/attributes、startup files/reference flows，以及 `report_timing` 和 unified metrics。[PDF p.19]
4. **Flow Generation**：覆盖 verification、synthesis、test、place and route、signoff，支持 high performance cores 与 mixed signal blocks；标准化 design inputs，允许定制 tool settings/versions，并以 central metrics 支持迭代、结果比较和 debug。[PDF p.18]
5. **Flow Capture and Automation**：统一 commands、reports/logs、initialization、database access 与 GUI，并通过 flow process、tool directives、design inputs 捕获和部署数字实现流程。[PDF p.20]

## 3. Common UI 与 Legacy UI：原文边界及后续对比规则

### 3.1 原 PDF 明确说明的差异

| 项目 | Stylus Common UI（本资料，21.1） | Legacy UI（原资料仅给出的边界） | 来源 |
|---|---|---|---|
| 启动 | `innovus -stylus` | 不带 `-stylus` 启动，即 `innovus`，进入 legacy-mode | [PDF p.21] |
| 模式检查 | Innovus prompt 中运行 `is_common_ui_mode`；Stylus mode 返回 `1` | 原文此处未给出 Legacy 返回值或其他检查命令 | [PDF p.21] |
| 命令与界面 | 本课程全部使用 Stylus Common UI、Flowkit、Metrics | 原文明确指出具有不同的 command structure 和 user interface，但未在本课程展开 | [PDF p.21] |
| 数据访问 | `get_db` / `set_db`，统一对象与属性访问 | 本课程未系统讲 Legacy 数据访问；不得据此自动推断任何 `dbGet`/`dbSet` 映射（这些命令名不是本 PDF 的教学内容） | [PDF p.19; p.21] |
| 数据库恢复 | `read_db <database>` 可恢复设计数据 | 同一 `read_db` 说明包含“可读取在 legacy 或 Stylus mode 保存的数据库” | [PDF p.27] |

### 3.2 芯站后续回答的强制对比规则

当问题涉及**同一功能在 Common UI 与 Legacy UI 中的不同命令入口、GUI 入口、交互方式、默认行为或副作用**时，必须在主答案之外单独列出对比，不得只给一句“写法不同”。推荐格式：

| 功能/场景 | Common UI 入口与行为（注明版本） | Legacy 入口与行为（注明版本） | 交互/行为差异与迁移注意 | 来源 |
|---|---|---|---|---|

执行要求：

1. 先确认 Innovus 版本和当前模式；无法确认时，主脚本只按一种 UI 给出，并说明前提。
2. Common UI 结论优先检索本索引及对应 Module 笔记；Legacy 结论检索 `knowledge/innovus.md` 或对应版本官方资料，不能反向猜测。
3. 若只有一侧经过资料核实，另一侧写“未核实”，不得为了表格完整而编命令、选项或菜单。
4. 对 GUI 操作，分别列出菜单路径、form/tab、选择或应用动作；对 Tcl 操作，分别给出独立代码块，不混写。
5. 除语法外，还要比较默认行为、对象/属性作用域、数据库状态、时序或物理副作用，以及是否影响后续 signoff。
6. `eval_legacy`、自动迁移工具或社区对照表（均非本 PDF 内容）若被引用，必须注明来源、版本和过渡性质，不能当作本 PDF 的内容。

## 4. 原目录结构、页码与知识文件映射

> “印刷页”保留原 PDF 目录页码；“PDF 页”用于本知识库引用定位。Lab 名称保留在对应 Module 的详细笔记中。

| Module | 原英文标题 | 印刷页 | PDF 页 | 详细笔记 |
|---|---|---:|---:|---|
| 1 | About This Course | 3 | 7 | `innovus-stylus-common-ui-21-1/m01-m05.md` |
| 2 | Innovus Implementation System with Stylus Common UI Overview | 11 | 15 | `innovus-stylus-common-ui-21-1/m01-m05.md` |
| 3 | Design Import and Customizing the Innovus Implementation System Environment | 28 | 32 | `innovus-stylus-common-ui-21-1/m01-m05.md` |
| 4 | Selecting and Highlighting Objects in the Design | 51 | 55 | `innovus-stylus-common-ui-21-1/m01-m05.md` |
| 5 | Floorplanning the Design | 62 | 66 | `innovus-stylus-common-ui-21-1/m01-m05.md` |
| 6 | Planning Power | 114 | 118 | `innovus-stylus-common-ui-21-1/m06-m10.md` |
| 7 | Routing Power with Special Route | 151 | 155 | `innovus-stylus-common-ui-21-1/m06-m10.md` |
| 8 | Running Placement Optimization | 165 | 169 | `innovus-stylus-common-ui-21-1/m06-m10.md` |
| 9 | Scan Optimization and Reordering | 200 | 204 | `innovus-stylus-common-ui-21-1/m06-m10.md` |
| 10 | Analyzing Route Feasibility with Early Global Router | 212 | 216 | `innovus-stylus-common-ui-21-1/m06-m10.md` |
| 11 | Multi-Mode Multi-Corner Analysis | 231 | 235 | `innovus-stylus-common-ui-21-1/m11-m12.md` |
| 12 | Extracting Parasitics and Running Timing Analysis | 252 | 256 | `innovus-stylus-common-ui-21-1/m11-m12.md` |
| 13 | Power, Performance and Area Optimization | 336 | 340 | `innovus-stylus-common-ui-21-1/m13.md` |
| 14 | Implementing the Clock Tree | 413 | 417 | `innovus-stylus-common-ui-21-1/m14.md` |
| 15 | Detail Routing for Signal Integrity, Timing, Power and Design for Yield | 492 | 496 | `innovus-stylus-common-ui-21-1/m15-m20.md` |
| 16 | Wire Editing | 545 | 549 | `innovus-stylus-common-ui-21-1/m15-m20.md` |
| 17 | Preventing and Fixing Signal Integrity Problems | 559 | 563 | `innovus-stylus-common-ui-21-1/m15-m20.md` |
| 18 | Metal Fill | 570 | 574 | `innovus-stylus-common-ui-21-1/m15-m20.md` |
| 19 | Verification | 580 | 584 | `innovus-stylus-common-ui-21-1/m15-m20.md` |
| 20 | Engineering Change Orders | 601 | 605 | `innovus-stylus-common-ui-21-1/m15-m20.md` |
| 21 | Writing Out a Design | 628 | 632 | `innovus-stylus-common-ui-21-1/m21-m26.md` |
| 22 | Challenges of Advanced Nodes in Implementation | 637 | 641 | `innovus-stylus-common-ui-21-1/m21-m26.md` |
| 23 | Innovus Database Access Commands | 656 | 660 | `innovus-stylus-common-ui-21-1/m21-m26.md` |
| 24 | Stylus Flow Generation | 665 | 669 | `innovus-stylus-common-ui-21-1/m21-m26.md` |
| 25 | Course Conclusions | 679 | 683 | `innovus-stylus-common-ui-21-1/m21-m26.md` |
| 26 | Next Steps | 689 | 693 | `innovus-stylus-common-ui-21-1/m21-m26.md` |

## 5. 检索与复用流程

1. **先按功能定位 Module**：例如设计导入查 Module 3，MMMC 查 Module 11，CCOpt 查 Module 14，NanoRoute 查 Module 15，`get_db`/`set_db` 查 Module 23，Flow Generation 查 Module 24。
2. **读取对应笔记文件**：每个 Module 按“主题—关键概念—操作流程—Common UI 命令/属性/GUI 入口—注意事项—Lab—检索关键词”组织。
3. **引用时保留双页码信息**：正文至少给 `[PDF p.N]`；需要与原目录交叉核对时，再补“印刷页 N-4”。
4. **回答工程问题前再查版本**：本卡可作为 21.1 教程级依据；具体参数、默认值、advanced-node 行为和 signoff 决策仍需核对当前版本 Text Command Reference/User Guide 与日志。
5. **与本专家其他资料分工**：本卡负责 Innovus 21.1 Stylus Common UI 教程内容；`knowledge/innovus.md` 继续承担跨版本、Legacy 主线和社区实战补充。冲突时不静默拼接，分别列版本、UI 和来源。

## 6. 来源

- 用户提供的本地原始资料：`InnovusBlkStylus_21_1.secured.lect(1).pdf`，Cadence，Course Version 21.1，Lecture Manual Revision 1.0。
- Cadence 官方课程页（原 PDF “Software and Licenses” 页列出，课程编号 86222）：https://www.cadence.com/content/cadence-www/global/en_US/home/training/all-courses/86222.html
- Cadence Support（原 PDF 建议用于界面演示视频及后续文档检索）：https://support.cadence.com/
