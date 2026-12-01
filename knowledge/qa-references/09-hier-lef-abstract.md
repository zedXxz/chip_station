# 09-hier-lef-abstract · 层次化与 LEF 抽象

> 分类说明：write_lef_abstract、Abstract Generator、hierarchical/bottom-up flow、block 与 top 集成、LEF 抽取、OBS/OVERLAP。条目数 32。
> 摘要与要点来自《芯片后端问答参考来源汇总》的标题标注与引用问题上下文，未重新抓取原文；标 ⚠ 的条目引用前须实测。

### 1. Innovus APR 完成后提取 LEF/LIB

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`LEF` `Innovus` `层次化` `LEF abstract`
- **摘要**：技术博客/社区资料，主题为「Innovus APR 完成后提取 LEF/LIB」。在问答汇总中被 3 个问题引用（Q17、Q67、Q71）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://iccircle.com/column?id=441
- **引用问题**（引用 3 次，3 个问题）：Q17 写出顶层lef的时候，怎么把子模块的lef和pinshape 同；Q67 write lef abstract里面没有pin，怎么lef里；Q71 lef修改了一些pin的方向，这个重新读入以后会影响什么，是否需

### 2. LEF/DEF 中 MACRO PIN/OBS/OBS 转换依据

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`LEF` `DEF` `OBS` `层次化` `LEF abstract`
- **摘要**：官方文档/产品页资料，主题为「LEF/DEF 中 MACRO PIN/OBS/OBS 转换依据」。原始汇总标注要点：LEF 规范。在问答汇总中被 3 个问题引用（Q64、Q65、Q66）。
- **关键要点**：
  - LEF 规范
- **原文链接**：https://plm.sw.siemens.com/en-US/eda/ledef/
- **引用问题**（引用 3 次，3 个问题）：Q64 没有cdl可以吗；Q65 drc怎么盖住BLOCK；Q66 lef怎么转换成gds？
- **可信度**：官方

### 3. 《知否？知否？Block PD 应该提交哪些数据？》

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`write_lef_abstract` `PG stripe` `abstract` `层次化` `LEF abstract`
- **摘要**：技术博客资料，主题为「《知否？知否？Block PD 应该提交哪些数据？》」。原始汇总标注要点：write_lef_abstract -5.8 -stripePin -PGPinLayers 参数说明与 abstract 必含 PG pin 的定位。在问答汇总中被 3 个问题引用（Q67、Q71、Q91）。
- **关键要点**：
  - write_lef_abstract -5.8 -stripePin -PGPinLayers 参数说明与 abstract 必含 PG pin 的定位
- **原文链接**：https://blog.csdn.net/weixin_35043838/article/details/112685265
- **引用问题**（引用 3 次，3 个问题）：Q67 write lef abstract里面没有pin，怎么lef里；Q71 lef修改了一些pin的方向，这个重新读入以后会影响什么，是否需；Q91 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 4. 腾讯云 ExASIC《【Innovus】记录后端的一些小心得》

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`Innovus` `层次化` `LEF abstract`
- **摘要**：技术博客资料，主题为「腾讯云 ExASIC《【Innovus】记录后端的一些小心得》」。在问答汇总中被 3 个问题引用（Q17、Q67、Q71）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://cloud.tencent.cn/developer/article/2187397
- **引用问题**（引用 3 次，3 个问题）：Q17 写出顶层lef的时候，怎么把子模块的lef和pinshape 同；Q67 write lef abstract里面没有pin，怎么lef里；Q71 lef修改了一些pin的方向，这个重新读入以后会影响什么，是否需

### 5. Cadence Community《Extracting LEF Hierarchically in Innovus》

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`LEF` `寄生提取` `Innovus` `层次化` `LEF abstract`
- **摘要**：官方社区（Cadence Community）资料，主题为「Cadence Community《Extracting LEF Hierarchically in Innovus》」。原始汇总标注要点：-extractBlockObs 的行为与已知问题。在问答汇总中被 2 个问题引用（Q17、Q24）。
- **关键要点**：
  - -extractBlockObs 的行为与已知问题
- **原文链接**：https://community.cadence.com/cadence_technology_forums/f/digital-implementation/45239/extracting-lef-hierarchically-in-innovus
- **引用问题**（引用 2 次，2 个问题）：Q17 写出顶层lef的时候，怎么把子模块的lef和pinshape 同；Q24 引用的子模块上面的layer怎么在写lef的时候显示出来
- **可信度**：官方

### 6. EDAboard《Flattening Hierarchical Layout for Routing LEF》

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`LEF` `层次化` `LEF abstract`
- **摘要**：技术论坛资料，主题为「EDAboard《Flattening Hierarchical Layout for Routing LEF》」。原始汇总标注要点：-cutObsToExposeRouting 用法与暴露层讨论。在问答汇总中被 2 个问题引用（Q17、Q24）。
- **关键要点**：
  - -cutObsToExposeRouting 用法与暴露层讨论
- **原文链接**：https://www.edaboard.com/threads/flattening-hierarchical-layout-for-routing-lef.401110/
- **引用问题**（引用 2 次，2 个问题）：Q17 写出顶层lef的时候，怎么把子模块的lef和pinshape 同；Q24 引用的子模块上面的layer怎么在写lef的时候显示出来

### 7. 不规则 LEF 与 -add_obs_layers OVERLAP

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`LEF` `OVERLAP` `层次化` `LEF abstract`
- **摘要**：技术博客/社区资料，主题为「不规则 LEF 与 -add_obs_layers OVERLAP」。在问答汇总中被 2 个问题引用（Q17、Q86）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.likecs.com/show-422485.html
- **引用问题**（引用 2 次，2 个问题）：Q17 写出顶层lef的时候，怎么把子模块的lef和pinshape 同；Q86 lef形状不规则的情况下，应该怎么抽取lef？或者BLOCK放在

### 8. 黑盒的定义与实现方法

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`black box` `层次化` `LEF abstract`
- **摘要**：技术博客资料，主题为「黑盒的定义与实现方法」。原始汇总标注要点：Blackbox。在问答汇总中被 2 个问题引用（Q24、Q46）。
- **关键要点**：
  - Blackbox
- **原文链接**：https://blog.csdn.net/weixin_45371279/article/details/149029139
- **引用问题**（引用 2 次，2 个问题）：Q24 引用的子模块上面的layer怎么在写lef的时候显示出来；Q46 顶层的网表里面不包含里面的BLOCK的网表，这个需要怎么接起来

### 9. Abstract 提取 LEF 文件流程介绍

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`LEF` `层次化` `LEF abstract`
- **摘要**：微信公众号资料，主题为「Abstract 提取 LEF 文件流程介绍」。原始汇总标注要点：IC6.1.8 + Block 类型，最详细，含各 tab 逐项说明。在问答汇总中被 1 个问题引用（Q16）。
- **关键要点**：
  - IC6.1.8 + Block 类型，最详细，含各 tab 逐项说明
- **原文链接**：http://mp.weixin.qq.com/s?__biz=Mzg3Mjg0MDk1Mg==&mid=2247485963&idx=1&sn=13b02fbe7058deb9c049ca49f5d345d4
- **引用问题**（引用 1 次，1 个问题）：Q16 virtuoso怎么抽取lef

### 10. Block PD 应该提交哪些数据

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`write_lef_abstract` `abstract` `层次化` `LEF abstract`
- **摘要**：技术博客资料，主题为「Block PD 应该提交哪些数据」。原始汇总标注要点：write_lef_abstract + PG pin 提取实践。在问答汇总中被 1 个问题引用（Q17）。
- **关键要点**：
  - write_lef_abstract + PG pin 提取实践
- **原文链接**：https://blog.csdn.net/tao_zt/article/details/102456907
- **引用问题**（引用 1 次，1 个问题）：Q17 写出顶层lef的时候，怎么把子模块的lef和pinshape 同

### 11. Cadence Abstract Generator User Guide

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`Abstract/Virtuoso` `层次化` `LEF abstract`
- **摘要**：高校/竞赛/标准课程资料，主题为「Cadence Abstract Generator User Guide」。在问答汇总中被 1 个问题引用（Q86）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.ece.cmu.edu/~sandbox/cadfaq/docs/abstract.pdf
- **引用问题**（引用 1 次，1 个问题）：Q86 lef形状不规则的情况下，应该怎么抽取lef？或者BLOCK放在

### 12. Cadence 论坛 -design_boundary

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`IMPLF-1000` `层次化` `LEF abstract`
- **摘要**：官方社区（Cadence Community）资料，主题为「Cadence 论坛 -design_boundary」。原始汇总标注要点：IMPLF-1000。在问答汇总中被 1 个问题引用（Q86）。
- **关键要点**：
  - IMPLF-1000
- **原文链接**：https://community.cadence.com/cadence_technology_forums/f/digital-implementation/45243/innovus---write_lef_abstract--design_boundary-option
- **引用问题**（引用 1 次，1 个问题）：Q86 lef形状不规则的情况下，应该怎么抽取lef？或者BLOCK放在
- **可信度**：官方

### 13. Cadence 论坛 abstract 缺 CLASS/SIZE

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`abstract` `层次化` `LEF abstract`
- **摘要**：官方社区（Cadence Community）资料，主题为「Cadence 论坛 abstract 缺 CLASS/SIZE」。原始汇总标注要点：Andrew Beckett。在问答汇总中被 1 个问题引用（Q86）。
- **关键要点**：
  - Andrew Beckett
- **原文链接**：https://community.cadence.com/thread/1352603?ContentTypeID=1
- **引用问题**（引用 1 次，1 个问题）：Q86 lef形状不规则的情况下，应该怎么抽取lef？或者BLOCK放在
- **可信度**：官方

### 14. DeepChip OVERLAP 建模讨论

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`OVERLAP` `层次化` `LEF abstract`
- **摘要**：技术博客/社区资料，主题为「DeepChip OVERLAP 建模讨论」。在问答汇总中被 1 个问题引用（Q86）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://deepchip.com/posts/0405.html
- **引用问题**（引用 1 次，1 个问题）：Q86 lef形状不规则的情况下，应该怎么抽取lef？或者BLOCK放在

### 15. EECS E6321 Tutorial

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`LEF` `Abstract/Virtuoso` `层次化` `LEF abstract`
- **摘要**：高校/竞赛/标准课程资料，主题为「EECS E6321 Tutorial」。原始汇总标注要点：Abstract Generator + CIW 导 LEF 实操截图。在问答汇总中被 1 个问题引用（Q16）。
- **关键要点**：
  - Abstract Generator + CIW 导 LEF 实操截图
- **原文链接**：https://charlottechen2002.github.io/files/elen6350_tutorial/Tutorial04.pdf
- **引用问题**（引用 1 次，1 个问题）：Q16 virtuoso怎么抽取lef

### 16. Hierarchical Flow Capabilities — Implementation/Chip Assembly

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`层次化` `LEF abstract`
- **摘要**：技术博客资料，主题为「Hierarchical Flow Capabilities — Implementation/Chip Assembly」。在问答汇总中被 1 个问题引用（Q47）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/weixin_45371279/article/details/149233272
- **引用问题**（引用 1 次，1 个问题）：Q47 怎么将pr以后的BLOCK的网表集成到pr以后的顶层网表上？顶层

### 17. Hierarchical Flow Partition

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`层次化` `LEF abstract`
- **摘要**：技术博客资料，主题为「Hierarchical Flow Partition」。原始汇总标注要点：Top-down & Bottom-up。在问答汇总中被 1 个问题引用（Q46）。
- **关键要点**：
  - Top-down & Bottom-up
- **原文链接**：https://blog.csdn.net/qq_39493558/article/details/143476135
- **引用问题**（引用 1 次，1 个问题）：Q46 顶层的网表里面不包含里面的BLOCK的网表，这个需要怎么接起来

### 18. Hierarchical Flow 实践

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`LEF` `层次化` `LEF abstract`
- **摘要**：技术博客/社区资料，主题为「Hierarchical Flow 实践」。原始汇总标注要点：LEF/FRAM 作为物理抽象模型的说明。在问答汇总中被 1 个问题引用（Q23）。
- **关键要点**：
  - LEF/FRAM 作为物理抽象模型的说明
- **原文链接**：http://www.lpqz.cn/news/195767
- **引用问题**（引用 1 次，1 个问题）：Q23 如何写出异形的fp的lef

### 19. Innovus 扁平化 vs 层次化实现方式

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`层次化` `Innovus` `LEF abstract`
- **摘要**：CSDN 文库问答资料，主题为「Innovus 扁平化 vs 层次化实现方式」。在问答汇总中被 1 个问题引用（Q46）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://wenku.csdn.net/answer/7a6ah1qwyear
- **引用问题**（引用 1 次，1 个问题）：Q46 顶层的网表里面不包含里面的BLOCK的网表，这个需要怎么接起来

### 20. Performing top level implementation for hierarchical/block IC design

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`层次化` `LEF abstract`
- **摘要**：官方社区（Cadence Community）资料，主题为「Performing top level implementation for hierarchical/block IC design」。原始汇总标注要点：Bottom-Up。在问答汇总中被 1 个问题引用（Q47）。
- **关键要点**：
  - Bottom-Up
- **原文链接**：https://community.cadence.com/cadence_technology_forums/f/digital-implementation/51211/innovus-performing-top-level-implementation-for-hierarchal-block-ic-design-bottom-up-approach/1382235
- **引用问题**（引用 1 次，1 个问题）：Q47 怎么将pr以后的BLOCK的网表集成到pr以后的顶层网表上？顶层
- **可信度**：官方

### 21. Step By Step 使用 Abstract 提取 LEF

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`LEF` `层次化` `LEF abstract`
- **摘要**：微信公众号资料，主题为「Step By Step 使用 Abstract 提取 LEF」。原始汇总标注要点：ICADV12.3，含 Bin 类型/LEF 5.8 说明。在问答汇总中被 1 个问题引用（Q16）。
- **关键要点**：
  - ICADV12.3，含 Bin 类型/LEF 5.8 说明
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzUzMDg1MDc1OQ==&mid=2247484152&idx=1&sn=b8c150f37dcc581068fe7dbee8d81870
- **引用问题**（引用 1 次，1 个问题）：Q16 virtuoso怎么抽取lef

### 22. UMBC CMPE641 LEF 讲义（lect04_LEF，含 OVERLAP 建模）

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`LEF` `OVERLAP` `层次化` `LEF abstract`
- **摘要**：高校/竞赛/标准课程资料，主题为「UMBC CMPE641 LEF 讲义（lect04_LEF，含 OVERLAP 建模）」。在问答汇总中被 1 个问题引用（Q86）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://courses.cs.umbc.edu/graduate/CMPE641/Fall08/cpatel2/slides/lect04_LEF.pdf
- **引用问题**（引用 1 次，1 个问题）：Q86 lef形状不规则的情况下，应该怎么抽取lef？或者BLOCK放在

### 23. UMich Abstract Editor Tutorial

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`Abstract/Virtuoso` `层次化` `LEF abstract`
- **摘要**：高校/竞赛/标准课程资料，主题为「UMich Abstract Editor Tutorial」。原始汇总标注要点：整合版入口 Tools→Abstract Editor。在问答汇总中被 1 个问题引用（Q16）。
- **关键要点**：
  - 整合版入口 Tools→Abstract Editor
- **原文链接**：http://www.eecs.umich.edu/courses/eecs427/f08/tutorial4.pdf
- **引用问题**（引用 1 次，1 个问题）：Q16 virtuoso怎么抽取lef

### 24. Virtuoso 与 Innovus 接口网表不一致排查

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`netlist` `Innovus` `Abstract/Virtuoso` `层次化` `LEF abstract`
- **摘要**：技术论坛资料，主题为「Virtuoso 与 Innovus 接口网表不一致排查」。在问答汇总中被 1 个问题引用（Q45）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://ask.csdn.net/questions/9060638
- **引用问题**（引用 1 次，1 个问题）：Q45 顶层网表和BLOCK之间的网表不连接起来

### 25. innovus 切分模块并做端口对齐

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`Innovus` `层次化` `LEF abstract`
- **摘要**：技术博客资料，主题为「innovus 切分模块并做端口对齐」。原始汇总标注要点：CSDN，Jijimark。在问答汇总中被 1 个问题引用（Q45）。
- **关键要点**：
  - CSDN，Jijimark
- **原文链接**：https://blog.csdn.net/Jijimark/article/details/148234555
- **引用问题**（引用 1 次，1 个问题）：Q45 顶层网表和BLOCK之间的网表不连接起来

### 26. learnsure 不规则 LEF： ；拾陆楼 2025-10-27 条目

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`LEF` `层次化` `LEF abstract`
- **摘要**：技术博客资料，主题为「learnsure 不规则 LEF： ；拾陆楼 2025-10-27 条目」。在问答汇总中被 1 个问题引用（Q86）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/m0_61544122/category_11809961.html
- **引用问题**（引用 1 次，1 个问题）：Q86 lef形状不规则的情况下，应该怎么抽取lef？或者BLOCK放在

### 27. write_lef_abstract 官方 help 选项全表

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`write_lef_abstract` `abstract` `层次化` `LEF abstract`
- **摘要**：文档镜像（第三方）资料，主题为「write_lef_abstract 官方 help 选项全表」。在问答汇总中被 1 个问题引用（Q17）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://studylib.net/doc/27519124/warnings-analysis
- **引用问题**（引用 1 次，1 个问题）：Q17 写出顶层lef的时候，怎么把子模块的lef和pinshape 同

### 28. 公众号《Step By Step Use Abstract 提取LEF File》

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`层次化` `LEF abstract`
- **摘要**：技术博客资料，主题为「公众号《Step By Step Use Abstract 提取LEF File》」。在问答汇总中被 1 个问题引用（Q86）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://developer.cloud.tencent.com/article/1507127?policyId=1004
- **引用问题**（引用 1 次，1 个问题）：Q86 lef形状不规则的情况下，应该怎么抽取lef？或者BLOCK放在

### 29. 公众号「集成电路设计及EDA教程」《如何抽取OCOVL的LEF以及遇到的问题》

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`层次化` `LEF abstract`
- **摘要**：微信公众号资料，主题为「公众号「集成电路设计及EDA教程」《如何抽取OCOVL的LEF以及遇到的问题》」。在问答汇总中被 1 个问题引用（Q86）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzIyMjc3MDU5Mw==&mid=2247498381&idx=1&sn=c24b7545a3ca9a05ea5865c5fd0d50c3
- **引用问题**（引用 1 次，1 个问题）：Q86 lef形状不规则的情况下，应该怎么抽取lef？或者BLOCK放在

### 30. 公众号同名文章

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`层次化` `LEF abstract`
- **摘要**：微信公众号资料，主题为「公众号同名文章」。原始汇总标注要点：同一结论的公众号版本。在问答汇总中被 1 个问题引用（Q67）。
- **关键要点**：
  - 同一结论的公众号版本
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzI1MzAyNTA1Mg==&mid=2652113637&idx=1&sn=8e9b19c628d42fed821fcb44cf0d3c01
- **引用问题**（引用 1 次，1 个问题）：Q67 write lef abstract里面没有pin，怎么lef里

### 31. 爱代码爱编程《基于 Innovus 的数字 IC 复杂层次化物理设计》

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`层次化` `签核` `Innovus` `LEF abstract`
- **摘要**：技术博客/社区资料，主题为「爱代码爱编程《基于 Innovus 的数字 IC 复杂层次化物理设计》」。原始汇总标注要点：各阶段分步修复与 signoff 流程。在问答汇总中被 1 个问题引用（Q104）。
- **关键要点**：
  - 各阶段分步修复与 signoff 流程
- **原文链接**：https://icode.best/i/90143136199895
- **引用问题**（引用 1 次，1 个问题）：Q104 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 32. 用 Virtuoso 和 Abstract 完成 gds2lef

- **分类**：层次化与 LEF 抽象
- **标签（关键词）**：`Abstract/Virtuoso` `层次化` `LEF abstract`
- **摘要**：技术博客资料，主题为「用 Virtuoso 和 Abstract 完成 gds2lef」。原始汇总标注要点：两条路线对比。在问答汇总中被 1 个问题引用（Q16）。
- **关键要点**：
  - 两条路线对比
- **原文链接**：https://ic16thfloor.blog.csdn.net/article/details/128236696
- **引用问题**（引用 1 次，1 个问题）：Q16 virtuoso怎么抽取lef
