# 06-routing · Routing 布线

> 分类说明：NanoRoute 选项、preferred direction、open/short、pin access、NDR、antenna、DRC 修复、ecoRoute、删走线、verifyConnectivity。条目数 29。
> 摘要与要点来自《芯片后端问答参考来源汇总》的标题标注与引用问题上下文，未重新抓取原文；标 ⚠ 的条目引用前须实测。

### 1. Innovus DRV 修复完全指南

- **分类**：Routing 布线
- **标签（关键词）**：`DRV` `Innovus` `routing`
- **摘要**：技术博客资料，主题为「Innovus DRV 修复完全指南」。在问答汇总中被 3 个问题引用（Q8、Q110、Q111）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/zero_lz_/article/details/159788377
- **引用问题**（引用 3 次，3 个问题）：Q8 为什么place阶段给BLOCK的模拟pin上加上了buff？；Q110 prects阶段，innovus里的optimize desig；Q111 @芯站 总结一下optdesign的修复原理以及具体修复内容

### 2. Preferred routing direction in metal layers

- **分类**：Routing 布线
- **标签（关键词）**：`DIRECTION` `routing`
- **摘要**：社区手册（pdVerse）资料，主题为「Preferred routing direction in metal layers」。在问答汇总中被 2 个问题引用（Q55、Q56）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://pdverse.net/prepsprint/pnr/preferred-routing-direction
- **引用问题**（引用 2 次，2 个问题）：Q55 帮我回答这个问题 @image#1:screenshot_202；Q56 Preferred routing direction 与相邻层

### 3. verify_drc 不查天线 —— 公众号《布线（下）：SI 感知、天线修复》及 21IC《十条消除 DRC 和 Antenna 的方法》

- **分类**：Routing 布线
- **标签（关键词）**：`verify_drc` `SI` `DRC` `antenna` `routing`
- **摘要**：技术博客/社区资料，主题为「verify_drc 不查天线 —— 公众号《布线（下）：SI 感知、天线修复》及 21IC《十条消除 DRC 和 Antenna 的方法》」。在问答汇总中被 2 个问题引用（Q91、Q112）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.21ic.com/a/911319.html
- **引用问题**（引用 2 次，2 个问题）：Q91 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q112 @芯站 后端中，如何避免天线效应

### 4. 公众号 吾爱IC社区《手把手教你分析解决 Innovus DRC Violation 和 Antenna Effect Violation》

- **分类**：Routing 布线
- **标签（关键词）**：`ecoRoute` `DRC` `ECO` `Innovus` `routing`
- **摘要**：微信公众号资料，主题为「公众号 吾爱IC社区《手把手教你分析解决 Innovus DRC Violation 和 Antenna Effect Violation》」。原始汇总标注要点：ecoRoute 增量重绕实战。在问答汇总中被 2 个问题引用（Q71、Q112）。
- **关键要点**：
  - ecoRoute 增量重绕实战
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzU5NzQ1NDI5Nw==&mid=2247494580&idx=1&sn=74b02e63910b186f2956a055dd750f5b
  - 镜像：http://mp.weixin.qq.com/s?__biz=MzU5NzQ1NDI5Nw==&mid=2247494580&idx=1&sn=74b02e63910b186f2956a055dd750f5b&chksm=ff9d7cc2204fd2572afea1e319235fcd84a1abf65be3bed46fe34590c9aec43b28ff09563606#rd
- **引用问题**（引用 2 次，2 个问题）：Q71 lef修改了一些pin的方向，这个重新读入以后会影响什么，是否需；Q112 @芯站 后端中，如何避免天线效应

### 5. DRC 不收敛时的分型排查

- **分类**：Routing 布线
- **标签（关键词）**：`DRC` `NDR` `pin access` `macro` `routing`
- **摘要**：社区手册（pdVerse）资料，主题为「DRC 不收敛时的分型排查」。原始汇总标注要点：按位置聚类判断 pin access / 密度 / macro 边缘 / NDR。在问答汇总中被 1 个问题引用（Q31）。
- **关键要点**：
  - 按位置聚类判断 pin access / 密度 / macro 边缘 / NDR
- **原文链接**：https://pdverse.net/prepsprint/pnr/drc-convergence-stuck
- **引用问题**（引用 1 次，1 个问题）：Q31 Innovus里NoRoute违例是什么愿意，怎么修复

### 6. IC 技术圈，"editDeleteViolations 不能用了?" — editDelete -regular_wire_with_drc / -nets

- **分类**：Routing 布线
- **标签（关键词）**：`editDeleteViolations` `editDelete` `routing`
- **摘要**：技术博客/社区资料，主题为「IC 技术圈，"editDeleteViolations 不能用了?" — editDelete -regular_wire_with_drc / -nets」。在问答汇总中被 1 个问题引用（Q118）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://iccircle.com/column?id=468
- **引用问题**（引用 1 次，1 个问题）：Q118 删除版图的走线用什么命令

### 7. ISPD 2018/2019 Contest 官方文档

- **分类**：Routing 布线
- **标签（关键词）**：`verifyGeometry` `verify_drc` `verifyConnectivity` `routing`
- **摘要**：高校/竞赛/标准课程资料，主题为「ISPD 2018/2019 Contest 官方文档」。原始汇总标注要点：verifyGeometry/verify_drc/verifyConnectivity 报告格式实例。在问答汇总中被 1 个问题引用（Q19）。
- **关键要点**：
  - verifyGeometry/verify_drc/verifyConnectivity 报告格式实例
- **原文链接**：https://www.ispd.cc/contests/19/Instruction_to_generate_violation_report_by_Innovus_2019.pdf
- **引用问题**（引用 1 次，1 个问题）：Q19 legacy ui下，各个步骤需要吐出的报告以及指令

### 8. Innovus Foundation Flow 中 route 阶段默认的 setNanoRouteMode -routeWithTimingDriven / setDelayCalMode -siAware 配置

- **分类**：Routing 布线
- **标签（关键词）**：`setNanoRouteMode` `setDelayCalMode` `routing` `Innovus`
- **摘要**：开源仓库资料，主题为「Innovus Foundation Flow 中 route 阶段默认的 setNanoRouteMode -routeWithTimingDriven / setDelayCalMode -siAware 配置」。在问答汇总中被 1 个问题引用（Q39）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://github.com/mflowgen/mflowgen/issues/139
- **引用问题**（引用 1 次，1 个问题）：Q39 routeDesign时跳过RC环节，怎么设置

### 9. Innovus verifyConnectivity 行为与局限

- **分类**：Routing 布线
- **标签（关键词）**：`verifyConnectivity` `Innovus` `routing`
- **摘要**：技术论坛资料，主题为「Innovus verifyConnectivity 行为与局限」。原始汇总标注要点：EDABoard 社区讨论。在问答汇总中被 1 个问题引用（Q45）。
- **关键要点**：
  - EDABoard 社区讨论
- **原文链接**：https://www.edaboard.com/threads/verifyconnectivity-error-cadence-innovus.407122/
- **引用问题**（引用 1 次，1 个问题）：Q45 顶层网表和BLOCK之间的网表不连接起来

### 10. Innovus 手工布线实战 — deleteRoute 删除整条/某段走线

- **分类**：Routing 布线
- **标签（关键词）**：`deleteRoute` `routing` `Innovus`
- **摘要**：技术博客/社区资料，主题为「Innovus 手工布线实战 — deleteRoute 删除整条/某段走线」。在问答汇总中被 1 个问题引用（Q118）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：http://www.nxbn.cn/house/10761.html
- **引用问题**（引用 1 次，1 个问题）：Q118 删除版图的走线用什么命令

### 11. LEF/DEF Language Reference, Appendix B "Optimizing LEF Technology for Place and Route"

- **分类**：Routing 布线
- **标签（关键词）**：`LEF` `DEF` `日志解读` `routing`
- **摘要**：技术博客/社区资料，主题为「LEF/DEF Language Reference, Appendix B "Optimizing LEF Technology for Place and Route"」。原始汇总标注要点：M1/奇数层 horizontal、M2/偶数层 vertical。在问答汇总中被 1 个问题引用（Q55）。
- **关键要点**：
  - M1/奇数层 horizontal
  - M2/偶数层 vertical
- **原文链接**：http://coriolis.lip6.fr/doc/lefdef/lefdefref/OptimizingLEFTechnology.html
- **引用问题**（引用 1 次，1 个问题）：Q55 帮我回答这个问题 @image#1:screenshot_202

### 12. Synopsys ICC II Flip-Chip Lab — remove_routes -rdl -nets

- **分类**：Routing 布线
- **标签（关键词）**：`remove_routes` `routing`
- **摘要**：文档镜像（第三方）资料，主题为「Synopsys ICC II Flip-Chip Lab — remove_routes -rdl -nets」。在问答汇总中被 1 个问题引用（Q118）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://pdfcoffee.com/flipchiplab-201806-sp2-pdf-free.html
- **引用问题**（引用 1 次，1 个问题）：Q118 删除版图的走线用什么命令

### 13. The Metal Stack: Layers, Vias and Pitches — ChipVerify

- **分类**：Routing 布线
- **标签（关键词）**：`routing`
- **摘要**：技术博客/社区资料，主题为「The Metal Stack: Layers, Vias and Pitches — ChipVerify」。在问答汇总中被 1 个问题引用（Q55）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://chipverify.com/physical-design/the-metal-stack
- **引用问题**（引用 1 次，1 个问题）：Q55 帮我回答这个问题 @image#1:screenshot_202

### 14. Why do we alternate directions between metal layers? — Electronics Stack Exchange

- **分类**：Routing 布线
- **标签（关键词）**：`preferred direction` `DIRECTION` `routing`
- **摘要**：技术论坛资料，主题为「Why do we alternate directions between metal layers? — Electronics Stack Exchange」。在问答汇总中被 1 个问题引用（Q55）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://electronics.stackexchange.com/questions/694219/why-do-we-alternate-directions-between-metal-layers
- **引用问题**（引用 1 次，1 个问题）：Q55 帮我回答这个问题 @image#1:screenshot_202

### 15. checkRoute 与 verifyConnectivity 的区别，官方工程师明确建议不用 checkRoute 查连接性

- **分类**：Routing 布线
- **标签（关键词）**：`checkRoute` `verifyConnectivity` `routing`
- **摘要**：官方社区（Cadence Community）资料，主题为「checkRoute 与 verifyConnectivity 的区别，官方工程师明确建议不用 checkRoute 查连接性」。在问答汇总中被 1 个问题引用（Q31）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://community.cadence.com/cadence_technology_forums/f/digital-implementation/43877/checkroute-or-verifyconnectivity/1373691
- **引用问题**（引用 1 次，1 个问题）：Q31 Innovus里NoRoute违例是什么愿意，怎么修复
- **可信度**：官方

### 16. open net 的三大成因

- **分类**：Routing 布线
- **标签（关键词）**：`skip_routing` `ecoRoute` `IP` `open` `ECO` `routing`
- **摘要**：技术博客资料，主题为「open net 的三大成因」。原始汇总标注要点：skip_routing 属性、ecoRoute -modifyOnlyLayers 限层、IP pin 不在 track。在问答汇总中被 1 个问题引用（Q31）。
- **关键要点**：
  - skip_routing 属性
  - ecoRoute -modifyOnlyLayers 限层
  - IP pin 不在 track
- **原文链接**：https://blog.csdn.net/weixin_37584728/article/details/145782519
- **引用问题**（引用 1 次，1 个问题）：Q31 Innovus里NoRoute违例是什么愿意，怎么修复

### 17. pin access 导致 short/open 的机理与 -routeWithViaOnlyForStandardCellPin / -routeWithViaInPin 用法

- **分类**：Routing 布线
- **标签（关键词）**：`open` `short` `pin access` `routing`
- **摘要**：技术博客资料，主题为「pin access 导致 short/open 的机理与 -routeWithViaOnlyForStandardCellPin / -routeWithViaInPin 用法」。在问答汇总中被 1 个问题引用（Q31）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/weixin_37584728/article/details/146178552
- **引用问题**（引用 1 次，1 个问题）：Q31 Innovus里NoRoute违例是什么愿意，怎么修复

### 18. setNanoRouteMode -routeWithTimingDriven false 用于关掉时序驱动绕线的官方示例

- **分类**：Routing 布线
- **标签（关键词）**：`setNanoRouteMode` `routing`
- **摘要**：官方社区（Cadence Community）资料，主题为「setNanoRouteMode -routeWithTimingDriven false 用于关掉时序驱动绕线的官方示例」。在问答汇总中被 1 个问题引用（Q39）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://community.cadence.com/cadence_technology_forums/f/27/t/12933
- **引用问题**（引用 1 次，1 个问题）：Q39 routeDesign时跳过RC环节，怎么设置
- **可信度**：官方

### 19. setNanoRouteMode 选项分组详解

- **分类**：Routing 布线
- **标签（关键词）**：`setNanoRouteMode` `SI` `routing`
- **摘要**：技术博客资料，主题为「setNanoRouteMode 选项分组详解」。原始汇总标注要点：迭代控制、SI、multi-cut via 等。在问答汇总中被 1 个问题引用（Q39）。
- **关键要点**：
  - 迭代控制
  - SI
  - multi-cut via 等
- **原文链接**：https://blog.csdn.net/weixin_50820814/article/details/146189672
- **引用问题**（引用 1 次，1 个问题）：Q39 routeDesign时跳过RC环节，怎么设置

### 20. 《Innovus中DRC与天线效应的物理耦合分析与协同修复》

- **分类**：Routing 布线
- **标签（关键词）**：`antenna` `Innovus` `routing`
- **摘要**：技术博客资料，主题为「《Innovus中DRC与天线效应的物理耦合分析与协同修复》」。原始汇总标注要点：diode vs jumper 物理代价权衡。在问答汇总中被 1 个问题引用（Q112）。
- **关键要点**：
  - diode vs jumper 物理代价权衡
- **原文链接**：https://blog.csdn.net/weixin_29169899/article/details/165546964
- **引用问题**（引用 1 次，1 个问题）：Q112 @芯站 后端中，如何避免天线效应

### 21. 《Innovus命令

- **分类**：Routing 布线
- **标签（关键词）**：`clearDrc` `Innovus` `routing`
- **摘要**：技术博客资料，主题为「《Innovus命令」。原始汇总标注要点：clearDrc》。在问答汇总中被 1 个问题引用（Q85）。
- **关键要点**：
  - clearDrc》
- **原文链接**：https://blog.csdn.net/qq_36480087/article/details/127770696/
- **引用问题**（引用 1 次，1 个问题）：Q85 innovus的verifydrc的时候标志了很多具体坐标的re

### 22. 《批量解决 G4:M7i DRC Violation》

- **分类**：Routing 布线
- **标签（关键词）**：`DRC` `routing`
- **摘要**：技术博客资料，主题为「《批量解决 G4:M7i DRC Violation》」。在问答汇总中被 1 个问题引用（Q85）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://m.blog.csdn.net/weixin_37584728/article/details/147227533
- **引用问题**（引用 1 次，1 个问题）：Q85 innovus的verifydrc的时候标志了很多具体坐标的re

### 23. 《自动修复 Min Step DRC Violation》

- **分类**：Routing 布线
- **标签（关键词）**：`DRC` `routing`
- **摘要**：技术博客资料，主题为「《自动修复 Min Step DRC Violation》」。在问答汇总中被 1 个问题引用（Q85）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/weixin_37584728/article/details/143632316
- **引用问题**（引用 1 次，1 个问题）：Q85 innovus的verifydrc的时候标志了很多具体坐标的re

### 24. 公众号 Innovus 系列《第八篇：布线(下)

- **分类**：Routing 布线
- **标签（关键词）**：`verify_antenna` `SI` `antenna` `routing` `Innovus`
- **摘要**：微信公众号资料，主题为「公众号 Innovus 系列《第八篇：布线(下)」。原始汇总标注要点：SI 感知、天线修复与 via 治理》（两阶段修复、verify_antenna、两遍走技巧）。在问答汇总中被 1 个问题引用（Q112）。
- **关键要点**：
  - SI 感知
  - 天线修复与 via 治理》（两阶段修复
  - verify_antenna
  - 两遍走技巧）
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzUyMjk4MDI4MA==&mid=2247484664&idx=1&sn=6c2be8b0d4ba12079c47852cce2be008
- **引用问题**（引用 1 次，1 个问题）：Q112 @芯站 后端中，如何避免天线效应

### 25. 公众号「随芯所欲」《Innovus修复Short的脚本分享》

- **分类**：Routing 布线
- **标签（关键词）**：`脚本` `Innovus` `routing`
- **摘要**：微信公众号资料，主题为「公众号「随芯所欲」《Innovus修复Short的脚本分享》」。在问答汇总中被 1 个问题引用（Q85）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzIyMjc3MDU5Mw==&mid=2247495844&idx=1&sn=b83a7cf1ac2cce1f14929badac84922a
- **引用问题**（引用 1 次，1 个问题）：Q85 innovus的verifydrc的时候标志了很多具体坐标的re

### 26. 十条消除 DRC/未绕通的手段

- **分类**：Routing 布线
- **标签（关键词）**：`DRC` `routing`
- **摘要**：技术博客资料，主题为「十条消除 DRC/未绕通的手段」。原始汇总标注要点：迭代次数、局部 partial blockage、加层。在问答汇总中被 1 个问题引用（Q31）。
- **关键要点**：
  - 迭代次数
  - 局部 partial blockage
  - 加层
- **原文链接**：https://cloud.tencent.com/developer/article/1867483
- **引用问题**（引用 1 次，1 个问题）：Q31 Innovus里NoRoute违例是什么愿意，怎么修复

### 27. 博客园《对 net 的物理约束总结》

- **分类**：Routing 布线
- **标签（关键词）**：`routing`
- **摘要**：技术博客/社区资料，主题为「博客园《对 net 的物理约束总结》」。在问答汇总中被 1 个问题引用（Q10）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.cnblogs.com/lelin/p/12698020.html
- **引用问题**（引用 1 次，1 个问题）：Q10 帮我检查set ideal network是否可用

### 28. 易微邦社区《streamOut layermap 和 innovus drc violation》

- **分类**：Routing 布线
- **标签（关键词）**：`streamOut` `setAttribute` `dbGet` `NDR` `layer map` `Innovus` `routing`
- **摘要**：技术博客/社区资料，主题为「易微邦社区《streamOut layermap 和 innovus drc violation》」。原始汇总标注要点：setAttribute -net -non_default_rule + dbGet 自检流程。在问答汇总中被 1 个问题引用（Q82）。
- **关键要点**：
  - setAttribute -net -non_default_rule + dbGet 自检流程
- **原文链接**：https://www.ewbang.com/community/article/details/1000203044.html
- **引用问题**（引用 1 次，1 个问题）：Q82 addndr帮我自信检查

### 29. 本地知识卡 innovus.md，源自公众号《Innovus系列·第七篇：布线(上)》

- **分类**：Routing 布线
- **标签（关键词）**：`setNanoRouteMode` `NDR` `ECO` `routing` `Innovus`
- **摘要**：微信公众号资料，主题为「本地知识卡 innovus.md，源自公众号《Innovus系列·第七篇：布线(上)》」。原始汇总标注要点：NDR 两步链路 / setNanoRouteMode / 手工线被 ECO 抹掉的坑。在问答汇总中被 1 个问题引用（Q81）。
- **关键要点**：
  - NDR 两步链路 / setNanoRouteMode / 手工线被 ECO 抹掉的坑
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzUyMjk4MDI4MA==&mid=2247484651&idx=1&sn=fef5cddaecda9b76ba4efc8dd67e6abb
- **引用问题**（引用 1 次，1 个问题）：Q81 innovus怎么修改走线的宽度，使其某几个指定pin的绕线宽度
