# 03-powerplan-ir-em · 电源规划与 IR/EM

> 分类说明：PG ring/stripe/followpin、globalNetConnect、PSDL、via 阵列、decap、电源 PAD、RedHawk 输入与 IR/EM 报告解读、动态 IR。条目数 17。
> 摘要与要点来自《芯片后端问答参考来源汇总》的标题标注与引用问题上下文，未重新抓取原文；标 ⚠ 的条目引用前须实测。

### 1. Creating power PADS

- **分类**：电源规划与 IR/EM
- **标签（关键词）**：`addInst` `电源规划` `IR drop`
- **摘要**：官方社区（Cadence Community）资料，主题为「Creating power PADS」。原始汇总标注要点：addInst 官方用法示例。在问答汇总中被 1 个问题引用（Q114）。
- **关键要点**：
  - addInst 官方用法示例
- **原文链接**：https://community.cadence.com/cadence_technology_forums/f/digital-implementation/36226/creating-power-pads/1348484
- **引用问题**（引用 1 次，1 个问题）：Q114 @芯站 Innovus中placeInstance 和addin
- **可信度**：官方

### 2. ICCircle《动态 IR drop 最坏情形模板及复用》

- **分类**：电源规划与 IR/EM
- **标签（关键词）**：`IR drop` `动态 IR` `电源规划`
- **摘要**：技术博客/社区资料，主题为「ICCircle《动态 IR drop 最坏情形模板及复用》」。在问答汇总中被 1 个问题引用（Q43）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://iccircle.com/column?id=610
- **引用问题**（引用 1 次，1 个问题）：Q43 电源围绕decap是什么，有什么用，实际用例是什么样子？

### 3. Innovus Power-planning qualification

- **分类**：电源规划与 IR/EM
- **标签（关键词）**：`Innovus` `电源规划` `IR drop`
- **摘要**：社区手册（pdVerse）资料，主题为「Innovus Power-planning qualification」。在问答汇总中被 1 个问题引用（Q45）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://pdverse.net/innovus/chapter-5
- **引用问题**（引用 1 次，1 个问题）：Q45 顶层网表和BLOCK之间的网表不连接起来

### 4. RedHawk 解析 PAD / IOPAD 的实现方法

- **分类**：电源规划与 IR/EM
- **标签（关键词）**：`Tcl` `RedHawk` `电源规划` `IR drop`
- **摘要**：技术博客资料，主题为「RedHawk 解析 PAD / IOPAD 的实现方法」。原始汇总标注要点：含 getinfo2IODEF.tcl。在问答汇总中被 1 个问题引用（Q15）。
- **关键要点**：
  - 含 getinfo2IODEF.tcl
- **原文链接**：https://blog.csdn.net/kobayashiyou/article/details/119332433
- **引用问题**（引用 1 次，1 个问题）：Q15 抓Pad中心点和io中心点距离

### 5. RedHawk-SC Power Integrity and Reliability Signoff

- **分类**：电源规划与 IR/EM
- **标签（关键词）**：`RedHawk` `电源规划` `IR drop`
- **摘要**：官方文档/产品页资料，主题为「RedHawk-SC Power Integrity and Reliability Signoff」。在问答汇总中被 1 个问题引用（Q102）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.ansys.com/products/semiconductors/ansys-redhawk
- **引用问题**（引用 1 次，1 个问题）：Q102 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流
- **可信度**：官方

### 6. RedHawk/RedHawk-SC 知识卡

- **分类**：电源规划与 IR/EM
- **标签（关键词）**：`APL` `RedHawk` `电源规划` `IR drop`
- **摘要**：社区手册（pdVerse）资料，主题为「RedHawk/RedHawk-SC 知识卡」。原始汇总标注要点：本地专家知识库，2026-10-25 整理，含修复优先级与 APL CDEV 说明。在问答汇总中被 1 个问题引用（Q43）。
- **关键要点**：
  - 本地专家知识库，2026-10-25 整理，含修复优先级与 APL CDEV 说明
- **原文链接**：https://pdverse.net/prepsprint/pnr/redhawk-standalone-flow
- **引用问题**（引用 1 次，1 个问题）：Q43 电源围绕decap是什么，有什么用，实际用例是什么样子？

### 7. Yodalee《數位電路設計系列 - INNOVUS PowerPlan》

- **分类**：电源规划与 IR/EM
- **标签（关键词）**：`addStripe` `routing` `Innovus` `电源规划` `IR drop`
- **摘要**：技术博客/社区资料，主题为「Yodalee《數位電路設計系列 - INNOVUS PowerPlan》」。原始汇总标注要点：addStripe stack via 层、sroute Via Generation 选项。在问答汇总中被 1 个问题引用（Q88）。
- **关键要点**：
  - addStripe stack via 层
  - sroute Via Generation 选项
- **原文链接**：https://yodalee.me/2026/06/aprpowerplan/
- **引用问题**（引用 1 次，1 个问题）：Q88 我们在powerplan的时候，知道金属最小线宽要，要怎么设置合

### 8. 《Innovus PSDL：从零到一，手把手教你写好电源网格“蓝图”》

- **分类**：电源规划与 IR/EM
- **标签（关键词）**：`route_pg` `verify_pg` `write_psdl` `PSDL` `routing` `Innovus` `电源规划` `IR drop`
- **摘要**：技术博客资料，主题为「《Innovus PSDL：从零到一，手把手教你写好电源网格“蓝图”》」。原始汇总标注要点：route_pg / verify_pg / write_psdl，22.1+。在问答汇总中被 1 个问题引用（Q88）。
- **关键要点**：
  - route_pg / verify_pg / write_psdl，22.1+
- **原文链接**：https://blog.csdn.net/weixin_50820814/article/details/159213450
- **引用问题**（引用 1 次，1 个问题）：Q88 我们在powerplan的时候，知道金属最小线宽要，要怎么设置合

### 9. 《innovus: 创建PG port与terminal的方法》

- **分类**：电源规划与 IR/EM
- **标签（关键词）**：`createPhysicalPin` `createPGPin` `saveNetlist` `Innovus` `电源规划` `IR drop`
- **摘要**：技术博客资料，主题为「《innovus: 创建PG port与terminal的方法》」。原始汇总标注要点：createPhysicalPin / createPGPin 实例、saveNetlist -includePowerGround。在问答汇总中被 1 个问题引用（Q117）。
- **关键要点**：
  - createPhysicalPin / createPGPin 实例
  - saveNetlist -includePowerGround
- **原文链接**：https://blog.csdn.net/m0_61544122/article/details/148953928
- **引用问题**（引用 1 次，1 个问题）：Q117 @芯站 CreatePhysicalPin创建时写错了net名，

### 10. 博客园 ASIC-Horizon《IR-drop问题的分析与修复(五): Padding Clock Cells》

- **分类**：电源规划与 IR/EM
- **标签（关键词）**：`IR drop` `电源规划`
- **摘要**：技术博客/社区资料，主题为「博客园 ASIC-Horizon《IR-drop问题的分析与修复(五): Padding Clock Cells》」。在问答汇总中被 1 个问题引用（Q43）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.cnblogs.com/ASIC-Horizon/p/12316861.html
- **引用问题**（引用 1 次，1 个问题）：Q43 电源围绕decap是什么，有什么用，实际用例是什么样子？

### 11. 博客园 ASIC-Horizon《IR-drop问题的分析与修复(六): Add Halo for Macro》

- **分类**：电源规划与 IR/EM
- **标签（关键词）**：`IR drop` `电源规划`
- **摘要**：技术博客/社区资料，主题为「博客园 ASIC-Horizon《IR-drop问题的分析与修复(六): Add Halo for Macro》」。在问答汇总中被 1 个问题引用（Q43）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.cnblogs.com/ASIC-Horizon/p/12299581.html
- **引用问题**（引用 1 次，1 个问题）：Q43 电源围绕decap是什么，有什么用，实际用例是什么样子？

### 12. 墨天轮《PA基础知识(一)

- **分类**：电源规划与 IR/EM
- **标签（关键词）**：`APL` `AVM` `RedHawk` `电源规划` `IR drop`
- **摘要**：技术博客/社区资料，主题为「墨天轮《PA基础知识(一)」。原始汇总标注要点：RedHawk输入数据简介》（APL/AVM/输入文件说明）。在问答汇总中被 1 个问题引用（Q43）。
- **关键要点**：
  - RedHawk输入数据简介》（APL/AVM/输入文件说明）
- **原文链接**：https://modb.pro/db/100748
- **引用问题**（引用 1 次，1 个问题）：Q43 电源围绕decap是什么，有什么用，实际用例是什么样子？

### 13. 夸智网《Innovus addStripe 命令用法详解》

- **分类**：电源规划与 IR/EM
- **标签（关键词）**：`addStripe` `die/core 边界` `Innovus` `电源规划` `IR drop`
- **摘要**：技术博客/社区资料，主题为「夸智网《Innovus addStripe 命令用法详解》」。原始汇总标注要点：start_offset 至左 core 边界。在问答汇总中被 1 个问题引用（Q89）。
- **关键要点**：
  - start_offset 至左 core 边界
- **原文链接**：https://www.kuazhi.com/post/716426089.html
- **引用问题**（引用 1 次，1 个问题）：Q89 powerplan打powerstripe的脚本模板，要从cor

### 14. 微信公众号《Innovus 系列·第三篇：电源规划》

- **分类**：电源规划与 IR/EM
- **标签（关键词）**：`verifyConnectivity` `Innovus` `电源规划` `IR drop`
- **摘要**：微信公众号资料，主题为「微信公众号《Innovus 系列·第三篇：电源规划》」。原始汇总标注要点：流程顺序与 verifyConnectivity 用法。在问答汇总中被 1 个问题引用（Q89）。
- **关键要点**：
  - 流程顺序与 verifyConnectivity 用法
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzUyMjk4MDI4MA==&mid=2247484620&idx=1&sn=00ffb48d908dde86c9a61a18e09646b3
- **引用问题**（引用 1 次，1 个问题）：Q89 powerplan打powerstripe的脚本模板，要从cor

### 15. 微信公众号「IC进化手记(12) Power Network」

- **分类**：电源规划与 IR/EM
- **标签（关键词）**：`电源规划` `IR drop`
- **摘要**：微信公众号资料，主题为「微信公众号「IC进化手记(12) Power Network」」。原始汇总标注要点：VIARULE ROWCOL 阵列、LEF58_POWERVIA、ring/mesh 交叉点密度经验值。在问答汇总中被 1 个问题引用（Q88）。
- **关键要点**：
  - VIARULE ROWCOL 阵列
  - LEF58_POWERVIA
  - ring/mesh 交叉点密度经验值
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzkzMzk3MDQxNQ==&mid=2247483763&idx=1&sn=4a4b321b560d6f22a9dd5178e2050430&chksm=c3467a7de43458948c611d394002ecdc5c23aa039e8cf557954ed6b970c3dbbf1fa3a85e6859#rd
- **引用问题**（引用 1 次，1 个问题）：Q88 我们在powerplan的时候，知道金属最小线宽要，要怎么设置合

### 16. 微信公众号「数字后端物理设计知识库」《干了这么多年后端，RedHawk Power EM 报告你真的看懂了吗？》

- **分类**：电源规划与 IR/EM
- **标签（关键词）**：`orientation` `EM` `RedHawk` `电源规划` `IR drop`
- **摘要**：微信公众号资料，主题为「微信公众号「数字后端物理设计知识库」《干了这么多年后端，RedHawk Power EM 报告你真的看懂了吗？》」。原始汇总标注要点：via EM 总限值=单颗×孔数、温度降额、修复方向。在问答汇总中被 1 个问题引用（Q88）。
- **关键要点**：
  - via EM 总限值=单颗×孔数
  - 温度降额
  - 修复方向
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzI3MTU4MDk1OQ==&mid=2247484082&idx=1&sn=bd429b7d7b89d070aa852c5dfbb1a625&chksm=ea51b0d178a5cac614001194357d52fa6a352c4e31af19c249de9492c45aacf1e2ad68de555c#rd
- **引用问题**（引用 1 次，1 个问题）：Q88 我们在powerplan的时候，知道金属最小线宽要，要怎么设置合

### 17. 教程《PG Strap/Stripe 的创建详解》

- **分类**：电源规划与 IR/EM
- **标签（关键词）**：`die/core 边界` `脚本` `电源规划` `IR drop`
- **摘要**：技术博客/社区资料，主题为「教程《PG Strap/Stripe 的创建详解》」。原始汇总标注要点：GUI 勾选项 + 生成脚本 + offset 相对 core 边界的 Q&A。在问答汇总中被 1 个问题引用（Q89）。
- **关键要点**：
  - GUI 勾选项 + 生成脚本 + offset 相对 core 边界的 Q&A
- **原文链接**：https://m.10100.com/article/23086848
- **引用问题**（引用 1 次，1 个问题）：Q89 powerplan打powerstripe的脚本模板，要从cor
