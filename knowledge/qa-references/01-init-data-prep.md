# 01-init-data-prep · 数据准备与初始化

> 分类说明：netlist/LEF/LIB 读入、init_design/import、LEF 语法与 DIRECTION/USE 语义、库更换与 restoreDesign、blackbox 读入、placement 前准备检查。条目数 16。
> 摘要与要点来自《芯片后端问答参考来源汇总》的标题标注与引用问题上下文，未重新抓取原文；标 ⚠ 的条目引用前须实测。

### 1. Innovus 读入/restore 与 netlist-LEF 校验惯例

- **分类**：数据准备与初始化
- **标签（关键词）**：`LEF` `netlist` `初始化/读入` `Innovus`
- **摘要**：技术博客/社区资料，主题为「Innovus 读入/restore 与 netlist-LEF 校验惯例」。在问答汇总中被 5 个问题引用（Q10、Q50、Q51、Q52、Q53）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.eet-china.com/mp/a36047.html
- **引用问题**（引用 5 次，5 个问题）：Q10 帮我检查set ideal network是否可用；Q50 lef的direction改变，对后端有没有影响；Q51 lef是错误的，只改lef是否可行？；Q52 在chipfinish阶段，只更换lef是否可行；Q53 更换lef用什么办法

### 2. LEF DIRECTION 语义

- **分类**：数据准备与初始化
- **标签（关键词）**：`LEF` `DIRECTION` `初始化/读入`
- **摘要**：技术博客/社区资料，主题为「LEF DIRECTION 语义」。原始汇总标注要点：信息性属性、不携带几何/时序。在问答汇总中被 4 个问题引用（Q50、Q51、Q52、Q53）。
- **关键要点**：
  - 信息性属性
  - 不携带几何/时序
- **原文链接**：https://vectree.io/c/lef-library-exchange-format-anatomy
- **引用问题**（引用 4 次，4 个问题）：Q50 lef的direction改变，对后端有没有影响；Q51 lef是错误的，只改lef是否可行？；Q52 在chipfinish阶段，只更换lef是否可行；Q53 更换lef用什么办法

### 3. LEF 语法速查

- **分类**：数据准备与初始化
- **标签（关键词）**：`LEF` `DIRECTION` `routing` `初始化/读入`
- **摘要**：技术博客/社区资料，主题为「LEF 语法速查」。原始汇总标注要点：DIRECTION 为 informational、USE 影响布线待遇、无 RECT 报 unconnected pin。在问答汇总中被 4 个问题引用（Q50、Q51、Q52、Q53）。
- **关键要点**：
  - DIRECTION 为 informational
  - USE 影响布线待遇
  - 无 RECT 报 unconnected pin
- **原文链接**：https://ahmed-raza-ur-rehman.me/learn/lib-lef-cheatsheet.html
- **引用问题**（引用 4 次，4 个问题）：Q50 lef的direction改变，对后端有没有影响；Q51 lef是错误的，只改lef是否可行？；Q52 在chipfinish阶段，只更换lef是否可行；Q53 更换lef用什么办法

### 4. Innovus 读入检查与 netlist/LEF 方向 mismatch

- **分类**：数据准备与初始化
- **标签（关键词）**：`LEF` `orientation` `netlist` `初始化/读入` `Innovus`
- **摘要**：技术论坛资料，主题为「Innovus 读入检查与 netlist/LEF 方向 mismatch」。在问答汇总中被 3 个问题引用（Q50、Q51、Q52）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://ask.csdn.net/questions/9379451
- **引用问题**（引用 3 次，3 个问题）：Q50 lef的direction改变，对后端有没有影响；Q51 lef是错误的，只改lef是否可行？；Q52 在chipfinish阶段，只更换lef是否可行

### 5. CSDN 拾陆楼《innovus: 如何在init design之后新增参考库(lib/lef)》

- **分类**：数据准备与初始化
- **标签（关键词）**：`loadLefFile` `replaceLefMacro` `restoreDesign` `初始化/读入` `Innovus`
- **摘要**：技术博客资料，主题为「CSDN 拾陆楼《innovus: 如何在init design之后新增参考库(lib/lef)》」。原始汇总标注要点：loadLefFile / replaceLefMacro / restoreDesign 及 pin 对不上限制。在问答汇总中被 2 个问题引用（Q54、Q57）。
- **关键要点**：
  - loadLefFile / replaceLefMacro / restoreDesign 及 pin 对不上限制
- **原文链接**：https://blog.csdn.net/m0_61544122/article/details/131451613
- **引用问题**（引用 2 次，2 个问题）：Q54 项目已经接近结束，发现BLOCK输入件lef的某些pin的dir；Q57 切换lef，lef改动了pin的direct和use，其它不变，

### 6. pdVerse: Innovus Pre-Placement Readiness Checks

- **分类**：数据准备与初始化
- **标签（关键词）**：`Innovus` `初始化/读入`
- **摘要**：社区手册（pdVerse）资料，主题为「pdVerse: Innovus Pre-Placement Readiness Checks」。在问答汇总中被 2 个问题引用（Q8、Q9）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://pdverse.net/innovus/chapter-6
- **引用问题**（引用 2 次，2 个问题）：Q8 为什么place阶段给BLOCK的模拟pin上加上了buff？；Q9 检查上面命令是不是innovus的

### 7. 《换完 .lib/.lef 库后怎么让设计数据库正确识别新库》

- **分类**：数据准备与初始化
- **标签（关键词）**：`restoreDesign` `Liberty` `初始化/读入`
- **摘要**：CSDN 文库问答资料，主题为「《换完 .lib/.lef 库后怎么让设计数据库正确识别新库》」。原始汇总标注要点：restoreDesign + 一致性检查，AI 生成内容，需实测。在问答汇总中被 2 个问题引用（Q54、Q57）。
- **关键要点**：
  - restoreDesign + 一致性检查，AI 生成内容，需实测
- **原文链接**：https://wenku.csdn.net/answer/gkywtto4wndv
- **引用问题**（引用 2 次，2 个问题）：Q54 项目已经接近结束，发现BLOCK输入件lef的某些pin的dir；Q57 切换lef，lef改动了pin的direct和use，其它不变，
- **可信度**：⚠ 含 AI 生成内容，需实测

### 8. CSDN DevPress《数字后端设计：Init阶段全攻略》

- **分类**：数据准备与初始化
- **标签（关键词）**：`初始化/读入`
- **摘要**：技术博客资料，主题为「CSDN DevPress《数字后端设计：Init阶段全攻略》」。在问答汇总中被 1 个问题引用（Q96）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://devpress.csdn.net/v1/article/detail/159396897
- **引用问题**（引用 1 次，1 个问题）：Q96 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 9. CSDN 问答《LEF 文件中宏单元引脚方向（PIN DIRECTION）定义错误的排查与修复》

- **分类**：数据准备与初始化
- **标签（关键词）**：`LEF` `orientation` `DIRECTION` `初始化/读入`
- **摘要**：技术论坛资料，主题为「CSDN 问答《LEF 文件中宏单元引脚方向（PIN DIRECTION）定义错误的排查与修复》」。原始汇总标注要点：注意：该答案含 AI 生成内容，仅作排查思路参考。在问答汇总中被 1 个问题引用（Q54）。
- **关键要点**：
  - 注意：该答案含 AI 生成内容，仅作排查思路参考
- **原文链接**：https://ask.csdn.net/questions/9676739
- **引用问题**（引用 1 次，1 个问题）：Q54 项目已经接近结束，发现BLOCK输入件lef的某些pin的dir
- **可信度**：⚠ 含 AI 生成内容，需实测

### 10. Innovus User Guide

- **分类**：数据准备与初始化
- **标签（关键词）**：`init_design` `black box` `初始化/读入` `Innovus`
- **摘要**：文档镜像（第三方）资料，主题为「Innovus User Guide」。原始汇总标注要点：init_design 后必查项 / blackbox 与 footprintless 说明。在问答汇总中被 1 个问题引用（Q27）。
- **关键要点**：
  - init_design 后必查项 / blackbox 与 footprintless 说明
- **原文链接**：https://pdfcoffee.com/innovus-ug-pdf-free.html
- **引用问题**（引用 1 次，1 个问题）：Q27 Innovus里IMPSYC-288：Cell xxx not 

### 11. Innovus import design

- **分类**：数据准备与初始化
- **标签（关键词）**：`日志解读` `初始化/读入` `Innovus`
- **摘要**：高校/竞赛/标准课程资料，主题为「Innovus import design」。原始汇总标注要点：Nanchen's Blog。在问答汇总中被 1 个问题引用（Q46）。
- **关键要点**：
  - Nanchen's Blog
- **原文链接**：https://steve4ever.github.io/ic_backup/2024/07/22/innovus-import-design
- **引用问题**（引用 1 次，1 个问题）：Q46 顶层的网表里面不包含里面的BLOCK的网表，这个需要怎么接起来

### 12. Innovus 数据准备与读入设计：.enc.dat 的目录结构，明确 viewDefinition.tcl随 saveDesign 存进设计库、restoreDesign 时恢复

- **分类**：数据准备与初始化
- **标签（关键词）**：`restoreDesign` `MMMC` `RC corner` `Tcl` `初始化/读入` `Innovus`
- **摘要**：技术博客资料，主题为「Innovus 数据准备与读入设计：.enc.dat 的目录结构，明确 viewDefinition.tcl随 saveDesign 存进设计库、restoreDesign 时恢复」。原始汇总标注要点：MMMC 定义，含 rc corner。在问答汇总中被 1 个问题引用（Q41）。
- **关键要点**：
  - MMMC 定义，含 rc corner
- **原文链接**：https://cloud.tencent.com/developer/article/2194882
- **引用问题**（引用 1 次，1 个问题）：Q41 你的标注的参考文献是不是丢失了？

### 13. LEF PIN DIRECTION/USE 语义与 router/CTS 消费方式

- **分类**：数据准备与初始化
- **标签（关键词）**：`LEF` `CTS` `DIRECTION` `routing` `初始化/读入`
- **摘要**：技术博客/社区资料，主题为「LEF PIN DIRECTION/USE 语义与 router/CTS 消费方式」。在问答汇总中被 1 个问题引用（Q50）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.vlsi.kr/en/lef-file-anatomy-en
- **引用问题**（引用 1 次，1 个问题）：Q50 lef的direction改变，对后端有没有影响

### 14. no physical library or wrong dimension 的 LEF 排查

- **分类**：数据准备与初始化
- **标签（关键词）**：`LEF` `初始化/读入`
- **摘要**：官方社区（Cadence Community）资料，主题为「no physical library or wrong dimension 的 LEF 排查」。在问答汇总中被 1 个问题引用（Q27）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://community.cadence.com/cadence_technology_forums/f/logic-design/56661/instance-of-standard-cell-does-not-have-layout
- **引用问题**（引用 1 次，1 个问题）：Q27 Innovus里IMPSYC-288：Cell xxx not 
- **可信度**：官方

### 15. 与非网《小白学PR: 数据的输入》

- **分类**：数据准备与初始化
- **标签（关键词）**：`read_physical` `LEF` `初始化/读入`
- **摘要**：技术博客/社区资料，主题为「与非网《小白学PR: 数据的输入》」。原始汇总标注要点：init_ 变量、read_physical -add_lefs 增量读 LEF。在问答汇总中被 1 个问题引用（Q57）。
- **关键要点**：
  - init_ 变量
  - read_physical -add_lefs 增量读 LEF
- **原文链接**：https://m.eefocus.com/article/474254.html
- **引用问题**（引用 1 次，1 个问题）：Q57 切换lef，lef改动了pin的direct和use，其它不变，

### 16. 跟老驴一起学PR｜数据的输入

- **分类**：数据准备与初始化
- **标签（关键词）**：`初始化/读入`
- **摘要**：技术博客/社区资料，主题为「跟老驴一起学PR｜数据的输入」。原始汇总标注要点：微信公众号，经极术社区转载。在问答汇总中被 1 个问题引用（Q46）。
- **关键要点**：
  - 微信公众号，经极术社区转载
- **原文链接**：https://aijishu.com/a/1060000000215878
- **引用问题**（引用 1 次，1 个问题）：Q46 顶层的网表里面不包含里面的BLOCK的网表，这个需要怎么接起来
