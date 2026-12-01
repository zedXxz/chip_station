# 04-placement-congestion · Placement 与拥塞

> 分类说明：pre-place、placeInstance/addInst、placement 步骤、congestion/overflow/hotspot 判读、high fanout net 处理。条目数 11。
> 摘要与要点来自《芯片后端问答参考来源汇总》的标题标注与引用问题上下文，未重新抓取原文；标 ⚠ 的条目引用前须实测。

### 1. pdverse, Innovus Chapter 7 — Placement and post-placement qualification

- **分类**：Placement 与拥塞
- **标签（关键词）**：`CTS` `MMMC` `high fanout` `placement` `时序优化` `Innovus`
- **摘要**：社区手册（pdVerse）资料，主题为「pdverse, Innovus Chapter 7 — Placement and post-placement qualification」。原始汇总标注要点：pre-CTS 优化的 hard stop、fanout/loop 检查、MMMC 行为。在问答汇总中被 3 个问题引用（Q109、Q110、Q111）。
- **关键要点**：
  - pre-CTS 优化的 hard stop
  - fanout/loop 检查
  - MMMC 行为
- **原文链接**：https://pdverse.net/innovus/chapter-7
- **引用问题**（引用 3 次，3 个问题）：Q109 @芯站 prects阶段，innovus里的optimize d；Q110 prects阶段，innovus里的optimize desig；Q111 @芯站 总结一下optdesign的修复原理以及具体修复内容

### 2. GR 的 capacity reserve 如何决定 overflow 的含义

- **分类**：Placement 与拥塞
- **标签（关键词）**：`GRT-0116` `GR` `GRT` `derate` `overflow` `placement`
- **摘要**：技术博客/社区资料，主题为「GR 的 capacity reserve 如何决定 overflow 的含义」。原始汇总标注要点：GRT-0116、derating 0.5 的实测对比。在问答汇总中被 1 个问题引用（Q29）。
- **关键要点**：
  - GRT-0116
  - derating 0.5 的实测对比
- **原文链接**：http://www.chipverify.com/physical-design/debugging-congestion
- **引用问题**（引用 1 次，1 个问题）：Q29 一般数字后端PR流程中，overflow高于多少，是需要修复的

### 3. Team VLSI《Placement Steps in Physical Design》

- **分类**：Placement 与拥塞
- **标签（关键词）**：`placement`
- **摘要**：技术博客/社区资料，主题为「Team VLSI《Placement Steps in Physical Design》」。原始汇总标注要点：pre-place 在整个 placement 流程中的位置。在问答汇总中被 1 个问题引用（Q18）。
- **关键要点**：
  - pre-place 在整个 placement 流程中的位置
- **原文链接**：https://teamvlsi.com/2021/07/placement-steps-in-physical-design.html
- **引用问题**（引用 1 次，1 个问题）：Q18 讲一下preplace步骤需要进行的工作

### 4. Team VLSI《Pre-placement Activities in Physical Design》

- **分类**：Placement 与拥塞
- **标签（关键词）**：`placement`
- **摘要**：技术博客/社区资料，主题为「Team VLSI《Pre-placement Activities in Physical Design》」。在问答汇总中被 1 个问题引用（Q18）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://teamvlsi.blogspot.com/2021/02/pre-placement-activities-in-physical.html
- **引用问题**（引用 1 次，1 个问题）：Q18 讲一下preplace步骤需要进行的工作

### 5. overflow/hotspot 的量化经验——社区经验

- **分类**：Placement 与拥塞
- **标签（关键词）**：`overflow` `hotspot` `placement`
- **摘要**：技术博客资料，主题为「overflow/hotspot 的量化经验——社区经验」。原始汇总标注要点：1.5%、hotspot 150、max overflow 个位数。在问答汇总中被 1 个问题引用（Q29）。
- **关键要点**：
  - 1.5%
  - hotspot 150
  - max overflow 个位数
- **原文链接**：https://blog.csdn.net/weixin_37584728/article/details/147956104
- **引用问题**（引用 1 次，1 个问题）：Q29 一般数字后端PR流程中，overflow高于多少，是需要修复的
- **可信度**：社区经验，非官方

### 6. pdverse，Innovus P&R Mentor Guide – Placement 章节

- **分类**：Placement 与拥塞
- **标签（关键词）**：`placeInstance` `Innovus` `placement`
- **摘要**：社区手册（pdVerse）资料，主题为「pdverse，Innovus P&R Mentor Guide – Placement 章节」。原始汇总标注要点：placeInstance 取左下角、默认 fixed、不查合法性。在问答汇总中被 1 个问题引用（Q114）。
- **关键要点**：
  - placeInstance 取左下角
  - 默认 fixed
  - 不查合法性
- **原文链接**：https://pdverse.net/guides/innovus-pnr-mentor-guide/05-placement-pre-cts/index.html
- **引用问题**（引用 1 次，1 个问题）：Q114 @芯站 Innovus中placeInstance 和addin

### 7. reportCongestion 用法与"overflow < 1% 视为可接受"

- **分类**：Placement 与拥塞
- **标签（关键词）**：`reportCongestion` `overflow` `placement`
- **摘要**：技术博客资料，主题为「reportCongestion 用法与"overflow < 1% 视为可接受"」。在问答汇总中被 1 个问题引用（Q29）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/Jony_M/article/details/161290084
- **引用问题**（引用 1 次，1 个问题）：Q29 一般数字后端PR流程中，overflow高于多少，是需要修复的

### 8. ways to buffer high fanout nets

- **分类**：Placement 与拥塞
- **标签（关键词）**：`fixFanoutLoad` `bufferTreeSynthesis` `high fanout` `placement`
- **摘要**：技术博客/社区资料，主题为「ways to buffer high fanout nets」。原始汇总标注要点：fixFanoutLoad 与 bufferTreeSynthesis 的区别。在问答汇总中被 1 个问题引用（Q109）。
- **关键要点**：
  - fixFanoutLoad 与 bufferTreeSynthesis 的区别
- **原文链接**：http://88physicaldesign.blogspot.com/2015/10/2-ways-to-buffer-high-fanout-nets.html
- **引用问题**（引用 1 次，1 个问题）：Q109 @芯站 prects阶段，innovus里的optimize d

### 9. 拥塞报告解读与 eGR / NR-GR 的 overflow 公式差异、为何低 overflow 也可能有拥塞

- **分类**：Placement 与拥塞
- **标签（关键词）**：`GR` `overflow` `congestion` `placement`
- **摘要**：技术博客资料，主题为「拥塞报告解读与 eGR / NR-GR 的 overflow 公式差异、为何低 overflow 也可能有拥塞」。在问答汇总中被 1 个问题引用（Q29）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/b18821622297/article/details/120055757
- **引用问题**（引用 1 次，1 个问题）：Q29 一般数字后端PR流程中，overflow高于多少，是需要修复的

### 10. 拥塞是局部现象、要看 hotspot 而非平均值

- **分类**：Placement 与拥塞
- **标签（关键词）**：`congestion` `hotspot` `placement`
- **摘要**：社区手册（pdVerse）资料，主题为「拥塞是局部现象、要看 hotspot 而非平均值」。在问答汇总中被 1 个问题引用（Q29）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://pdverse.net/prepsprint/pnr/congestion-basics
- **引用问题**（引用 1 次，1 个问题）：Q29 一般数字后端PR流程中，overflow高于多少，是需要修复的

### 11. 数字 IC 后端设计指南，Innovus 核心命令与实战技巧

- **分类**：Placement 与拥塞
- **标签（关键词）**：`placeInstance` `macro` `placement` `Innovus`
- **摘要**：技术博客资料，主题为「数字 IC 后端设计指南，Innovus 核心命令与实战技巧」。原始汇总标注要点：macro 摆放 placeInstance 示例。在问答汇总中被 1 个问题引用（Q114）。
- **关键要点**：
  - macro 摆放 placeInstance 示例
- **原文链接**：https://blog.csdn.net/ol789012345/article/details/149744538
- **引用问题**（引用 1 次，1 个问题）：Q114 @芯站 Innovus中placeInstance 和addin
