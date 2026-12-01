# 芯站 · 芯片后端问答参考来源知识库

> 来源：《芯片后端问答参考来源汇总》（2026-11-29 生成，119 个问题 / 508 条引用 / 389 个去重网址）。
> 本库整合后 **375 条**（合并 14 条重复或镜像），按芯站全流程阶段表分为 **16 类**，覆盖问题 119 个。整理日期 2026-11-29。

> **使用约定**
> 1. 回答时按主题定位分类文件，再按标签 / 关键词检索条目；正文用 `[知识库]` 标注，在「参考来源」给出条目标题与原文链接。
> 2. 条目「摘要」「关键要点」来自原汇总的标题标注与引用问题上下文，**未重新抓取原文**；需要文章细节时打开原文链接核对。
> 3. 标「⚠ 含 AI 生成内容，需实测」或「⚠ 含未核实命令」的条目只作排查思路，命令参数以 Innovus TCR / 官方文档为准。
> 4. Cadence Support / Siemens Support 类官方文档需账号，登录后按条目标题中的关键词检索。
> 5. 与 `knowledge/*.md` 软件知识卡互补：软件知识卡给命令与流程要点，本库给可追溯的外部出处。

## 分类体系

| # | 分类 | 文件 | 条目数 | 覆盖范围 |
|---|---|---|---|---|
| 01 | 数据准备与初始化 | [01-init-data-prep.md](01-init-data-prep.md) | 16 | netlist/LEF/LIB 读入、init_design/import、LEF 语法与 DIRECTION/USE 语义、库更换与 restoreDesign、blackbox 读入、placement 前准备检查 |
| 02 | Floorplan 规划 | [02-floorplan.md](02-floorplan.md) | 19 | macro 摆放与 halo、异形/多边形 floorplan、die/core 坐标、IO pin 摆放、orientation 方向、physical-only cell、模块切分 |
| 03 | 电源规划与 IR/EM | [03-powerplan-ir-em.md](03-powerplan-ir-em.md) | 17 | PG ring/stripe/followpin、globalNetConnect、PSDL、via 阵列、decap、电源 PAD、RedHawk 输入与 IR/EM 报告解读、动态 IR |
| 04 | Placement 与拥塞 | [04-placement-congestion.md](04-placement-congestion.md) | 11 | pre-place、placeInstance/addInst、placement 步骤、congestion/overflow/hotspot 判读、high fanout net 处理 |
| 05 | CTS 时钟树综合 | [05-cts.md](05-cts.md) | 16 | clock tree 调整、useful skew、skew group、clock NDR、clock gating、CCD、clock ECO |
| 06 | Routing 布线 | [06-routing.md](06-routing.md) | 29 | NanoRoute 选项、preferred direction、open/short、pin access、NDR、antenna、DRC 修复、ecoRoute、删走线、verifyConnectivity |
| 07 | 时序约束与 STA | [07-sta-constraints.md](07-sta-constraints.md) | 48 | SDC、derate/OCV/AOCV/POCV、false path、group_path/path group、I/O 约束、MMMC/rc corner、timing report 解读、slack、接口时序 |
| 08 | 时序收敛与 ECO | [08-timing-closure-eco.md](08-timing-closure-eco.md) | 29 | optDesign/setOptMode、setup/hold 修复、gate sizing、ECO 流程与 ecoAddRepeater、DMSA、PT ECO |
| 09 | 层次化与 LEF 抽象 | [09-hier-lef-abstract.md](09-hier-lef-abstract.md) | 32 | write_lef_abstract、Abstract Generator、hierarchical/bottom-up flow、block 与 top 集成、LEF 抽取、OBS/OVERLAP |
| 10 | 物理验证 DRC/LVS/PEX | [10-pv-drc-lvs-pex.md](10-pv-drc-lvs-pex.md) | 18 | Calibre nmDRC/nmLVS 命令行、CDL、LVS debug、黑盒比对、大小写、层次化 DRC |
| 11 | 寄生提取与签核衔接 | [11-extraction-signoff.md](11-extraction-signoff.md) | 20 | extractRC/QRC tech、layer map、SPEF、rc 提取、SDF、后仿/GLS、PT/Tempus 签核 correlation |
| 12 | GDS Out 与 Tapeout | [12-gds-tapeout.md](12-gds-tapeout.md) | 15 | streamOut/merge、GDS/OASIS、tapeout checklist、chip finishing、Skipper/KLayout |
| 13 | 低功耗与功耗分析 | [13-low-power-power.md](13-low-power-power.md) | 15 | UPF、isolation/level shifter、PG liberty、leakage/internal power、PTPX |
| 14 | 报错消息与运行环境 | [14-errors-runtime.md](14-errors-runtime.md) | 18 | 具体 message code（IMPSYC/NREX/NRDB/IMPDB/EXTGRMP/IMPLF/PT-048）排查、日志分级、NIS/RPC、CPU/线程/license |
| 15 | 脚本与命令参考 | [15-scripts-commands.md](15-scripts-commands.md) | 42 | dbGet/get_db、Tcl 教程、命令速查、LUI/CUI 对照、几何查询脚本 |
| 16 | 流程总览、基础概念与 IP | [16-flow-overview-basics-ip.md](16-flow-overview-basics-ip.md) | 30 | 全流程 stage map、各阶段交付物与 checkpoint、课程大纲、基础概念（SDF/CDL/VCS/tapeout）、IP 与专用宏（eFuse/OTP、标准单元库） |

## 高频引用 Top 30

| # | 标题 | 分类 | 引用次数 | 问题数 | 链接 |
|---|---|---|---|---|---|
| 1 | Innovus streamOut 命令参考 | GDS Out 与 Tapeout | 11 | 11 | https://support.cadence.com |
| 2 | Innovus Block Implementation with Stylus Common UI | 流程总览、基础概念与 IP | 6 | 6 | https://www.cadence.com/content/cadence-www/global/en_US/home/training/all-courses/86222.html |
| 3 | Macro 摆放/halo 经验 —— Yodalee's Note《INNOVUS Floorplan》 | Floorplan 规划 | 6 | 6 | https://yodalee.me/2026/06/aprfloorplan/ |
| 4 | Siemens Calibre Verification User's Manual — SVRF "LVS Options Statements" | 物理验证 DRC/LVS/PEX | 6 | 6 | https://support.sw.siemens.com |
| 5 | 腾讯云开发者社区《innovus dbGet 一文打尽》 | 脚本与命令参考 | 6 | 6 | https://cloud.tencent.com/developer/article/1762493 |
| 6 | 21IC《数字IC后端流程：从布局到DRC签核的关键操作节点》 | 流程总览、基础概念与 IP | 5 | 5 | https://www.21ic.com/a/1006664.html |
| 7 | CSDN zero_lz_《Innovus 时序优化完全指南》 | 时序收敛与 ECO | 5 | 5 | https://blog.csdn.net/zero_lz_/article/details/159786507 |
| 8 | Innovus 读入/restore 与 netlist-LEF 校验惯例 | 数据准备与初始化 | 5 | 5 | https://www.eet-china.com/mp/a36047.html |
| 9 | CSDN 拾陆楼《innovus: ecoAddRepeater给一条net插入多个buf》 | 时序收敛与 ECO | 4 | 4 | https://blog.csdn.net/m0_61544122/article/details/149903995 |
| 10 | LEF DIRECTION 语义 | 数据准备与初始化 | 4 | 4 | https://vectree.io/c/lef-library-exchange-format-anatomy |
| 11 | LEF 语法速查 | 数据准备与初始化 | 4 | 4 | https://ahmed-raza-ur-rehman.me/learn/lib-lef-cheatsheet.html |
| 12 | 《Innovus数字后端流程从网表到GDS：关键步骤与避坑指南》 | 流程总览、基础概念与 IP | 4 | 4 | https://blog.csdn.net/weixin_29194255/article/details/170135759 |
| 13 | 博客园《数字芯片设计到生产全流程：23 个关键步骤详解》 | 流程总览、基础概念与 IP | 4 | 4 | https://www.cnblogs.com/knight-gjf/p/23303240 |
| 14 | 微信公众号《Innovus系列·第九篇:时序收敛全解》 | 时序收敛与 ECO | 4 | 4 | http://mp.weixin.qq.com/s?__biz=MzUyMjk4MDI4MA==&mid=2247484691&idx=1&sn=42a808498914da8fb348c9321a1dd856 |
| 15 | Calibre nmLVS 黑盒/层次化比对说明 | 物理验证 DRC/LVS/PEX | 3 | 3 | https://plm.sw.siemens.com/en-US/eda/calibre/ |
| 16 | DenseChip《PD Flow Overview — RTL to GDSII》 | 流程总览、基础概念与 IP | 3 | 3 | https://densechip.com/topics/pd/pd-flow-overview |
| 17 | Innovus APR 完成后提取 LEF/LIB | 层次化与 LEF 抽象 | 3 | 3 | https://iccircle.com/column?id=441 |
| 18 | Innovus DRV 修复完全指南 | Routing 布线 | 3 | 3 | https://blog.csdn.net/zero_lz_/article/details/159788377 |
| 19 | Innovus Final implementation handoff | GDS Out 与 Tapeout | 3 | 3 | https://pdverse.net/pnr-cheat-sheets/innovus-stage-16 |
| 20 | Innovus 读入检查与 netlist/LEF 方向 mismatch | 数据准备与初始化 | 3 | 3 | https://ask.csdn.net/questions/9379451 |
| 21 | LEF/DEF 中 MACRO PIN/OBS/OBS 转换依据 | 层次化与 LEF 抽象 | 3 | 3 | https://plm.sw.siemens.com/en-US/eda/ledef/ |
| 22 | iOpenV《Insert buffer/inverter through ecoAddRepeater in Innovus》 | 时序收敛与 ECO | 3 | 3 | https://iopenv.com/V99QRUUJ8/Insert-bufferinverter-through-ecoAddRepeater-in-Innovus |
| 23 | net 长度统计 dbGet net.wires.length | 脚本与命令参考 | 3 | 3 | https://iccircle.com/column?id=445 |
| 24 | pdverse, Innovus Chapter 7 — Placement and post-placement qualification | Placement 与拥塞 | 3 | 3 | https://pdverse.net/innovus/chapter-7 |
| 25 | teamVLSI，《50 most useful dbGet commands for Innovus》 | 脚本与命令参考 | 3 | 3 | https://teamvlsi.com/2022/06/50-most-useful-dbget-commands.html |
| 26 | 《知否？知否？Block PD 应该提交哪些数据？》 | 层次化与 LEF 抽象 | 3 | 3 | https://blog.csdn.net/weixin_35043838/article/details/112685265 |
| 27 | 公众号《Innovus 全流程常用命令速查表》 | 脚本与命令参考 | 3 | 3 | http://mp.weixin.qq.com/s?__biz=MzI3MTU4MDk1OQ==&mid=2247485050&idx=1&sn=342c87a04a25939e9abbf63933cd3d3a&chksm=ea48aea864d89d2c11cf01f7cae1ada1c0e135c521f51f11e14050f746dd01a0acc1a53ccef#rd |
| 28 | 腾讯云 ExASIC《【Innovus】记录后端的一些小心得》 | 层次化与 LEF 抽象 | 3 | 3 | https://cloud.tencent.cn/developer/article/2187397 |
| 29 | Interface Timing Challenges and Solutions at Block Level | 时序约束与 STA | 3 | 2 | https://us.design-reuse.com/articles/47437/interface-timing-challenges-and-solutions-at-block-level.html |
| 30 | CSDN 拾陆楼《innovus: 如何在init design之后新增参考库(lib/lef)》 | 数据准备与初始化 | 2 | 2 | https://blog.csdn.net/m0_61544122/article/details/131451613 |

## 官方文档与标准原文直链

| 标题 | 来源类型 | 链接 |
|---|---|---|
| Cadence Conformal Low Power Datasheet | 官方文档/产品页 | https://www.cadence.com/en_US/home/resources/datasheets/encounter-conformal-low-power-ds.html |
| Cadence, Functional Verification of Low-Power Designs with IEEE 1801 UPF | 官方文档/产品页 | https://login.cadence.com/content/dam/cadence-www/global/en_US/documents/tools/system-design-verification/low-power-wp.pdf |
| Cadence, Innovus Implementation System Datasheet | 官方文档/产品页 | https://cadence.com/en_US/home/resources/datasheets/innovus-implementation-system-ds.html |
| Calibre Shift Left solutions | 官方文档/产品页 | https://www.siemens.com/en-us/products/ic/calibre-design/shift-left-calibre/ |
| Calibre nmLVS 黑盒/层次化比对说明 | 官方文档/产品页 | https://plm.sw.siemens.com/en-US/eda/calibre/ |
| IEEE 1497 标准原文 | 官方文档/产品页 | https://www.eda-stds.org/sdf/sdf_3.0.pdf |
| IEEE Std 1801-2018, IEEE Standard for Design and Verification of Low-Power Integrated Circuits (UPF | 官方文档/产品页 | https://standards.ieee.org/ieee/1801/6275/ |
| Innovus Block Implementation with Stylus Common UI | 官方文档/产品页 | https://www.cadence.com/content/cadence-www/global/en_US/home/training/all-courses/86222.html |
| Innovus streamOut 命令参考 | 官方文档/产品页 | https://support.cadence.com |
| LEF/DEF 中 MACRO PIN/OBS/OBS 转换依据 | 官方文档/产品页 | https://plm.sw.siemens.com/en-US/eda/ledef/ |
| M31 Standard Cell Library | 官方文档/产品页 | https://www.m31tech.com/product/m31-standard-cell-library |
| RedHawk-SC Power Integrity and Reliability Signoff | 官方文档/产品页 | https://www.ansys.com/products/semiconductors/ansys-redhawk |
| Siemens Calibre Verification User's Manual — SVRF "LVS Options Statements" | 官方文档/产品页 | https://support.sw.siemens.com |
| Siemens Calibre xRC 官方 FAQ | 官方文档/产品页 | https://www.siemens.com/en-gb/products/ic/calibre-design/circuit-verification/xrc/ |
| Siemens EDA: Calibre Verification User's Manual — LVS source netlist / xRC SPICE output — （需账号） | 官方文档/产品页 | https://support.sw.edsa.com |
| Silvaco 标准单元库 IP | 官方文档/产品页 | https://silvaco.com/products/design/design-ip/foundation-ip/standard-cell/ |
| Skipper IP merge 与版图裁剪功能 | 官方文档/产品页 | https://www.synopsys.com |
| Synopsys VCS 官方产品页 | 官方文档/产品页 | https://www.synopsys.com/verification/simulation/vcs.html |
| 概伦电子 eFuse IP | 官方文档/产品页 | https://www.khai-long.com/products/ip_design/eFUSE.html |
| Cadence Community | 官方社区（Cadence Community） | https://community.cadence.com/cadence_technology_forums/f/digital-implementation/34685/ |
| Cadence Community《External Macro Placement and Constraining》 | 官方社区（Cadence Community） | https://community.cadence.com/cadence_technology_forums/f/digital-implementation/48214/external-macro-placement-and-constraining |
| Cadence Community《Extracting LEF Hierarchically in Innovus》 | 官方社区（Cadence Community） | https://community.cadence.com/cadence_technology_forums/f/digital-implementation/45239/extracting-lef-hierarchically-in-innovus |
| Cadence 官方 Timing and Mode Setup 文档：update_rc_corner / update_delay_corner 的用法、GUI 路径 | 官方社区（Cadence Community） | https://community.cadence.com/cfs-file/__key/telligent-evolution-components-attachments/00-29-01-00-01-33-26-59/Timing-and-Mode-Setup.v1.pdf |
| Cadence 社区帖： How to convert Verilog netlist to CDL using v2lvs — | 官方社区（Cadence Community） | https://community.cadence.com/cadence_technology_forums/f/custom-ic-skill/35440/convert-verilog-netlist-to-cdl-netlist |
| Cadence 论坛 -design_boundary | 官方社区（Cadence Community） | https://community.cadence.com/cadence_technology_forums/f/digital-implementation/45243/innovus---write_lef_abstract--design_boundary-option |
| Cadence 论坛 abstract 缺 CLASS/SIZE | 官方社区（Cadence Community） | https://community.cadence.com/thread/1352603?ContentTypeID=1 |
| Creating power PADS | 官方社区（Cadence Community） | https://community.cadence.com/cadence_technology_forums/f/digital-implementation/36226/creating-power-pads/1348484 |
| E shaped floorplan | 官方社区（Cadence Community） | https://community.cadence.com/cadence_technology_forums/f/digital-implementation/21833/e-shaped-floorplan |
| NRDB-629 / NRDB-733 / NRDB-166：black box pin 无物理端口导致 NanoRoute 绕不通的实例 | 官方社区（Cadence Community） | https://community.cadence.com/cadence_technology_forums/f/digital-implementation/35054/top-level-routing-with-nanoroute-fails-in-encounter-top-down-hierarchical-flow-using-black-boxed-partitions |
| Performing top level implementation for hierarchical/block IC design | 官方社区（Cadence Community） | https://community.cadence.com/cadence_technology_forums/f/digital-implementation/51211/innovus-performing-top-level-implementation-for-hierarchal-block-ic-design-bottom-up-approach/1382235 |
| checkRoute 与 verifyConnectivity 的区别，官方工程师明确建议不用 checkRoute 查连接性 | 官方社区（Cadence Community） | https://community.cadence.com/cadence_technology_forums/f/digital-implementation/43877/checkroute-or-verifyconnectivity/1373691 |
| db command to get power pin co-ordinates | 官方社区（Cadence Community） | https://community.cadence.com/cadence_technology_forums/f/33/t/13085 |
| no physical library or wrong dimension 的 LEF 排查 | 官方社区（Cadence Community） | https://community.cadence.com/cadence_technology_forums/f/logic-design/56661/instance-of-standard-cell-does-not-have-layout |
| setNanoRouteMode -routeWithTimingDriven false 用于关掉时序驱动绕线的官方示例 | 官方社区（Cadence Community） | https://community.cadence.com/cadence_technology_forums/f/27/t/12933 |
| 《Warning when I try create a pin in layout but does not create a pin》 | 官方社区（Cadence Community） | https://community.cadence.com/cadence_technology_forums/f/custom-ic-skill/57271/warning-when-i-try-create-a-pin-in-layout-but-does-not-create-a-pin |
| 《to delete all the io pins in a design and load a new io file》 | 官方社区（Cadence Community） | https://community.cadence.com/cadence_technology_forums/f/digital-implementation/35473/to-delete-all-the-io-pins-in-a-design-and-load-a-new-io-file |
| 同类 lib 缺 cell 的 IMPSYC-2 案例 | 官方社区（Cadence Community） | https://community.cadence.com/cadence_technology_forums/f/digital-implementation/49084/innovus-cannot-import-timing-library-files-impsyc-2 |
| Auburn University《ASIC Physical Design Standard-Cell Design Flow》 | 高校/竞赛/标准课程 | https://www.eng.auburn.edu/~nelsovp/courses/elec5250_6250/slides/ASIC%20Layout_2%20%20Digital%20Innovus.pdf |
| Cadence Abstract Generator User Guide | 高校/竞赛/标准课程 | https://www.ece.cmu.edu/~sandbox/cadfaq/docs/abstract.pdf |
| Cornell ECE 6745 Lab 8 | 高校/竞赛/标准课程 | https://cornell-ece6745.github.io/ece6745-mkdocs/ece6745-lab8 |
| Cornell ECE6745 Lab 7 | 高校/竞赛/标准课程 | https://cornell-ece6745.github.io/ece6745-mkdocs/ece6745-lab7 |
| EECS E6321 Tutorial | 高校/竞赛/标准课程 | https://charlottechen2002.github.io/files/elen6350_tutorial/Tutorial04.pdf |
| INNOVUS Training Notes · Jim Wang | 高校/竞赛/标准课程 | https://jimwang99.github.io/posts/chip-design/innovus-training-notes/ |
| ISPD 2018/2019 Contest 官方文档 | 高校/竞赛/标准课程 | https://www.ispd.cc/contests/19/Instruction_to_generate_violation_report_by_Innovus_2019.pdf |
| Innovus Training Notes | 高校/竞赛/标准课程 | https://jimwang99.github.io/posts/notes/innovus-training-notes |
| Innovus import design | 高校/竞赛/标准课程 | https://steve4ever.github.io/ic_backup/2024/07/22/innovus-import-design |
| Innovus learning notes | 高校/竞赛/标准课程 | https://bwoah-kimi.github.io/Tape-out_learning_notes/4_innovus_backend_workflow/ |
| PrimeTime PX 功耗分析介绍 | 高校/竞赛/标准课程 | http://asicwhale.github.io/2018/05/08/201805-2018-05-08-ptpx-introduction/ |
| UCLA ECE201D TCL Tutorial | 高校/竞赛/标准课程 | https://nanocad.ee.ucla.edu/download-file/927/ |
| UMBC CMPE641 LEF 讲义（lect04_LEF，含 OVERLAP 建模） | 高校/竞赛/标准课程 | https://courses.cs.umbc.edu/graduate/CMPE641/Fall08/cpatel2/slides/lect04_LEF.pdf |
| UMich Abstract Editor Tutorial | 高校/竞赛/标准课程 | http://www.eecs.umich.edu/courses/eecs427/f08/tutorial4.pdf |

## 需实测 / 未核实条目

| 标题 | 标注 | 分类 | 链接 |
|---|---|---|---|
| ic《时序收敛的物理实现：Cadence Innovus中的约束设置与Setup/Hold违例修复》 | ⚠ 含未核实命令，仅参考思路 | 时序收敛与 ECO | https://www.21ic.com/article/1003482.html |
| 《换完 .lib/.lef 库后怎么让设计数据库正确识别新库》 | ⚠ 含 AI 生成内容，需实测 | 数据准备与初始化 | https://wenku.csdn.net/answer/gkywtto4wndv |
| CSDN 问答《LEF 文件中宏单元引脚方向（PIN DIRECTION）定义错误的排查与修复》 | ⚠ 含 AI 生成内容，需实测 | 数据准备与初始化 | https://ask.csdn.net/questions/9676739 |
| 《Innovus 里怎么把模块端口从 input 改成 output》 | ⚠ 含 AI 生成内容，需实测 | 脚本与命令参考 | https://wenku.csdn.net/answer/2cqgs8fkimpg |

## 问题索引（Q → 条目）

按原汇总问题编号列出每题引用的本库条目，格式「分类#条目号」，条目号见各分类文件。

- **Q1** Innovus 里 CCOpt 怎么调 useful skew？帮我查一下相关用法：CTS 时钟树综合#2；CTS 时钟树综合#12；CTS 时钟树综合#15；CTS 时钟树综合#16
- **Q2** 帮我检索一下 Innovus中，macro上有模拟相关pin，我需要怎么屏蔽掉它们，使其数字部分：物理验证 DRC/LVS/PEX#15；脚本与命令参考#6；脚本与命令参考#11；脚本与命令参考#18；脚本与命令参考#28；脚本与命令参考#41
- **Q3** set timing derate怎么用：时序约束与 STA#4；时序约束与 STA#6；时序约束与 STA#8；时序约束与 STA#24
- **Q4** sdc里面的约束相对严格，pt里面时序约束宽松，实际要求按照pt的宽松约束要求，这个有风险吗？：时序约束与 STA#1；时序约束与 STA#29；时序约束与 STA#31；时序约束与 STA#47；寄生提取与签核衔接#16
- **Q5** innovus怎么调整时钟tree：CTS 时钟树综合#1；CTS 时钟树综合#5；CTS 时钟树综合#6；CTS 时钟树综合#7；时序约束与 STA#1；流程总览、基础概念与 IP#7
- **Q6** 时钟tree上的phase shift是什么：时序约束与 STA#15；时序约束与 STA#20；时序约束与 STA#37；流程总览、基础概念与 IP#7
- **Q7** 帮我primetime里面的db需要有pg的还是无pg，综合出来的网表是从无pg的综合出来的：低功耗与功耗分析#4；低功耗与功耗分析#8；低功耗与功耗分析#11；低功耗与功耗分析#12；低功耗与功耗分析#14
- **Q8** 为什么place阶段给BLOCK的模拟pin上加上了buff？：数据准备与初始化#6；Floorplan 规划#9；Routing 布线#1；时序收敛与 ECO#3
- **Q9** 检查上面命令是不是innovus的：数据准备与初始化#6；寄生提取与签核衔接#5；脚本与命令参考#14；脚本与命令参考#15；脚本与命令参考#42
- **Q10** 帮我检查set ideal network是否可用：数据准备与初始化#1；CTS 时钟树综合#10；Routing 布线#27；时序约束与 STA#14；脚本与命令参考#36
- **Q11** 帮我检索一下 Innovus 中 derate在哪里加：时序约束与 STA#5；时序约束与 STA#6；时序约束与 STA#16；时序约束与 STA#45
- **Q12** increment怎么用：时序约束与 STA#4；时序约束与 STA#34；时序约束与 STA#40；时序约束与 STA#41
- **Q13** 在chip维护了一段时间之后能不能增加viewdefinition的library和corner：时序约束与 STA#2；时序约束与 STA#3；时序约束与 STA#5；时序约束与 STA#21；时序约束与 STA#22
- **Q14** primetime的clock network delay在data arrived和data ：时序约束与 STA#13；时序约束与 STA#27；时序约束与 STA#42
- **Q15** 抓Pad中心点和io中心点距离：Floorplan 规划#2；电源规划与 IR/EM#4；脚本与命令参考#20；脚本与命令参考#21
- **Q16** virtuoso怎么抽取lef：层次化与 LEF 抽象#9；层次化与 LEF 抽象#15；层次化与 LEF 抽象#21；层次化与 LEF 抽象#23；层次化与 LEF 抽象#32
- **Q17** 写出顶层lef的时候，怎么把子模块的lef和pinshape 同时写出来？：层次化与 LEF 抽象#1；层次化与 LEF 抽象#4；层次化与 LEF 抽象#5；层次化与 LEF 抽象#6；层次化与 LEF 抽象#7；层次化与 LEF 抽象#10；层次化与 LEF 抽象#27
- **Q18** 讲一下preplace步骤需要进行的工作：Floorplan 规划#1；Floorplan 规划#15；Placement 与拥塞#3；Placement 与拥塞#4
- **Q19** legacy ui下，各个步骤需要吐出的报告以及指令：Routing 布线#7；时序收敛与 ECO#9；GDS Out 与 Tapeout#2
- **Q20** 帮我检索一下 Innovus 中 setup/hold：CTS 时钟树综合#8；时序收敛与 ECO#1；时序收敛与 ECO#3；时序收敛与 ECO#9；时序收敛与 ECO#14；时序收敛与 ECO#15；寄生提取与签核衔接#15；流程总览、基础概念与 IP#11
- **Q21** 给我检索set false path的相关问题：时序约束与 STA#17；时序约束与 STA#32；时序约束与 STA#39；时序约束与 STA#43
- **Q22** innovus 的如何做异形的fp：Floorplan 规划#2；Floorplan 规划#6；Floorplan 规划#11；Floorplan 规划#17
- **Q23** 如何写出异形的fp的lef：层次化与 LEF 抽象#18；脚本与命令参考#29
- **Q24** 引用的子模块上面的layer怎么在写lef的时候显示出来：层次化与 LEF 抽象#5；层次化与 LEF 抽象#6；层次化与 LEF 抽象#8
- **Q25** 数字电路中SDF是什么文件，哪个工具写出来的？哪些flow会使用？：寄生提取与签核衔接#1；寄生提取与签核衔接#3；寄生提取与签核衔接#7；寄生提取与签核衔接#11
- **Q26** 后仿是什么流程？用什么工具：寄生提取与签核衔接#1；寄生提取与签核衔接#3
- **Q27** Innovus里IMPSYC-288：Cell xxx not defined，是什么原因？le：数据准备与初始化#10；数据准备与初始化#14；报错消息与运行环境#11；报错消息与运行环境#16
- **Q28** Innovus日志中cpu时间和real时间差别：报错消息与运行环境#2；报错消息与运行环境#5；报错消息与运行环境#14；报错消息与运行环境#17
- **Q29** 一般数字后端PR流程中，overflow高于多少，是需要修复的：Placement 与拥塞#2；Placement 与拥塞#5；Placement 与拥塞#7；Placement 与拥塞#9；Placement 与拥塞#10
- **Q30** do_ypcall: clnt_call: RPC : Unable to receive; e：报错消息与运行环境#7；报错消息与运行环境#9；报错消息与运行环境#10；报错消息与运行环境#13；报错消息与运行环境#18
- **Q31** Innovus里NoRoute违例是什么愿意，怎么修复：Routing 布线#5；Routing 布线#15；Routing 布线#16；Routing 布线#17；Routing 布线#26；报错消息与运行环境#8
- **Q32** IP的编程时间是什么？：流程总览、基础概念与 IP#15；流程总览、基础概念与 IP#18；流程总览、基础概念与 IP#20；流程总览、基础概念与 IP#28
- **Q33** BL线上压降是指什么？：流程总览、基础概念与 IP#13；流程总览、基础概念与 IP#16；流程总览、基础概念与 IP#19；流程总览、基础概念与 IP#30
- **Q34** 介绍下innovus里set_timing_derate命令：时序约束与 STA#18；时序约束与 STA#23；时序约束与 STA#35；时序约束与 STA#36；时序约束与 STA#38
- **Q35** 静态功耗是看liberty文件里的cell_leakage_power吗：低功耗与功耗分析#5；低功耗与功耗分析#6；低功耗与功耗分析#7；低功耗与功耗分析#9；低功耗与功耗分析#15
- **Q36** group_path命令介绍，什么情况下需要配置：时序约束与 STA#11；时序约束与 STA#25；时序约束与 STA#26；时序约束与 STA#33；时序约束与 STA#46
- **Q37** Error (NREX-94) there are 9 routing layers in de：寄生提取与签核衔接#2；寄生提取与签核衔接#4；报错消息与运行环境#1
- **Q38** Innovus没有读layer map文件：寄生提取与签核衔接#2；寄生提取与签核衔接#4；报错消息与运行环境#3
- **Q39** routeDesign时跳过RC环节，怎么设置：Routing 布线#8；Routing 布线#18；Routing 布线#19；寄生提取与签核衔接#5
- **Q40** 那些命令里会用到qrctechfile：时序约束与 STA#7；寄生提取与签核衔接#17；报错消息与运行环境#12
- **Q41** 你的标注的参考文献是不是丢失了？：数据准备与初始化#12；时序约束与 STA#3；时序约束与 STA#9；时序约束与 STA#19；寄生提取与签核衔接#10
- **Q42** calibre 命令有哪些选项：物理验证 DRC/LVS/PEX#8；物理验证 DRC/LVS/PEX#9；物理验证 DRC/LVS/PEX#10；物理验证 DRC/LVS/PEX#12；物理验证 DRC/LVS/PEX#17；寄生提取与签核衔接#9
- **Q43** 电源围绕decap是什么，有什么用，实际用例是什么样子？：Floorplan 规划#14；电源规划与 IR/EM#2；电源规划与 IR/EM#6；电源规划与 IR/EM#10；电源规划与 IR/EM#11；电源规划与 IR/EM#12
- **Q44** lef多切了一部分，这部分能不能放在core2die区域里面？：Floorplan 规划#3；Floorplan 规划#4；Floorplan 规划#12；Floorplan 规划#18
- **Q45** 顶层网表和BLOCK之间的网表不连接起来：电源规划与 IR/EM#3；Routing 布线#9；层次化与 LEF 抽象#24；层次化与 LEF 抽象#25；物理验证 DRC/LVS/PEX#13；GDS Out 与 Tapeout#2
- **Q46** 顶层的网表里面不包含里面的BLOCK的网表，这个需要怎么接起来：数据准备与初始化#11；数据准备与初始化#16；层次化与 LEF 抽象#8；层次化与 LEF 抽象#17；层次化与 LEF 抽象#19；GDS Out 与 Tapeout#2
- **Q47** 怎么将pr以后的BLOCK的网表集成到pr以后的顶层网表上？顶层网表不包含BLOCK的网表内容？：层次化与 LEF 抽象#16；层次化与 LEF 抽象#20；物理验证 DRC/LVS/PEX#11
- **Q48** vcs是什么：寄生提取与签核衔接#13；寄生提取与签核衔接#18；寄生提取与签核衔接#20
- **Q49** 接口时序怎么修：CTS 时钟树综合#11；时序约束与 STA#10；时序约束与 STA#12；时序约束与 STA#30；时序约束与 STA#44；时序约束与 STA#48
- **Q50** lef的direction改变，对后端有没有影响：数据准备与初始化#1；数据准备与初始化#2；数据准备与初始化#3；数据准备与初始化#4；数据准备与初始化#13
- **Q51** lef是错误的，只改lef是否可行？：数据准备与初始化#1；数据准备与初始化#2；数据准备与初始化#3；数据准备与初始化#4
- **Q52** 在chipfinish阶段，只更换lef是否可行：数据准备与初始化#1；数据准备与初始化#2；数据准备与初始化#3；数据准备与初始化#4
- **Q53** 更换lef用什么办法：数据准备与初始化#1；数据准备与初始化#2；数据准备与初始化#3
- **Q54** 项目已经接近结束，发现BLOCK输入件lef的某些pin的direction错误，能不能直接更换：数据准备与初始化#5；数据准备与初始化#7；数据准备与初始化#9
- **Q55** 帮我回答这个问题 @image#1:screenshot_20261117_104326_com：Routing 布线#2；Routing 布线#11；Routing 布线#13；Routing 布线#14
- **Q56** Preferred routing direction 与相邻层交替、wrong-way cos：Routing 布线#2
- **Q57** 切换lef，lef改动了pin的direct和use，其它不变，是否需要重新PR？能不能仅刷新l：数据准备与初始化#5；数据准备与初始化#7；数据准备与初始化#15；脚本与命令参考#5；脚本与命令参考#30
- **Q58** 帮我查找mtcmos/iso/levelshift的gds：GDS Out 与 Tapeout#5；GDS Out 与 Tapeout#6；GDS Out 与 Tapeout#7；GDS Out 与 Tapeout#11；GDS Out 与 Tapeout#12；低功耗与功耗分析#13；流程总览、基础概念与 IP#14；流程总览、基础概念与 IP#17
- **Q59** cdl是什么：物理验证 DRC/LVS/PEX#3；物理验证 DRC/LVS/PEX#4；物理验证 DRC/LVS/PEX#16；GDS Out 与 Tapeout#1
- **Q60** 网表怎么生成cdl？：物理验证 DRC/LVS/PEX#3；物理验证 DRC/LVS/PEX#4；物理验证 DRC/LVS/PEX#6；GDS Out 与 Tapeout#1
- **Q61** lvs上忽略大小写是哪一个：物理验证 DRC/LVS/PEX#1
- **Q62** 我要跟领导解释一下，BLOCK电路变动gds有变动的情况下，不能跑起来lvs和drc：物理验证 DRC/LVS/PEX#1；物理验证 DRC/LVS/PEX#2；物理验证 DRC/LVS/PEX#5；GDS Out 与 Tapeout#3
- **Q63** BLOCK用黑盒盖起来行不行：物理验证 DRC/LVS/PEX#1；物理验证 DRC/LVS/PEX#2；物理验证 DRC/LVS/PEX#5
- **Q64** 没有cdl可以吗：层次化与 LEF 抽象#2；物理验证 DRC/LVS/PEX#1；物理验证 DRC/LVS/PEX#2
- **Q65** drc怎么盖住BLOCK：层次化与 LEF 抽象#2；物理验证 DRC/LVS/PEX#1；GDS Out 与 Tapeout#3
- **Q66** lef怎么转换成gds？：层次化与 LEF 抽象#2；物理验证 DRC/LVS/PEX#1；GDS Out 与 Tapeout#1；GDS Out 与 Tapeout#9
- **Q67** write lef abstract里面没有pin，怎么lef里面有pin？：层次化与 LEF 抽象#1；层次化与 LEF 抽象#3；层次化与 LEF 抽象#4；层次化与 LEF 抽象#30
- **Q68** lvs不过对后仿真影响大吗：物理验证 DRC/LVS/PEX#14；物理验证 DRC/LVS/PEX#18；寄生提取与签核衔接#6；寄生提取与签核衔接#8；寄生提取与签核衔接#12；寄生提取与签核衔接#19
- **Q69** 找一个dmsa脚本或者修时序的脚本：时序收敛与 ECO#1；时序收敛与 ECO#3；时序收敛与 ECO#10；时序收敛与 ECO#12；报错消息与运行环境#4
- **Q70** 给我一个pt侧的：时序收敛与 ECO#10；时序收敛与 ECO#12；时序收敛与 ECO#13；时序收敛与 ECO#16；时序收敛与 ECO#27；时序收敛与 ECO#28
- **Q71** lef修改了一些pin的方向，这个重新读入以后会影响什么，是否需要重新绕线：Routing 布线#4；时序收敛与 ECO#5；层次化与 LEF 抽象#1；层次化与 LEF 抽象#3；层次化与 LEF 抽象#4
- **Q72** globalNetConnect怎么用：GDS Out 与 Tapeout#1
- **Q73** impdb 1259怎么办：GDS Out 与 Tapeout#1；报错消息与运行环境#6
- **Q74** globalnetconnect需要basename这个怎么抓：GDS Out 与 Tapeout#1
- **Q75** 怎么抓一个cell的instbasename：脚本与命令参考#1；脚本与命令参考#4；脚本与命令参考#7；脚本与命令参考#33
- **Q76** 继续：GDS Out 与 Tapeout#1；流程总览、基础概念与 IP#1
- **Q77** 请在 common ui 中编写一个脚本：根据传入的路径名匹配不同路径配置，并沿该路径每隔指定距：时序收敛与 ECO#2；时序收敛与 ECO#11；时序收敛与 ECO#19；GDS Out 与 Tapeout#1；脚本与命令参考#4；流程总览、基础概念与 IP#1
- **Q78** 用leagcy ui写一个对比：时序收敛与 ECO#2；时序收敛与 ECO#11；GDS Out 与 Tapeout#1；脚本与命令参考#6；流程总览、基础概念与 IP#1
- **Q79** 帮我写一个innovus的legacy ui的tcl脚本，使其能够在指定的pin的net上，每隔：时序收敛与 ECO#2；时序收敛与 ECO#4；时序收敛与 ECO#8；脚本与命令参考#1；脚本与命令参考#26
- **Q80** 帮我验证检查代码是否可用：时序收敛与 ECO#2；时序收敛与 ECO#4；脚本与命令参考#3；脚本与命令参考#9；脚本与命令参考#23
- **Q81** innovus怎么修改走线的宽度，使其某几个指定pin的绕线宽度是0.2um？：Routing 布线#29；脚本与命令参考#7
- **Q82** addndr帮我自信检查：CTS 时钟树综合#1；CTS 时钟树综合#14；Routing 布线#28；脚本与命令参考#12
- **Q83** 写一个commonui 脚本，抓取长线：GDS Out 与 Tapeout#1；流程总览、基础概念与 IP#1
- **Q84** 写一个commonui 脚本，抓取长线：Floorplan 规划#8；脚本与命令参考#1；脚本与命令参考#2；脚本与命令参考#3
- **Q85** innovus的verifydrc的时候标志了很多具体坐标的remarker，怎么抓取这一种ma：Routing 布线#21；Routing 布线#22；Routing 布线#23；Routing 布线#25；脚本与命令参考#4；脚本与命令参考#39
- **Q86** lef形状不规则的情况下，应该怎么抽取lef？或者BLOCK放在die区域外面？这个lef抽取不：Floorplan 规划#5；层次化与 LEF 抽象#7；层次化与 LEF 抽象#11；层次化与 LEF 抽象#12；层次化与 LEF 抽象#13；层次化与 LEF 抽象#14；层次化与 LEF 抽象#22；层次化与 LEF 抽象#26；层次化与 LEF 抽象#28；层次化与 LEF 抽象#29；报错消息与运行环境#15；流程总览、基础概念与 IP#1
- **Q87** def里面没有fdcap，可能是什么原因：Floorplan 规划#19；时序收敛与 ECO#5；GDS Out 与 Tapeout#13；GDS Out 与 Tapeout#14
- **Q88** 我们在powerplan的时候，知道金属最小线宽要，要怎么设置合适的通孔打法：Floorplan 规划#10；电源规划与 IR/EM#7；电源规划与 IR/EM#8；电源规划与 IR/EM#15；电源规划与 IR/EM#16
- **Q89** powerplan打powerstripe的脚本模板，要从core边界开始打，不是die边界@芯：电源规划与 IR/EM#13；电源规划与 IR/EM#14；电源规划与 IR/EM#17
- **Q90** def里面没有fdcap，可能是什么原因：GDS Out 与 Tapeout#1
- **Q91** 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流程的检查点与各阶段交付物，并标出：Floorplan 规划#1；Routing 布线#3；时序约束与 STA#2；层次化与 LEF 抽象#3；寄生提取与签核衔接#14；脚本与命令参考#13
- **Q92** 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流程的检查点与各阶段交付物，并标出：Floorplan 规划#1；流程总览、基础概念与 IP#2；流程总览、基础概念与 IP#3；流程总览、基础概念与 IP#4；流程总览、基础概念与 IP#5；流程总览、基础概念与 IP#9；流程总览、基础概念与 IP#10
- **Q93** postRoute 后 hold 违例集中在同一 clock group，除 ecoDesign：CTS 时钟树综合#3；时序收敛与 ECO#1；时序收敛与 ECO#7；时序收敛与 ECO#23
- **Q94** postRoute 后 hold 违例集中在同一 clock group，除 ecoDesign：CTS 时钟树综合#9；CTS 时钟树综合#13；时序收敛与 ECO#7
- **Q95** 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流程的检查点与各阶段交付物，并标出：GDS Out 与 Tapeout#4；GDS Out 与 Tapeout#10；流程总览、基础概念与 IP#4；流程总览、基础概念与 IP#5；流程总览、基础概念与 IP#8；流程总览、基础概念与 IP#25
- **Q96** 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流程的检查点与各阶段交付物，并标出：数据准备与初始化#8；Floorplan 规划#1；流程总览、基础概念与 IP#2；流程总览、基础概念与 IP#3
- **Q97** 写一个可直接在 Innovus 中 source 的 Tcl 脚本：遍历所有 macro，检查模：脚本与命令参考#1；脚本与命令参考#22；脚本与命令参考#38
- **Q98** 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流程的检查点与各阶段交付物，并标出：流程总览、基础概念与 IP#4；流程总览、基础概念与 IP#8；流程总览、基础概念与 IP#21；流程总览、基础概念与 IP#29
- **Q99** 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流程的检查点与各阶段交付物，并标出：GDS Out 与 Tapeout#15；流程总览、基础概念与 IP#2；流程总览、基础概念与 IP#26；流程总览、基础概念与 IP#27
- **Q100** 写一个可直接在 Innovus 中 source 的 Tcl 脚本：遍历所有 macro，检查模：脚本与命令参考#5；脚本与命令参考#8；脚本与命令参考#24；脚本与命令参考#25
- **Q101** 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流程的检查点与各阶段交付物，并标出：GDS Out 与 Tapeout#4；流程总览、基础概念与 IP#4；流程总览、基础概念与 IP#5；流程总览、基础概念与 IP#22
- **Q102** 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流程的检查点与各阶段交付物，并标出：电源规划与 IR/EM#5；物理验证 DRC/LVS/PEX#7；流程总览、基础概念与 IP#1
- **Q103** 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流程的检查点与各阶段交付物，并标出：Floorplan 规划#1；流程总览、基础概念与 IP#2；流程总览、基础概念与 IP#3
- **Q104** 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流程的检查点与各阶段交付物，并标出：Floorplan 规划#1；层次化与 LEF 抽象#31；流程总览、基础概念与 IP#2；流程总览、基础概念与 IP#3
- **Q105** 帮我写一个抓取innovus长线的脚本：脚本与命令参考#1；脚本与命令参考#2；脚本与命令参考#31
- **Q106** 请继续执行任务：时序收敛与 ECO#4；时序收敛与 ECO#8；时序收敛与 ECO#21；时序收敛与 ECO#22；脚本与命令参考#2；脚本与命令参考#8；脚本与命令参考#19
- **Q107** @芯站 帮我整理一下多电源域设计中常用门电路的名称和等效简易电路图，并解释cell的功能，整理成：低功耗与功耗分析#1；低功耗与功耗分析#2；低功耗与功耗分析#3；低功耗与功耗分析#10
- **Q108** @芯站 innovus能在后端实现哪些流程：流程总览、基础概念与 IP#6；流程总览、基础概念与 IP#12；流程总览、基础概念与 IP#23；流程总览、基础概念与 IP#24
- **Q109** @芯站 prects阶段，innovus里的optimize design无法把时序优化到理想范：Placement 与拥塞#1；Placement 与拥塞#8；时序收敛与 ECO#6；时序收敛与 ECO#29；流程总览、基础概念与 IP#6
- **Q110** prects阶段，innovus里的optimize design无法把时序优化到理想范围时怎么：Placement 与拥塞#1；Routing 布线#1；时序收敛与 ECO#1；时序收敛与 ECO#3；时序收敛与 ECO#6
- **Q111** @芯站 总结一下optdesign的修复原理以及具体修复内容：Placement 与拥塞#1；Routing 布线#1；时序收敛与 ECO#1
- **Q112** @芯站 后端中，如何避免天线效应：Routing 布线#3；Routing 布线#4；Routing 布线#20；Routing 布线#24；GDS Out 与 Tapeout#8
- **Q113** @芯站 讲一下 PT 里查一条违例、并用 size_cell 修的原理和具体落法：时序约束与 STA#28；时序收敛与 ECO#17；时序收敛与 ECO#18；时序收敛与 ECO#24；时序收敛与 ECO#25；时序收敛与 ECO#26
- **Q114** @芯站 Innovus中placeInstance 和addinst区别：Floorplan 规划#7；电源规划与 IR/EM#1；Placement 与拥塞#6；Placement 与拥塞#11
- **Q115** @芯站 给一下R0 R90和N S的对照表，一共8种：Floorplan 规划#16；脚本与命令参考#16；脚本与命令参考#40
- **Q116** @芯站 Innovus怎么获取inst的pinshape坐标：脚本与命令参考#1；脚本与命令参考#3；脚本与命令参考#27；脚本与命令参考#37
- **Q117** @芯站 CreatePhysicalPin创建时写错了net名，修改以后再执行，会覆盖吗：Floorplan 规划#13；电源规划与 IR/EM#9；脚本与命令参考#32；脚本与命令参考#35
- **Q118** 删除版图的走线用什么命令：Routing 布线#6；Routing 布线#10；Routing 布线#12；脚本与命令参考#10
- **Q119** 删buffer用什么东西：CTS 时钟树综合#4；时序收敛与 ECO#20；脚本与命令参考#17；脚本与命令参考#34
