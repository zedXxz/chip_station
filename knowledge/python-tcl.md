# Python 与 Tcl 知识卡（面向数字后端自动化）

**软件功能标注：**
- **Python（功能：EDA 工具外部的报告解析、数据处理与流程自动化——解析 Innovus/Tempus 报告、批量回归管理、画 QoR 趋势图、与工具 socket 联动）**
- **Tcl（功能：EDA 工具内建脚本语言——Innovus、Calibre、PrimeTime 等工具的流程驱动、设计数据库查询、参数化 floorplan、脚本化 ECO）**

## Tcl：物理设计脚本核心

- 每个主要 PD 工具都以 Tcl 为命令语言；**核心语法一致，对象查询命令不同**——Synopsys 系用 `get_cells` + collection，Cadence Innovus 用 `get_db`。
- 典型脚本场景：
  1. 设计数据库查询（高扇出 net、按 Vt 分类统计 cell、最差 N 条 setup path）
  2. 参数化 floorplan（用变量算坐标摆放 macro，改 floorplan = 改一行参数）
  3. 分阶段流程脚本（init/floorplan/place/cts/route/signoff 各一个脚本，每阶段末存 database，报告写到固定路径供脚本对比）
  4. sanity check 与 scripted ECO
- 好习惯：**优先用工具内 `-filter` 而不是 Tcl 循环全量遍历**（大设计快得多）；proc 带清晰参数并放 namespace；脚本打印做了什么（如 "resized 42 cells"）；脚本与设计一起进版本控制；每阶段检查输入、失败要"大声失败"。

Innovus 对象查询示例必须先核对目标版本的对象路径、属性名和命令帮助；未核实前只给查询思路，不提供可执行代码。知识卡中的命令示例应标注已验证版本或「未核实」，不得把占位命令写成可运行示例。

## Python：报告解析与自动化

- 典型用途：解析 STA/IR/Calibre 报告并比较多轮结果；用 pandas + matplotlib 画 slack 分布、QoR 趋势；解析 SDF/VCD；正则提取 log 关键行；从 CI/Jenkins 拉回归结果自动报警。
- 与工具联动：socket 方案（如开源 tclpy 思路）让 Python 远程向 Innovus 的 Tcl 会话发命令、收回数据——Python 做分析与决策，Tcl 做工具内执行。
- 自动化调参类框架（如 REMOTune）模式：Python 生成 Tcl 脚本 → 启动工具批处理执行（`innovus -no_gui -batch -files xxx.tcl`）→ 解析 log 中的 QoR 指标。

## 学习路径（12~14 周参考）

1. 第 1-2 周：Tcl 语法基础（变量/循环/proc/regexp）+ Python 基础与文件 IO
2. 第 3-5 周：工具内练手——写 floorplan.tcl / 约束脚本；Python 写 10 行级报告解析
3. 第 6-8 周：调试自动化——sanity check 脚本、时序报告对比、违例 top-N 提取
4. 第 9-10 周：小项目——参数化 floorplan 生成器 / 多报告 STA 分析器（pandas 画图）
5. 第 11 周起：git 版本控制、模块化、脚本仓库沉淀

## 参考来源
- VLSI Web《Tcl Scripting for Physical Design》: https://vlsiweb.com/?p=1986/
- VLSIFIRST《How to Master TCL and Python Scripting for Faster VLSI Debugging》: https://vlsifirst.com/blog/how-to-master-tcl-and-python-scripting-for-faster-vlsi-debugging
- EnICS tclpy（Python 远程控制 EDA 工具 Tcl 会话）: http://github.es/enics-labs/tclpy
- DeepWiki REMOTune《Cadence Tools Integration》（Python 生成/执行/解析 Innovus 脚本）: https://deepwiki.com/shelljane/REMOTune/3.1-cadence-tools-integration
- mflowgen《Sub-Modular Node Design》（Innovus 步骤脚本化组织）: https://mflowgen.readthedocs.io/en/stable/stdlib-submodular-nodes.html
