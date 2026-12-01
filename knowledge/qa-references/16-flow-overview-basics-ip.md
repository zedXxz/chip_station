# 16-flow-overview-basics-ip · 流程总览、基础概念与 IP

> 分类说明：全流程 stage map、各阶段交付物与 checkpoint、课程大纲、基础概念（SDF/CDL/VCS/tapeout）、IP 与专用宏（eFuse/OTP、标准单元库）。条目数 30。
> 摘要与要点来自《芯片后端问答参考来源汇总》的标题标注与引用问题上下文，未重新抓取原文；标 ⚠ 的条目引用前须实测。

### 1. Innovus Block Implementation with Stylus Common UI

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`Common UI` `Innovus` `全流程`
- **摘要**：官方文档/产品页资料，主题为「Innovus Block Implementation with Stylus Common UI」。在问答汇总中被 6 个问题引用（Q76、Q77、Q78、Q83、Q86、Q102）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.cadence.com/content/cadence-www/global/en_US/home/training/all-courses/86222.html
  - 镜像：https://www.cadence.com/en_US/home/training/all-courses/86222.html
- **引用问题**（引用 6 次，6 个问题）：Q76 继续；Q77 请在 common ui 中编写一个脚本：根据传入的路径名匹配不；Q78 用leagcy ui写一个对比；Q83 写一个commonui 脚本，抓取长线；Q86 lef形状不规则的情况下，应该怎么抽取lef？或者BLOCK放在；Q102 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流
- **可信度**：官方

### 2. 21IC《数字IC后端流程：从布局到DRC签核的关键操作节点》

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`签核` `全流程`
- **摘要**：技术博客/社区资料，主题为「21IC《数字IC后端流程：从布局到DRC签核的关键操作节点》」。在问答汇总中被 5 个问题引用（Q92、Q96、Q99、Q103、Q104）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.21ic.com/a/1006664.html
  - 镜像：https://www.21ic.com/article/1006664.html
- **引用问题**（引用 5 次，5 个问题）：Q92 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q96 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q99 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q103 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q104 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 3. 《Innovus数字后端流程从网表到GDS：关键步骤与避坑指南》

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`netlist` `GDS` `Innovus` `全流程`
- **摘要**：技术博客资料，主题为「《Innovus数字后端流程从网表到GDS：关键步骤与避坑指南》」。在问答汇总中被 4 个问题引用（Q92、Q96、Q103、Q104）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/weixin_29194255/article/details/170135759
- **引用问题**（引用 4 次，4 个问题）：Q92 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q96 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q103 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q104 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 4. 博客园《数字芯片设计到生产全流程：23 个关键步骤详解》

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`全流程`
- **摘要**：技术博客/社区资料，主题为「博客园《数字芯片设计到生产全流程：23 个关键步骤详解》」。原始汇总标注要点：ASIC。在问答汇总中被 4 个问题引用（Q92、Q95、Q98、Q101）。
- **关键要点**：
  - ASIC
- **原文链接**：https://www.cnblogs.com/knight-gjf/p/23303240
- **引用问题**（引用 4 次，4 个问题）：Q92 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q95 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q98 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q101 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 5. DenseChip《PD Flow Overview — RTL to GDSII》

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`RTL` `congestion` `GDS` `floorplan` `MMMC` `全流程`
- **摘要**：技术博客/社区资料，主题为「DenseChip《PD Flow Overview — RTL to GDSII》」。原始汇总标注要点：各阶段 stage map、checkpoint 问题清单、"floorplan drives 80% of congestion pain"。在问答汇总中被 3 个问题引用（Q92、Q95、Q101）。
- **关键要点**：
  - 各阶段 stage map
  - checkpoint 问题清单
  - "floorplan drives 80% of congestion pain"
- **原文链接**：https://densechip.com/topics/pd/pd-flow-overview
- **引用问题**（引用 3 次，3 个问题）：Q92 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q95 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q101 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 6. Cadence, Innovus Implementation System Datasheet

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`Innovus` `全流程`
- **摘要**：官方文档/产品页资料，主题为「Cadence, Innovus Implementation System Datasheet」。在问答汇总中被 2 个问题引用（Q108、Q109）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://cadence.com/en_US/home/resources/datasheets/innovus-implementation-system-ds.html
- **引用问题**（引用 2 次，2 个问题）：Q108 @芯站 innovus能在后端实现哪些流程；Q109 @芯站 prects阶段，innovus里的optimize d
- **可信度**：官方

### 7. INNOVUS Training Notes · Jim Wang

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`Innovus` `全流程`
- **摘要**：高校/竞赛/标准课程资料，主题为「INNOVUS Training Notes · Jim Wang」。在问答汇总中被 2 个问题引用（Q5、Q6）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://jimwang99.github.io/posts/chip-design/innovus-training-notes/
- **引用问题**（引用 2 次，2 个问题）：Q5 innovus怎么调整时钟tree；Q6 时钟tree上的phase shift是什么

### 8. 公众号 IC DAILY《数字后端全流程：从网表到 GDS 的十五站旅程》

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`GDS` `netlist` `全流程`
- **摘要**：微信公众号资料，主题为「公众号 IC DAILY《数字后端全流程：从网表到 GDS 的十五站旅程》」。在问答汇总中被 2 个问题引用（Q95、Q98）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzkzMTY1MTk0MA==&mid=2247483695&idx=1&sn=bb677eadb58df9bc8bbae1803116a9f8
- **引用问题**（引用 2 次，2 个问题）：Q95 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q98 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 9. Auburn University《ASIC Physical Design Standard-Cell Design Flow》

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`全流程`
- **摘要**：高校/竞赛/标准课程资料，主题为「Auburn University《ASIC Physical Design Standard-Cell Design Flow》」。在问答汇总中被 1 个问题引用（Q92）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.eng.auburn.edu/~nelsovp/courses/elec5250_6250/slides/ASIC%20Layout_2%20%20Digital%20Innovus.pdf
- **引用问题**（引用 1 次，1 个问题）：Q92 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 10. CSDN LOVEQwei《数字后端阶段的基础理解》

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`全流程`
- **摘要**：技术博客资料，主题为「CSDN LOVEQwei《数字后端阶段的基础理解》」。原始汇总标注要点：各阶段文件变化表、指标表。在问答汇总中被 1 个问题引用（Q92）。
- **关键要点**：
  - 各阶段文件变化表
  - 指标表
- **原文链接**：https://blog.csdn.net/LOVEQwei/article/details/158844200
- **引用问题**（引用 1 次，1 个问题）：Q92 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 11. Cornell ECE 6745 Lab 8

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`全流程`
- **摘要**：高校/竞赛/标准课程资料，主题为「Cornell ECE 6745 Lab 8」。原始汇总标注要点：真实跑通的完整命令序列，可作流程骨架。在问答汇总中被 1 个问题引用（Q20）。
- **关键要点**：
  - 真实跑通的完整命令序列，可作流程骨架
- **原文链接**：https://cornell-ece6745.github.io/ece6745-mkdocs/ece6745-lab8
- **引用问题**（引用 1 次，1 个问题）：Q20 帮我检索一下 Innovus 中 setup/hold

### 12. EcrioniX, EDA Tools — Innovus & ICC2 完整流程与 Tcl 命令对照

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`Tcl` `Innovus` `全流程`
- **摘要**：技术博客/社区资料，主题为「EcrioniX, EDA Tools — Innovus & ICC2 完整流程与 Tcl 命令对照」。在问答汇总中被 1 个问题引用（Q108）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://ecrionix.org/physical-design/day-13-enhanced
- **引用问题**（引用 1 次，1 个问题）：Q108 @芯站 innovus能在后端实现哪些流程

### 13. Kb eFuse OTP IP 的 BL 感测 margin 设计

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`IP` `eFuse` `OTP` `全流程`
- **摘要**：专利/论文资料，主题为「Kb eFuse OTP IP 的 BL 感测 margin 设计」。原始汇总标注要点：可变上拉负载补偿熔丝电阻漂移。在问答汇总中被 1 个问题引用（Q33）。
- **关键要点**：
  - 可变上拉负载补偿熔丝电阻漂移
- **原文链接**：https://koreascience.or.kr/article/JAKO201120956423087.page
- **引用问题**（引用 1 次，1 个问题）：Q33 BL线上压降是指什么？

### 14. M31 Standard Cell Library

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`全流程`
- **摘要**：官方文档/产品页资料，主题为「M31 Standard Cell Library」。原始汇总标注要点：PMK 定义。在问答汇总中被 1 个问题引用（Q58）。
- **关键要点**：
  - PMK 定义
- **原文链接**：https://www.m31tech.com/product/m31-standard-cell-library
- **引用问题**（引用 1 次，1 个问题）：Q58 帮我查找mtcmos/iso/levelshift的gds
- **可信度**：官方

### 15. MXIC 0.18μm OTP IP

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`IP` `OTP` `全流程`
- **摘要**：技术博客/社区资料，主题为「MXIC 0.18μm OTP IP」。原始汇总标注要点：10 μs/bit 编程，500 ns 读取周期。在问答汇总中被 1 个问题引用（Q32）。
- **关键要点**：
  - 10 μs/bit 编程，500 ns 读取周期
- **原文链接**：http://semiiphub.com/ip/datasheet/512x1-bits-otp-one-time-programmable-ip-mxic-0-18um-1-8v-5v-cmos-18b-process-using-5v-devices-only-15311
- **引用问题**（引用 1 次，1 个问题）：Q32 IP的编程时间是什么？

### 16. OTP 存储装置专利：单元数增加导致 WL/BL 上 IR 降加重、远端单元低阈值补偿方案

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`OTP` `全流程`
- **摘要**：专利/论文资料，主题为「OTP 存储装置专利：单元数增加导致 WL/BL 上 IR 降加重、远端单元低阈值补偿方案」。在问答汇总中被 1 个问题引用（Q33）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://patents.google.com/patent/TW202508419A/zh
- **引用问题**（引用 1 次，1 个问题）：Q33 BL线上压降是指什么？

### 17. Silvaco 标准单元库 IP

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`IP` `LEF` `Liberty` `GDS` `全流程`
- **摘要**：官方文档/产品页资料，主题为「Silvaco 标准单元库 IP」。原始汇总标注要点：Liberty+LEF+GDSII 交付口径。在问答汇总中被 1 个问题引用（Q58）。
- **关键要点**：
  - Liberty+LEF+GDSII 交付口径
- **原文链接**：https://silvaco.com/products/design/design-ip/foundation-ip/standard-cell/
- **引用问题**（引用 1 次，1 个问题）：Q58 帮我查找mtcmos/iso/levelshift的gds
- **可信度**：官方

### 18. TSMC 22nm eFuse OTP 宏：编程/读取时序、TPGM 12μs、field vs tester program 条件

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`eFuse` `OTP` `全流程`
- **摘要**：技术博客/社区资料，主题为「TSMC 22nm eFuse OTP 宏：编程/读取时序、TPGM 12μs、field vs tester program 条件」。在问答汇总中被 1 个问题引用（Q32）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.hqwc.cn/a/1953735.html
- **引用问题**（引用 1 次，1 个问题）：Q32 IP的编程时间是什么？

### 19. eFuse 失效分析与可靠性设计

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`eFuse` `IR drop` `时序优化` `全流程`
- **摘要**：技术博客/社区资料，主题为「eFuse 失效分析与可靠性设计」。原始汇总标注要点：版图线宽/线形优化避免压降、编程浪涌电流、编程电源状态影响。在问答汇总中被 1 个问题引用（Q33）。
- **关键要点**：
  - 版图线宽/线形优化避免压降
  - 编程浪涌电流
  - 编程电源状态影响
- **原文链接**：https://www.chinaaet.com/resource/down/2000005071
- **引用问题**（引用 1 次，1 个问题）：Q33 BL线上压降是指什么？

### 20. μm CIS 工艺 128-bit eFuse OTP IP

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`IP` `eFuse` `OTP` `全流程`
- **摘要**：专利/论文资料，主题为「μm CIS 工艺 128-bit eFuse OTP IP」。原始汇总标注要点：200 μs 编程时间，VPGM 4.6V。在问答汇总中被 1 个问题引用（Q32）。
- **关键要点**：
  - 200 μs 编程时间，VPGM 4.6V
- **原文链接**：https://journal.whioce.com/index.php/csnt/article/download/353/325/1280
- **引用问题**（引用 1 次，1 个问题）：Q32 IP的编程时间是什么？

### 21. 《数字后端物理设计面试核心：STA、CTS、低功耗与 ECO 实战解析》

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`STA` `CTS` `ECO` `低功耗` `面试` `全流程`
- **摘要**：技术博客资料，主题为「《数字后端物理设计面试核心：STA、CTS、低功耗与 ECO 实战解析》」。在问答汇总中被 1 个问题引用（Q98）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/weixin_31682031/article/details/161714214
- **引用问题**（引用 1 次，1 个问题）：Q98 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 22. 《数字后端设计 EDA 工具全景指南》

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`全流程`
- **摘要**：技术博客资料，主题为「《数字后端设计 EDA 工具全景指南》」。原始汇总标注要点：主干流程与伴随输出清单。在问答汇总中被 1 个问题引用（Q101）。
- **关键要点**：
  - 主干流程与伴随输出清单
- **原文链接**：https://blog.csdn.net/2403_88861057/article/details/165714284
- **引用问题**（引用 1 次，1 个问题）：Q101 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 23. 中科信软，《基于 Cadence Innovus 的物理实现优化培训课程》大纲

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`时序优化` `Innovus` `全流程`
- **摘要**：技术博客/社区资料，主题为「中科信软，《基于 Cadence Innovus 的物理实现优化培训课程》大纲」。原始汇总标注要点：中文阶段分解。在问答汇总中被 1 个问题引用（Q108）。
- **关键要点**：
  - 中文阶段分解
- **原文链接**：https://www.zksoft.org/e/action/ShowInfo.php?classid=404&id=9606
- **引用问题**（引用 1 次，1 个问题）：Q108 @芯站 innovus能在后端实现哪些流程

### 24. 中科信软，《数字后端物理设计：布局布线》课程大纲

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`routing` `Innovus` `全流程`
- **摘要**：技术博客/社区资料，主题为「中科信软，《数字后端物理设计：布局布线》课程大纲」。原始汇总标注要点：Innovus/ICC2。在问答汇总中被 1 个问题引用（Q108）。
- **关键要点**：
  - Innovus/ICC2
- **原文链接**：https://www.zksoft.org/e/action/ShowInfo.php?classid=404&id=9828
- **引用问题**（引用 1 次，1 个问题）：Q108 @芯站 innovus能在后端实现哪些流程

### 25. 嵌云网《芯片研发返工成本解析与风险控制策略》

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`全流程`
- **摘要**：技术博客/社区资料，主题为「嵌云网《芯片研发返工成本解析与风险控制策略》」。原始汇总标注要点：返工成本与蝴蝶效应。在问答汇总中被 1 个问题引用（Q95）。
- **关键要点**：
  - 返工成本与蝴蝶效应
- **原文链接**：https://kaifayun.com/article/weixin_30175731/1095833
- **引用问题**（引用 1 次，1 个问题）：Q95 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 26. 数字IC设计入门指南：从RTL到GDS的完整流程

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`全流程`
- **摘要**：技术博客/社区资料，主题为「数字IC设计入门指南：从RTL到GDS的完整流程」。原始汇总标注要点：成电国芯。在问答汇总中被 1 个问题引用（Q99）。
- **关键要点**：
  - 成电国芯
- **原文链接**：https://www.fpgalearn.com/40447.html
- **引用问题**（引用 1 次，1 个问题）：Q99 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 27. 数字后端实现流程详解：Cadence Innovus Stylus CUI 完整设计流

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`LUI/CUI` `Common UI` `Innovus` `全流程`
- **摘要**：技术博客/社区资料，主题为「数字后端实现流程详解：Cadence Innovus Stylus CUI 完整设计流」。原始汇总标注要点：icinfra。在问答汇总中被 1 个问题引用（Q99）。
- **关键要点**：
  - icinfra
- **原文链接**：https://icinfra.cn/posts/digital-backend-implementation-flow-cadence-innovus/
- **引用问题**（引用 1 次，1 个问题）：Q99 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 28. 概伦电子 eFuse IP

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`IP` `eFuse` `全流程`
- **摘要**：官方文档/产品页资料，主题为「概伦电子 eFuse IP」。原始汇总标注要点：20 μs 编程 / 200 ns 读取。在问答汇总中被 1 个问题引用（Q32）。
- **关键要点**：
  - 20 μs 编程 / 200 ns 读取
- **原文链接**：https://www.khai-long.com/products/ip_design/eFUSE.html
- **引用问题**（引用 1 次，1 个问题）：Q32 IP的编程时间是什么？
- **可信度**：官方

### 29. 灏天文库《从 RTL 到 GDSII：数字后端之旅》

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`RTL` `GDS` `全流程`
- **摘要**：技术博客/社区资料，主题为「灏天文库《从 RTL 到 GDSII：数字后端之旅》」。在问答汇总中被 1 个问题引用（Q98）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://aiknowledge.cn/article/20149-6-3
- **引用问题**（引用 1 次，1 个问题）：Q98 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 30. 电编程 eFuse 专利：编程要求高电压大电流，因此采用宽位线和宽地线减小编程回路压降、非选中 BL 接地

- **分类**：流程总览、基础概念与 IP
- **标签（关键词）**：`eFuse` `IR drop` `全流程`
- **摘要**：专利/论文资料，主题为「电编程 eFuse 专利：编程要求高电压大电流，因此采用宽位线和宽地线减小编程回路压降、非选中 BL 接地」。在问答汇总中被 1 个问题引用（Q33）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://patents.google.com/patent/EP1920441A4/ja
- **引用问题**（引用 1 次，1 个问题）：Q33 BL线上压降是指什么？
