# 08-timing-closure-eco · 时序收敛与 ECO

> 分类说明：optDesign/setOptMode、setup/hold 修复、gate sizing、ECO 流程与 ecoAddRepeater、DMSA、PT ECO。条目数 29。
> 摘要与要点来自《芯片后端问答参考来源汇总》的标题标注与引用问题上下文，未重新抓取原文；标 ⚠ 的条目引用前须实测。

### 1. CSDN zero_lz_《Innovus 时序优化完全指南》

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`时序优化` `Innovus` `时序收敛` `ECO`
- **摘要**：技术博客资料，主题为「CSDN zero_lz_《Innovus 时序优化完全指南》」。在问答汇总中被 5 个问题引用（Q20、Q69、Q93、Q110、Q111）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/zero_lz_/article/details/159786507
- **引用问题**（引用 5 次，5 个问题）：Q20 帮我检索一下 Innovus 中 setup/hold；Q69 找一个dmsa脚本或者修时序的脚本；Q93 postRoute 后 hold 违例集中在同一 clock g；Q110 prects阶段，innovus里的optimize desig；Q111 @芯站 总结一下optdesign的修复原理以及具体修复内容

### 2. CSDN 拾陆楼《innovus: ecoAddRepeater给一条net插入多个buf》

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`ECO` `Innovus` `时序收敛`
- **摘要**：技术博客资料，主题为「CSDN 拾陆楼《innovus: ecoAddRepeater给一条net插入多个buf》」。在问答汇总中被 4 个问题引用（Q77、Q78、Q79、Q80）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/m0_61544122/article/details/149903995
- **引用问题**（引用 4 次，4 个问题）：Q77 请在 common ui 中编写一个脚本：根据传入的路径名匹配不；Q78 用leagcy ui写一个对比；Q79 帮我写一个innovus的legacy ui的tcl脚本，使其能；Q80 帮我验证检查代码是否可用

### 3. 微信公众号《Innovus系列·第九篇:时序收敛全解》

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`optDesign` `setOptMode` `时序优化` `Innovus` `时序收敛` `ECO`
- **摘要**：微信公众号资料，主题为「微信公众号《Innovus系列·第九篇:时序收敛全解》」。原始汇总标注要点：optDesign 阶段默认行为、-drv 与 -incr 互斥、setOptMode 总开关。在问答汇总中被 4 个问题引用（Q8、Q20、Q69、Q110）。
- **关键要点**：
  - optDesign 阶段默认行为
  - -drv 与 -incr 互斥
  - setOptMode 总开关
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzUyMjk4MDI4MA==&mid=2247484691&idx=1&sn=42a808498914da8fb348c9321a1dd856
- **引用问题**（引用 4 次，4 个问题）：Q8 为什么place阶段给BLOCK的模拟pin上加上了buff？；Q20 帮我检索一下 Innovus 中 setup/hold；Q69 找一个dmsa脚本或者修时序的脚本；Q110 prects阶段，innovus里的optimize desig

### 4. iOpenV《Insert buffer/inverter through ecoAddRepeater in Innovus》

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`ecoAddRepeater` `ECO` `Innovus` `时序收敛`
- **摘要**：技术博客/社区资料，主题为「iOpenV《Insert buffer/inverter through ecoAddRepeater in Innovus》」。在问答汇总中被 3 个问题引用（Q79、Q80、Q106）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://iopenv.com/V99QRUUJ8/Insert-bufferinverter-through-ecoAddRepeater-in-Innovus
- **引用问题**（引用 3 次，3 个问题）：Q79 帮我写一个innovus的legacy ui的tcl脚本，使其能；Q80 帮我验证检查代码是否可用；Q106 请继续执行任务

### 5. GitHub zhang3x7/innovus_command

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`ecoRoute` `ecoPlace` `ECO` `脚本` `Innovus` `时序收敛`
- **摘要**：开源仓库资料，主题为「GitHub zhang3x7/innovus_command」。原始汇总标注要点：ecoRoute/ecoPlace ECO 脚本骨架。在问答汇总中被 2 个问题引用（Q71、Q87）。
- **关键要点**：
  - ecoRoute/ecoPlace ECO 脚本骨架
- **原文链接**：https://github.com/zhang3x7/innovus_command/blob/main/basic_innovus_command.md
- **引用问题**（引用 2 次，2 个问题）：Q71 lef修改了一些pin的方向，这个重新读入以后会影响什么，是否需；Q87 def里面没有fdcap，可能是什么原因

### 6. Zheng-Jiakun/digital-flow, Standard Digital Design Flow

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`optDesign` `setOptMode` `CTS` `path group` `时序优化` `时序收敛` `ECO`
- **摘要**：开源仓库资料，主题为「Zheng-Jiakun/digital-flow, Standard Digital Design Flow」。原始汇总标注要点：optDesign -preCTS、setOptMode、path group、CTS 前约束更新。在问答汇总中被 2 个问题引用（Q109、Q110）。
- **关键要点**：
  - optDesign -preCTS
  - setOptMode
  - path group
  - CTS 前约束更新
- **原文链接**：https://github.com/Zheng-Jiakun/digital-flow
- **引用问题**（引用 2 次，2 个问题）：Q109 @芯站 prects阶段，innovus里的optimize d；Q110 prects阶段，innovus里的optimize desig

### 7. ic《时序收敛的物理实现：Cadence Innovus中的约束设置与Setup/Hold违例修复》

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`Innovus` `时序收敛` `ECO`
- **摘要**：技术博客/社区资料，主题为「ic《时序收敛的物理实现：Cadence Innovus中的约束设置与Setup/Hold违例修复》」。原始汇总标注要点：含未核实命令，仅参考思路。在问答汇总中被 2 个问题引用（Q93、Q94）。
- **关键要点**：
  - 含未核实命令，仅参考思路
- **原文链接**：https://www.21ic.com/article/1003482.html
- **引用问题**（引用 2 次，2 个问题）：Q93 postRoute 后 hold 违例集中在同一 clock g；Q94 postRoute 后 hold 违例集中在同一 clock g
- **可信度**：⚠ 含未核实命令，仅参考思路

### 8. loc 与 -offLoadAtLoc 区别

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`时序收敛` `ECO`
- **摘要**：技术博客资料，主题为「loc 与 -offLoadAtLoc 区别」。在问答汇总中被 2 个问题引用（Q79、Q106）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://ic16thfloor.blog.csdn.net/article/details/139830543
- **引用问题**（引用 2 次，2 个问题）：Q79 帮我写一个innovus的legacy ui的tcl脚本，使其能；Q106 请继续执行任务

### 9. pdVerse — Innovus Post-Route Optimisation Checks

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`timeDesign` `optDesign` `时序优化` `Innovus` `时序收敛` `ECO`
- **摘要**：社区手册（pdVerse）资料，主题为「pdVerse — Innovus Post-Route Optimisation Checks」。原始汇总标注要点：命令速查，含 timeDesign/optDesign 各开关的行为与副作用。在问答汇总中被 2 个问题引用（Q19、Q20）。
- **关键要点**：
  - 命令速查，含 timeDesign/optDesign 各开关的行为与副作用
- **原文链接**：https://pdverse.net/innovus/chapter-12
- **引用问题**（引用 2 次，2 个问题）：Q19 legacy ui下，各个步骤需要吐出的报告以及指令；Q20 帮我检索一下 Innovus 中 setup/hold

### 10. pdVerse《What is DMSA, and why fix ECOs across all scenarios at once?》

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`set_host_options` `DMSA` `ECO` `时序收敛`
- **摘要**：社区手册（pdVerse）资料，主题为「pdVerse《What is DMSA, and why fix ECOs across all scenarios at once?》」。原始汇总标注要点：manager/worker、set_host_options、remote_execute、ECO。在问答汇总中被 2 个问题引用（Q69、Q70）。
- **关键要点**：
  - manager/worker
  - set_host_options
  - remote_execute
  - ECO
- **原文链接**：https://pdverse.net/prepsprint/pnr/dmsa-basics
- **引用问题**（引用 2 次，2 个问题）：Q69 找一个dmsa脚本或者修时序的脚本；Q70 给我一个pt侧的

### 11. pdverse《ECO and incremental requalification》

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`ECO` `时序收敛`
- **摘要**：社区手册（pdVerse）资料，主题为「pdverse《ECO and incremental requalification》」。在问答汇总中被 2 个问题引用（Q77、Q78）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://pdverse.net/pnr-cheat-sheets/innovus-stage-15
- **引用问题**（引用 2 次，2 个问题）：Q77 请在 common ui 中编写一个脚本：根据传入的路径名匹配不；Q78 用leagcy ui写一个对比

### 12. 《DMSA(Distributed multi-scenario analysis)》

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`DMSA` `时序收敛` `ECO`
- **摘要**：技术博客资料，主题为「《DMSA(Distributed multi-scenario analysis)》」。原始汇总标注要点：-multi_scenario 启动、工作目录。在问答汇总中被 2 个问题引用（Q69、Q70）。
- **关键要点**：
  - -multi_scenario 启动
  - 工作目录
- **原文链接**：https://blog.csdn.net/m0_61544122/article/details/126656276
- **引用问题**（引用 2 次，2 个问题）：Q69 找一个dmsa脚本或者修时序的脚本；Q70 给我一个pt侧的

### 13. CSDN wenku

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`write_eco` `ECO` `Innovus` `时序收敛`
- **摘要**：CSDN 文库问答资料，主题为「CSDN wenku」。原始汇总标注要点：write_eco -format innovus 导出。在问答汇总中被 1 个问题引用（Q70）。
- **关键要点**：
  - write_eco -format innovus 导出
- **原文链接**：https://wenku.csdn.net/answer/61fqzqr20psm
- **引用问题**（引用 1 次，1 个问题）：Q70 给我一个pt侧的

### 14. CSDN — Innovus 零基础 LAB Day8

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`timeDesign` `set_global` `hold` `Innovus` `时序收敛` `ECO`
- **摘要**：技术博客资料，主题为「CSDN — Innovus 零基础 LAB Day8」。原始汇总标注要点：timeDesign ± -hold、set_global timing_enable_simultaneous_setup_hold_mode。在问答汇总中被 1 个问题引用（Q20）。
- **关键要点**：
  - timeDesign ± -hold
  - set_global timing_enable_simultaneous_setup_hold_mode
- **原文链接**：https://blog.csdn.net/weixin_37584728/article/details/143439892
- **引用问题**（引用 1 次，1 个问题）：Q20 帮我检索一下 Innovus 中 setup/hold

### 15. CSDN — PostCTS 阶段 optDesign 配置与避坑

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`optDesign` `CTS` `时序优化` `时序收敛` `ECO`
- **摘要**：技术博客资料，主题为「CSDN — PostCTS 阶段 optDesign 配置与避坑」。在问答汇总中被 1 个问题引用（Q20）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/zero_lz_/article/details/159687576
- **引用问题**（引用 1 次，1 个问题）：Q20 帮我检索一下 Innovus 中 setup/hold

### 16. EDAboard

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`write_changes` `ECO` `签核` `时序收敛`
- **摘要**：技术论坛资料，主题为「EDAboard」。原始汇总标注要点：PT ECO 修复 + write_changes 导出惯例。在问答汇总中被 1 个问题引用（Q70）。
- **关键要点**：
  - PT ECO 修复 + write_changes 导出惯例
- **原文链接**：https://www.edaboard.com/threads/248811
- **引用问题**（引用 1 次，1 个问题）：Q70 给我一个pt侧的

### 17. EcrioniX, Fixing Setup Violations

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`report_timing` `size_cell` `时序收敛` `ECO`
- **摘要**：技术博客/社区资料，主题为「EcrioniX, Fixing Setup Violations」。原始汇总标注要点：report_timing 找 Incr 最大 cell、size_cell 实例、min/max 双向复检。在问答汇总中被 1 个问题引用（Q113）。
- **关键要点**：
  - report_timing 找 Incr 最大 cell
  - size_cell 实例
  - min/max 双向复检
- **原文链接**：https://ecrionix.org/sta/day-12-fixing-setup-violations
- **引用问题**（引用 1 次，1 个问题）：Q113 @芯站 讲一下 PT 里查一条违例、并用 size_cell 修

### 18. GitHub samuelePasquale17, PrimeTime Synopsys commands

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`size_cell` `get_alternative_lib_cells` `签核` `PrimeTime` `时序收敛` `ECO`
- **摘要**：开源仓库资料，主题为「GitHub samuelePasquale17, PrimeTime Synopsys commands」。原始汇总标注要点：size_cell 跨 Vt 库写法、get_alternative_lib_cells。在问答汇总中被 1 个问题引用（Q113）。
- **关键要点**：
  - size_cell 跨 Vt 库写法
  - get_alternative_lib_cells
- **原文链接**：https://github.com/samuelePasquale17/SODS_powerMinimization/blob/main/Primetime_Synopsys_commands.md
- **引用问题**（引用 1 次，1 个问题）：Q113 @芯站 讲一下 PT 里查一条违例、并用 size_cell 修

### 19. IC Design Tips《Tips on How to Fix Setup Time Violations》

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`时序收敛` `ECO`
- **摘要**：技术博客/社区资料，主题为「IC Design Tips《Tips on How to Fix Setup Time Violations》」。在问答汇总中被 1 个问题引用（Q77）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.icdesigntips.com/2020/10/tips-on-how-to-fix-setup-time-violations.html
- **引用问题**（引用 1 次，1 个问题）：Q77 请在 common ui 中编写一个脚本：根据传入的路径名匹配不

### 20. PDVerse PnR Handbook — ICC2 remove_cells 用法、remove_buffer

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`remove_cells` `remove_buffer` `签核` `时序收敛` `ECO`
- **摘要**：社区手册（pdVerse）资料，主题为「PDVerse PnR Handbook — ICC2 remove_cells 用法、remove_buffer」。原始汇总标注要点：PT what-if。在问答汇总中被 1 个问题引用（Q119）。
- **关键要点**：
  - PT what-if
- **原文链接**：https://pdverse.net/prepsprint/pnr/pt-what-if-eco
- **引用问题**（引用 1 次，1 个问题）：Q119 删buffer用什么东西

### 21. ecoAddRepeater 实战

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`ecoAddRepeater` `ECO` `时序收敛`
- **摘要**：技术博客资料，主题为「ecoAddRepeater 实战」。在问答汇总中被 1 个问题引用（Q106）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/2601_94933057/article/details/160881882
- **引用问题**（引用 1 次，1 个问题）：Q106 请继续执行任务

### 22. ecoAddRepeater 实战

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`ecoAddRepeater` `ECO` `时序收敛`
- **摘要**：技术博客资料，主题为「ecoAddRepeater 实战」。在问答汇总中被 1 个问题引用（Q106）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/weixin_42520573/article/details/167053776
- **引用问题**（引用 1 次，1 个问题）：Q106 请继续执行任务

### 23. hqwc《setOptMode 全解析》

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`setOptMode` `时序收敛` `ECO`
- **摘要**：技术博客/社区资料，主题为「hqwc《setOptMode 全解析》」。在问答汇总中被 1 个问题引用（Q93）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：http://www.hqwc.cn/a/1809795.html
- **引用问题**（引用 1 次，1 个问题）：Q93 postRoute 后 hold 违例集中在同一 clock g

### 24. pdVerse, Gate Sizing Basics

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`签核` `时序收敛` `ECO`
- **摘要**：社区手册（pdVerse）资料，主题为「pdVerse, Gate Sizing Basics」。原始汇总标注要点：upsizing 的收益与前级输入电容代价、PT 默认只用 sizing。在问答汇总中被 1 个问题引用（Q113）。
- **关键要点**：
  - upsizing 的收益与前级输入电容代价
  - PT 默认只用 sizing
- **原文链接**：https://pdverse.net/prepsprint/pnr/gate-sizing-basics
- **引用问题**（引用 1 次，1 个问题）：Q113 @芯站 讲一下 PT 里查一条违例、并用 size_cell 修

### 25. pdVerse, PrimeTime ↔ ICC2 ECO loop

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`write_changes` `ECO` `签核` `PrimeTime` `时序收敛`
- **摘要**：社区手册（pdVerse）资料，主题为「pdVerse, PrimeTime ↔ ICC2 ECO loop」。原始汇总标注要点：write_changes、单 session 顺序修、重提取复验、stall 判断。在问答汇总中被 1 个问题引用（Q113）。
- **关键要点**：
  - write_changes
  - 单 session 顺序修
  - 重提取复验
  - stall 判断
- **原文链接**：https://pdverse.net/prepsprint/pnr/pt-icc2-eco-loop
- **引用问题**（引用 1 次，1 个问题）：Q113 @芯站 讲一下 PT 里查一条违例、并用 size_cell 修

### 26. pdVerse, Swap cell to faster drive strength with size_cell during PT ECO

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`size_cell` `write_changes` `ECO` `hold` `签核` `时序收敛`
- **摘要**：社区手册（pdVerse）资料，主题为「pdVerse, Swap cell to faster drive strength with size_cell during PT ECO」。原始汇总标注要点：语法、只改 timing model、hold 副作用、write_changes。在问答汇总中被 1 个问题引用（Q113）。
- **关键要点**：
  - 语法
  - 只改 timing model
  - hold 副作用
  - write_changes
- **原文链接**：https://pdverse.net/prepsprint/sta/how-do-you-swap-a-cell-to-a-faster-drive-strength-with-size-cell-during-a-primetime-eco
- **引用问题**（引用 1 次，1 个问题）：Q113 @芯站 讲一下 PT 里查一条违例、并用 size_cell 修

### 27. pdVerse《The ECO Flow, Explained Simply》

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`ECO` `时序收敛`
- **摘要**：社区手册（pdVerse）资料，主题为「pdVerse《The ECO Flow, Explained Simply》」。原始汇总标注要点：set_eco_options margin 用法。在问答汇总中被 1 个问题引用（Q70）。
- **关键要点**：
  - set_eco_options margin 用法
- **原文链接**：https://pdverse.net/the-eco-flow-explained-simply
- **引用问题**（引用 1 次，1 个问题）：Q70 给我一个pt侧的

### 28. pdVerse《What does write_changes do...》

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`write_changes` `fix_eco_timing` `ECO` `时序收敛`
- **摘要**：社区手册（pdVerse）资料，主题为「pdVerse《What does write_changes do...》」。原始汇总标注要点：fix_eco_timing → write_changes 两步交接。在问答汇总中被 1 个问题引用（Q70）。
- **关键要点**：
  - fix_eco_timing → write_changes 两步交接
- **原文链接**：https://pdverse.net/prepsprint/sta/what-does-write-changes-do-at-the-end-of-a-primetime-eco-session
- **引用问题**（引用 1 次，1 个问题）：Q70 给我一个pt侧的

### 29. setOptMode 全解析：Innovus 时序优化命令使用指南

- **分类**：时序收敛与 ECO
- **标签（关键词）**：`setOptMode` `时序优化` `Innovus` `时序收敛` `ECO`
- **摘要**：技术博客/社区资料，主题为「setOptMode 全解析：Innovus 时序优化命令使用指南」。在问答汇总中被 1 个问题引用（Q109）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://kwkr.cn/news/397320
- **引用问题**（引用 1 次，1 个问题）：Q109 @芯站 prects阶段，innovus里的optimize d
