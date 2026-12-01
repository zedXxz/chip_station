# 07-sta-constraints · 时序约束与 STA

> 分类说明：SDC、derate/OCV/AOCV/POCV、false path、group_path/path group、I/O 约束、MMMC/rc corner、timing report 解读、slack、接口时序。条目数 48。
> 摘要与要点来自《芯片后端问答参考来源汇总》的标题标注与引用问题上下文，未重新抓取原文；标 ⚠ 的条目引用前须实测。

### 1. Interface Timing Challenges and Solutions at Block Level

- **分类**：时序约束与 STA
- **标签（关键词）**：`skew group` `STA`
- **摘要**：技术博客/社区资料，主题为「Interface Timing Challenges and Solutions at Block Level」。原始汇总标注要点：Design-Reuse，insertion_delay -pin 与 exclusive skew group 实战。在问答汇总中被 2 个问题引用（Q4、Q5）。
- **关键要点**：
  - Design-Reuse，insertion_delay -pin 与 exclusive skew group 实战
- **原文链接**：https://us.design-reuse.com/articles/47437/interface-timing-challenges-and-solutions-at-block-level.html
  - 镜像：https://www.dr-ipms.com/article/61168-interface-timing-challenges-and-solutions-at-block-level/
  - 镜像：https://www.design-reuse.com/article/61168-interface-timing-challenges-and-solutions-at-block-level/
- **引用问题**（引用 3 次，2 个问题）：Q4 sdc里面的约束相对严格，pt里面时序约束宽松，实际要求按照pt；Q5 innovus怎么调整时钟tree

### 2. MMMC create vs activate、hold 灾难排查 —— pdVerse： ；公众号《Innovus Hold 违例救援手册》

- **分类**：时序约束与 STA
- **标签（关键词）**：`MMMC` `hold` `Innovus` `STA`
- **摘要**：社区手册（pdVerse）资料，主题为「MMMC create vs activate、hold 灾难排查 —— pdVerse： ；公众号《Innovus Hold 违例救援手册》」。在问答汇总中被 2 个问题引用（Q13、Q91）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://pdverse.net/prepsprint/mmmc/create-vs-activate-analysis-view
- **引用问题**（引用 2 次，2 个问题）：Q13 在chip维护了一段时间之后能不能增加viewdefinitio；Q91 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 3. MMMC 配置命令中文详解

- **分类**：时序约束与 STA
- **标签（关键词）**：`MMMC` `STA`
- **摘要**：技术博客资料，主题为「MMMC 配置命令中文详解」。在问答汇总中被 2 个问题引用（Q13、Q41）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/zero_lz_/article/details/159763445
- **引用问题**（引用 2 次，2 个问题）：Q13 在chip维护了一段时间之后能不能增加viewdefinitio；Q41 你的标注的参考文献是不是丢失了？

### 4. maaldaar PT-derate

- **分类**：时序约束与 STA
- **标签（关键词）**：`derate` `签核` `STA`
- **摘要**：技术博客/社区资料，主题为「maaldaar PT-derate」。原始汇总标注要点：PT 侧语法与 -increment 例子。在问答汇总中被 2 个问题引用（Q3、Q12）。
- **关键要点**：
  - PT 侧语法与 -increment 例子
- **原文链接**：http://www.maaldaar.com/index.php/vlsi-cad-design-flow/static-timing-analysis-sta/pt-derate
  - 镜像：https://maaldaar.com/index.php/vlsi-cad-design-flow/static-timing-analysis-sta/pt-derate
- **引用问题**（引用 2 次，2 个问题）：Q3 set timing derate怎么用；Q12 increment怎么用

### 5. 官方命令行为与 set_analysis_view 全量重置语义

- **分类**：时序约束与 STA
- **标签（关键词）**：`set_analysis_view` `MMMC` `STA`
- **摘要**：社区手册（pdVerse）资料，主题为「官方命令行为与 set_analysis_view 全量重置语义」。在问答汇总中被 2 个问题引用（Q11、Q13）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://pdverse.net/innovus/chapter-3
- **引用问题**（引用 2 次，2 个问题）：Q11 帮我检索一下 Innovus 中 derate在哪里加；Q13 在chip维护了一段时间之后能不能增加viewdefinitio

### 6. 极术社区《先进工艺下的OCV策略浅析》

- **分类**：时序约束与 STA
- **标签（关键词）**：`derate` `Common UI` `STA`
- **摘要**：技术博客/社区资料，主题为「极术社区《先进工艺下的OCV策略浅析》」。原始汇总标注要点：Stylus 语法、wire/cell derate 写法。在问答汇总中被 2 个问题引用（Q3、Q11）。
- **关键要点**：
  - Stylus 语法
  - wire/cell derate 写法
- **原文链接**：https://aijishu.com/a/1060000000313239
  - 镜像：http://community.aijishu.com/a/1060000000313239
- **引用问题**（引用 2 次，2 个问题）：Q3 set timing derate怎么用；Q11 帮我检索一下 Innovus 中 derate在哪里加

### 7. create_rc_corner -qx_tech_file / -qrc_tech_file 各版本写法的实际脚本示例

- **分类**：时序约束与 STA
- **标签（关键词）**：`create_rc_corner` `QRC` `脚本` `MMMC` `STA`
- **摘要**：技术博客/社区资料，主题为「create_rc_corner -qx_tech_file / -qrc_tech_file 各版本写法的实际脚本示例」。在问答汇总中被 1 个问题引用（Q40）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://eda.community.forum/threads/question-about-the-files-used-for-the-p-r-place-and-route-of-lvt-devices.416182/post-1798183
  - 镜像：http://www.pswp.cn/news/883402.shtml
- **引用问题**（引用 2 次，1 个问题）：Q40 那些命令里会用到qrctechfile

### 8. Cadence Innovus Text Command Reference — set_timing_derate 语法与对象级示例

- **分类**：时序约束与 STA
- **标签（关键词）**：`set_timing_derate` `derate` `Innovus` `STA`
- **摘要**：文档镜像（腾讯 ima）资料，主题为「Cadence Innovus Text Command Reference — set_timing_derate 语法与对象级示例」。原始汇总标注要点：官方，经文档镜像： ，原件为 innovusTCR.pdf。在问答汇总中被 1 个问题引用（Q3）。
- **关键要点**：
  - 官方，经文档镜像： ，原件为 innovusTCR.pdf
- **原文链接**：https://ima.qq.com/wiki/
- **引用问题**（引用 1 次，1 个问题）：Q3 set timing derate怎么用

### 9. Cadence 官方 Timing and Mode Setup 文档：update_rc_corner / update_delay_corner 的用法、GUI 路径

- **分类**：时序约束与 STA
- **标签（关键词）**：`update_rc_corner` `update_delay_corner` `MMMC` `STA`
- **摘要**：官方社区（Cadence Community）资料，主题为「Cadence 官方 Timing and Mode Setup 文档：update_rc_corner / update_delay_corner 的用法、GUI 路径」。原始汇总标注要点：Timing → Configure MMMC 双击编辑。在问答汇总中被 1 个问题引用（Q41）。
- **关键要点**：
  - Timing → Configure MMMC 双击编辑
- **原文链接**：https://community.cadence.com/cfs-file/__key/telligent-evolution-components-attachments/00-29-01-00-01-33-26-59/Timing-and-Mode-Setup.v1.pdf
- **引用问题**（引用 1 次，1 个问题）：Q41 你的标注的参考文献是不是丢失了？
- **可信度**：官方

### 10. ChipVerify《Hierarchical STA》

- **分类**：时序约束与 STA
- **标签（关键词）**：`STA`
- **摘要**：技术博客/社区资料，主题为「ChipVerify《Hierarchical STA》」。在问答汇总中被 1 个问题引用（Q49）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.chipverify.com/static-timing-analysis/hierarchical-sta
- **引用问题**（引用 1 次，1 个问题）：Q49 接口时序怎么修

### 11. DC 中 group_path + critical_range 的精细化时序/面积平衡实践

- **分类**：时序约束与 STA
- **标签（关键词）**：`group_path` `critical_range` `STA`
- **摘要**：技术博客/社区资料，主题为「DC 中 group_path + critical_range 的精细化时序/面积平衡实践」。在问答汇总中被 1 个问题引用（Q36）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.21ic.com/a/1005080.html
- **引用问题**（引用 1 次，1 个问题）：Q36 group_path命令介绍，什么情况下需要配置

### 12. DenseChip《Interface Budgets》

- **分类**：时序约束与 STA
- **标签（关键词）**：`STA`
- **摘要**：技术博客/社区资料，主题为「DenseChip《Interface Budgets》」。在问答汇总中被 1 个问题引用（Q49）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://densechip.com/topics/sta/constraints-fundamentals/io-timing-and-boundary-contracts/interface-budgets
- **引用问题**（引用 1 次，1 个问题）：Q49 接口时序怎么修

### 13. EcrioniX STA 系列报告解读

- **分类**：时序约束与 STA
- **标签（关键词）**：`STA`
- **摘要**：技术博客/社区资料，主题为「EcrioniX STA 系列报告解读」。在问答汇总中被 1 个问题引用（Q14）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://ecrionix.org/sta/day-11-reading-timing-reports
- **引用问题**（引用 1 次，1 个问题）：Q14 primetime的clock network delay在da

### 14. ElabTalk 讨论帖

- **分类**：时序约束与 STA
- **标签（关键词）**：`STA`
- **摘要**：技术论坛资料，主题为「ElabTalk 讨论帖」。在问答汇总中被 1 个问题引用（Q10）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://elabtalk.com/t/topic/40
- **引用问题**（引用 1 次，1 个问题）：Q10 帮我检查set ideal network是否可用

### 15. ICC & Innovus Timing Report 解析 · CSDN

- **分类**：时序约束与 STA
- **标签（关键词）**：`Innovus` `STA`
- **摘要**：技术博客资料，主题为「ICC & Innovus Timing Report 解析 · CSDN」。在问答汇总中被 1 个问题引用（Q6）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/weixin_37584728/article/details/116292602
- **引用问题**（引用 1 次，1 个问题）：Q6 时钟tree上的phase shift是什么

### 16. Innovus Training Notes

- **分类**：时序约束与 STA
- **标签（关键词）**：`OCV` `AOCV` `SOCV` `Innovus` `STA`
- **摘要**：高校/竞赛/标准课程资料，主题为「Innovus Training Notes」。原始汇总标注要点：Global OCV / AOCV / SOCV 命令。在问答汇总中被 1 个问题引用（Q11）。
- **关键要点**：
  - Global OCV / AOCV / SOCV 命令
- **原文链接**：https://jimwang99.github.io/posts/notes/innovus-training-notes
- **引用问题**（引用 1 次，1 个问题）：Q11 帮我检索一下 Innovus 中 derate在哪里加

### 17. Innovus report_timing 路径分组机制解析

- **分类**：时序约束与 STA
- **标签（关键词）**：`report_timing` `path group` `Innovus` `STA`
- **摘要**：技术博客/社区资料，主题为「Innovus report_timing 路径分组机制解析」。在问答汇总中被 1 个问题引用（Q21）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：http://www.sheratonhq.com/news/148219
- **引用问题**（引用 1 次，1 个问题）：Q21 给我检索set false path的相关问题

### 18. Innovus 侧 clock/data 分级 derate 与 CPPR 开关实践

- **分类**：时序约束与 STA
- **标签（关键词）**：`CPPR` `derate` `Innovus` `STA`
- **摘要**：技术博客/社区资料，主题为「Innovus 侧 clock/data 分级 derate 与 CPPR 开关实践」。在问答汇总中被 1 个问题引用（Q34）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：http://jsxinzhi.cn/news/4174
- **引用问题**（引用 1 次，1 个问题）：Q34 介绍下innovus里set_timing_derate命令

### 19. Innovus 教程 - RC Corner 的设置：create_rc_corner 的完整选项、MMM

- **分类**：时序约束与 STA
- **标签（关键词）**：`create_rc_corner` `MMMC` `Innovus` `STA`
- **摘要**：微信公众号资料，主题为「Innovus 教程 - RC Corner 的设置：create_rc_corner 的完整选项、MMM」。原始汇总标注要点：captable / QX Tech File / preRoute 与 postRoute scaling factor。在问答汇总中被 1 个问题引用（Q41）。
- **关键要点**：
  - captable / QX Tech File / preRoute 与 postRoute scaling factor
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzIyMjc3MDU5Mw==&mid=2247485936&idx=1&sn=b4bc79d6c9640916ac60017fe0e56597
- **引用问题**（引用 1 次，1 个问题）：Q41 你的标注的参考文献是不是丢失了？

### 20. Innovus 时序报告解读 · CSDN

- **分类**：时序约束与 STA
- **标签（关键词）**：`Innovus` `STA`
- **摘要**：技术博客资料，主题为「Innovus 时序报告解读 · CSDN」。在问答汇总中被 1 个问题引用（Q6）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/weixin_42664351/article/details/141562250
- **引用问题**（引用 1 次，1 个问题）：Q6 时钟tree上的phase shift是什么

### 21. MMMC .view 文件结构与创建顺序示例

- **分类**：时序约束与 STA
- **标签（关键词）**：`MMMC` `STA`
- **摘要**：技术博客/社区资料，主题为「MMMC .view 文件结构与创建顺序示例」。在问答汇总中被 1 个问题引用（Q13）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://digitalsystemdesign.in/mmmc-file-setup-for-pnr-using-innovus/
- **引用问题**（引用 1 次，1 个问题）：Q13 在chip维护了一段时间之后能不能增加viewdefinitio

### 22. MMMC 配置命令中文详解

- **分类**：时序约束与 STA
- **标签（关键词）**：`MMMC` `STA`
- **摘要**：技术博客/社区资料，主题为「MMMC 配置命令中文详解」。在问答汇总中被 1 个问题引用（Q13）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.cnblogs.com/ASIC-Horizon/p/11181979.html
- **引用问题**（引用 1 次，1 个问题）：Q13 在chip维护了一段时间之后能不能增加viewdefinitio

### 23. OCV 对 setup/hold 的量化影响示例、公共时钟路径悲观与 CPPR 的由来

- **分类**：时序约束与 STA
- **标签（关键词）**：`OCV` `CPPR` `setup` `hold` `STA`
- **摘要**：技术博客/社区资料，主题为「OCV 对 setup/hold 的量化影响示例、公共时钟路径悲观与 CPPR 的由来」。在问答汇总中被 1 个问题引用（Q34）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：http://www.tpcf.cn/news/253848.shtml
- **引用问题**（引用 1 次，1 个问题）：Q34 介绍下innovus里set_timing_derate命令

### 24. OCV 设置与 cell_check 说明

- **分类**：时序约束与 STA
- **标签（关键词）**：`OCV` `STA`
- **摘要**：技术博客资料，主题为「OCV 设置与 cell_check 说明」。原始汇总标注要点：社区笔记，与 TCR 一致。在问答汇总中被 1 个问题引用（Q3）。
- **关键要点**：
  - 社区笔记，与 TCR 一致
- **原文链接**：https://blog.csdn.net/druidfly/article/details/102954562
- **引用问题**（引用 1 次，1 个问题）：Q3 set timing derate怎么用

### 25. SDC 命令解析：group_path 完整语法、create_clock 自动建同名组、-priority 选项

- **分类**：时序约束与 STA
- **标签（关键词）**：`group_path` `SDC` `STA`
- **摘要**：微信公众号资料，主题为「SDC 命令解析：group_path 完整语法、create_clock 自动建同名组、-priority 选项」。在问答汇总中被 1 个问题引用（Q36）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzU4ODY5MzkzOA==&mid=2247494685&idx=1&sn=8e19742ebef4b0ca83b491201f5a06f1
- **引用问题**（引用 1 次，1 个问题）：Q36 group_path命令介绍，什么情况下需要配置

### 26. SDC 文件教程

- **分类**：时序约束与 STA
- **标签（关键词）**：`group_path` `SDC` `STA`
- **摘要**：技术博客/社区资料，主题为「SDC 文件教程」。原始汇总标注要点：group_path 语法与示例。在问答汇总中被 1 个问题引用（Q36）。
- **关键要点**：
  - group_path 语法与示例
- **原文链接**：https://teamvlsi.com?p=59/
- **引用问题**（引用 1 次，1 个问题）：Q36 group_path命令介绍，什么情况下需要配置

### 27. SNUG 论文《Complex Clocking Situations using PrimeTime》

- **分类**：时序约束与 STA
- **标签（关键词）**：`签核` `PrimeTime` `STA`
- **摘要**：技术博客/社区资料，主题为「SNUG 论文《Complex Clocking Situations using PrimeTime》」。原始汇总标注要点：ideal CND 的行为。在问答汇总中被 1 个问题引用（Q14）。
- **关键要点**：
  - ideal CND 的行为
- **原文链接**：http://staff.ustc.edu.cn/~wyu0725/FPGA/snug_collection/2SNUG%20Design/Complex%20Clocking%20Situations%20using%20PrimeTime.pdf
- **引用问题**（引用 1 次，1 个问题）：Q14 primetime的clock network delay在da

### 28. SiliconPath, Synopsys PrimeTime

- **分类**：时序约束与 STA
- **标签（关键词）**：`report_qor` `report_constraint` `report_bottleneck` `report_delay_calculation` `SPEF` `签核` `PrimeTime` `STA`
- **摘要**：技术博客/社区资料，主题为「SiliconPath, Synopsys PrimeTime」。原始汇总标注要点：report_qor / report_constraint / report_bottleneck / report_delay_calculation / SPEF 反标。在问答汇总中被 1 个问题引用（Q113）。
- **关键要点**：
  - report_qor / report_constraint / report_bottleneck / report_delay_calculation / SPEF 反标
- **原文链接**：https://siliconpath.in/learn/static-timing-analysis/synopsys-primetime
- **引用问题**（引用 1 次，1 个问题）：Q113 @芯站 讲一下 PT 里查一条违例、并用 size_cell 修

### 29. Steve Golson, Consistent Timing Constraints with PrimeTime, SNUG 2009 — 约束一致性四条判据

- **分类**：时序约束与 STA
- **标签（关键词）**：`netlist` `签核` `PrimeTime` `STA`
- **摘要**：技术博客/社区资料，主题为「Steve Golson, Consistent Timing Constraints with PrimeTime, SNUG 2009 — 约束一致性四条判据」。原始汇总标注要点：同 netlist / 同 critical path / 同约束 /。在问答汇总中被 1 个问题引用（Q4）。
- **关键要点**：
  - 同 netlist / 同 critical path / 同约束 /
- **原文链接**：https://trilobyte.com/pdf/golson_snug09.slides.pdf
- **引用问题**（引用 1 次，1 个问题）：Q4 sdc里面的约束相对严格，pt里面时序约束宽松，实际要求按照pt

### 30. Team VLSI《IO Interface Analysis: Constraints for IO pins on block level》

- **分类**：时序约束与 STA
- **标签（关键词）**：`STA`
- **摘要**：技术博客/社区资料，主题为「Team VLSI《IO Interface Analysis: Constraints for IO pins on block level》」。在问答汇总中被 1 个问题引用（Q49）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://teamvlsi.com/2020/11/io-interface-analysis-constraints-for-io-pins-on-block-level.html
- **引用问题**（引用 1 次，1 个问题）：Q49 接口时序怎么修

### 31. Timing Signoff 检查清单

- **分类**：时序约束与 STA
- **标签（关键词）**：`check_timing` `日志解读` `STA`
- **摘要**：技术博客资料，主题为「Timing Signoff 检查清单」。原始汇总标注要点：check_timing 各 warning 的风险分级，社区整理。在问答汇总中被 1 个问题引用（Q4）。
- **关键要点**：
  - check_timing 各 warning 的风险分级，社区整理
- **原文链接**：https://devpress.csdn.net/v1/article/detail/159974638
- **引用问题**（引用 1 次，1 个问题）：Q4 sdc里面的约束相对严格，pt里面时序约束宽松，实际要求按照pt
- **可信度**：社区经验，非官方

### 32. VLSI Web「Timing Exceptions Done Right」

- **分类**：时序约束与 STA
- **标签（关键词）**：`STA`
- **摘要**：技术博客/社区资料，主题为「VLSI Web「Timing Exceptions Done Right」」。在问答汇总中被 1 个问题引用（Q21）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://vlsiweb.com/false-paths/
- **引用问题**（引用 1 次，1 个问题）：Q21 给我检索set false path的相关问题

### 33. Vivado 官方 UG835：group_path 参数定义及 -weight 仅支持 clock group 的限制

- **分类**：时序约束与 STA
- **标签（关键词）**：`group_path` `STA`
- **摘要**：技术博客/社区资料，主题为「Vivado 官方 UG835：group_path 参数定义及 -weight 仅支持 clock group 的限制」。在问答汇总中被 1 个问题引用（Q36）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://docs.amd.com/r/en-US/ug835-vivado-tcl-commands/group_path
- **引用问题**（引用 1 次，1 个问题）：Q36 group_path命令介绍，什么情况下需要配置

### 34. brabect1《OCV and Timing Derating》

- **分类**：时序约束与 STA
- **标签（关键词）**：`OCV` `STA`
- **摘要**：技术博客/社区资料，主题为「brabect1《OCV and Timing Derating》」。原始汇总标注要点：Cadence vs Synopsys 语义对比，-increment/-add/-multiply 兼容性。在问答汇总中被 1 个问题引用（Q12）。
- **关键要点**：
  - Cadence vs Synopsys 语义对比，-increment/-add/-multiply 兼容性
- **原文链接**：https://cola.dany.ddnsfree.com/brabect1/6281f4cf9fb53002fb17f15fa3bf4f62
- **引用问题**（引用 1 次，1 个问题）：Q12 increment怎么用

### 35. cell_check、-clock/-data 的用法与 set_output_delay 被隐含降额的细节

- **分类**：时序约束与 STA
- **标签（关键词）**：`STA`
- **摘要**：技术博客资料，主题为「cell_check、-clock/-data 的用法与 set_output_delay 被隐含降额的细节」。在问答汇总中被 1 个问题引用（Q34）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/Lvplus7/article/details/144115556
- **引用问题**（引用 1 次，1 个问题）：Q34 介绍下innovus里set_timing_derate命令

### 36. derate 各限定符的精确作用范围与常见误用

- **分类**：时序约束与 STA
- **标签（关键词）**：`derate` `STA`
- **摘要**：社区手册（pdVerse）资料，主题为「derate 各限定符的精确作用范围与常见误用」。原始汇总标注要点：-early/-late、-cell_delay/-net_delay/-cell_check、-clock/-data、-increment。在问答汇总中被 1 个问题引用（Q34）。
- **关键要点**：
  - -early/-late
  - -cell_delay/-net_delay/-cell_check
  - -clock/-data
  - -increment
- **原文链接**：https://pdverse.net/prepsprint/sta/what-command-applies-ocv-aocv-derating-and-how-do-early-late-and-cell-delay-net-delay
- **引用问题**（引用 1 次，1 个问题）：Q34 介绍下innovus里set_timing_derate命令

### 37. eDABoard 讨论：phase shift 数值含义

- **分类**：时序约束与 STA
- **标签（关键词）**：`phase shift` `STA`
- **摘要**：技术论坛资料，主题为「eDABoard 讨论：phase shift 数值含义」。在问答汇总中被 1 个问题引用（Q6）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.edaboard.com/threads/unknow-timing-arc-in-innovus-post-route-timing-report.408312/post-1760163
- **引用问题**（引用 1 次，1 个问题）：Q6 时钟tree上的phase shift是什么

### 38. flat derate 与 AOCV/POCV 模型互不自动缩放，需用 guardband 类选项

- **分类**：时序约束与 STA
- **标签（关键词）**：`AOCV` `POCV` `derate` `STA`
- **摘要**：社区手册（pdVerse）资料，主题为「flat derate 与 AOCV/POCV 模型互不自动缩放，需用 guardband 类选项」。在问答汇总中被 1 个问题引用（Q34）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://pdverse.net/prepsprint/sta/why-doesnt-a-flat-set-timing-derate-percentage-automatically-scale-aocv-or-pocv-sigma-values-and-what-option-turns-that-on
- **引用问题**（引用 1 次，1 个问题）：Q34 介绍下innovus里set_timing_derate命令

### 39. hdl2chips Tcl 时序约束命令参考

- **分类**：时序约束与 STA
- **标签（关键词）**：`Tcl` `STA`
- **摘要**：技术博客/社区资料，主题为「hdl2chips Tcl 时序约束命令参考」。在问答汇总中被 1 个问题引用（Q21）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://hdl2chips.in/interview-tcl-7
- **引用问题**（引用 1 次，1 个问题）：Q21 给我检索set false path的相关问题

### 40. hqwc《SDC命令详解：set_timing_derate》

- **分类**：时序约束与 STA
- **标签（关键词）**：`set_timing_derate` `derate` `STA`
- **摘要**：技术博客/社区资料，主题为「hqwc《SDC命令详解：set_timing_derate》」。原始汇总标注要点：BNF 范式，object_list 放 value 之后。在问答汇总中被 1 个问题引用（Q12）。
- **关键要点**：
  - BNF 范式，object_list 放 value 之后
- **原文链接**：http://www.hqwc.cn/a/1113373.html
- **引用问题**（引用 1 次，1 个问题）：Q12 increment怎么用

### 41. pdverse AOCV 增量 derate 例题

- **分类**：时序约束与 STA
- **标签（关键词）**：`AOCV` `derate` `STA`
- **摘要**：社区手册（pdVerse）资料，主题为「pdverse AOCV 增量 derate 例题」。原始汇总标注要点：1.082+0.03=1.112 的完整推演。在问答汇总中被 1 个问题引用（Q12）。
- **关键要点**：
  - 1.082+0.03=1.112 的完整推演
- **原文链接**：https://pdverse.net/prepsprint/sta/reconstruct-aocv-incremental-derating-cell-u1-u252-has-late-derate
- **引用问题**（引用 1 次，1 个问题）：Q12 increment怎么用

### 42. pdverse PnR Handbook — slack 计算与 derate 方向

- **分类**：时序约束与 STA
- **标签（关键词）**：`derate` `slack` `orientation` `STA`
- **摘要**：社区手册（pdVerse）资料，主题为「pdverse PnR Handbook — slack 计算与 derate 方向」。在问答汇总中被 1 个问题引用（Q14）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://pdverse.net/prepsprint/pnr/slack-required-minus-arrival
- **引用问题**（引用 1 次，1 个问题）：Q14 primetime的clock network delay在da

### 43. pdverse STA Mentor Guide

- **分类**：时序约束与 STA
- **标签（关键词）**：`STA` `false path`
- **摘要**：社区手册（pdVerse）资料，主题为「pdverse STA Mentor Guide」。原始汇总标注要点：false path 失效验证。在问答汇总中被 1 个问题引用（Q21）。
- **关键要点**：
  - false path 失效验证
- **原文链接**：https://pdverse.net/prepsprint/sta/how-do-you-confirm-that-a-set-false-path-exception-actually-matched-a-real-path
- **引用问题**（引用 1 次，1 个问题）：Q21 给我检索set false path的相关问题

### 44. signal《I/O 时序约束的 SDC 语法》

- **分类**：时序约束与 STA
- **标签（关键词）**：`SDC` `STA`
- **摘要**：技术博客/社区资料，主题为「signal《I/O 时序约束的 SDC 语法》」。在问答汇总中被 1 个问题引用（Q49）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.01signal.com/zh/constraints/timing/sdc-input-output-delay/
- **引用问题**（引用 1 次，1 个问题）：Q49 接口时序怎么修

### 45. vlsi.pro set_timing_derate 示例

- **分类**：时序约束与 STA
- **标签（关键词）**：`set_timing_derate` `derate` `STA`
- **摘要**：技术博客/社区资料，主题为「vlsi.pro set_timing_derate 示例」。原始汇总标注要点：含 report 中 User Derate 列。在问答汇总中被 1 个问题引用（Q11）。
- **关键要点**：
  - 含 report 中 User Derate 列
- **原文链接**：https://vlsi.pro/timing/set_timing_derate/
- **引用问题**（引用 1 次，1 个问题）：Q11 帮我检索一下 Innovus 中 derate在哪里加

### 46. weight 与代价函数的关系、权重过载导致 TNS 爆炸与拥塞的机理分析

- **分类**：时序约束与 STA
- **标签（关键词）**：`congestion` `STA`
- **摘要**：技术博客/社区资料，主题为「weight 与代价函数的关系、权重过载导致 TNS 爆炸与拥塞的机理分析」。在问答汇总中被 1 个问题引用（Q36）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://tsight.io/articles/20056193
- **引用问题**（引用 1 次，1 个问题）：Q36 group_path命令介绍，什么情况下需要配置
- **可信度**：社区经验，非官方

### 47. 先进工艺下的 OCV 决策指南

- **分类**：时序约束与 STA
- **标签（关键词）**：`OCV` `LVF` `STA`
- **摘要**：技术博客/社区资料，主题为「先进工艺下的 OCV 决策指南」。原始汇总标注要点：LVF 版本不一致导致的 tool gap。在问答汇总中被 1 个问题引用（Q4）。
- **关键要点**：
  - LVF 版本不一致导致的 tool gap
- **原文链接**：https://tsight.io/articles/17011763?lang=zh
- **引用问题**（引用 1 次，1 个问题）：Q4 sdc里面的约束相对严格，pt里面时序约束宽松，实际要求按照pt

### 48. 极术社区《innovus 中 path group 的策略和应用》

- **分类**：时序约束与 STA
- **标签（关键词）**：`path group` `Innovus` `STA`
- **摘要**：技术博客/社区资料，主题为「极术社区《innovus 中 path group 的策略和应用》」。在问答汇总中被 1 个问题引用（Q49）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：http://community.aijishu.com/a/1060000000461241
- **引用问题**（引用 1 次，1 个问题）：Q49 接口时序怎么修
