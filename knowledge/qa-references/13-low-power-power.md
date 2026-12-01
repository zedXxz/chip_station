# 13-low-power-power · 低功耗与功耗分析

> 分类说明：UPF、isolation/level shifter、PG liberty、leakage/internal power、PTPX。条目数 15。
> 摘要与要点来自《芯片后端问答参考来源汇总》的标题标注与引用问题上下文，未重新抓取原文；标 ⚠ 的条目引用前须实测。

### 1. Cadence Conformal Low Power Datasheet

- **分类**：低功耗与功耗分析
- **标签（关键词）**：`低功耗`
- **摘要**：官方文档/产品页资料，主题为「Cadence Conformal Low Power Datasheet」。在问答汇总中被 1 个问题引用（Q107）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.cadence.com/en_US/home/resources/datasheets/encounter-conformal-low-power-ds.html
- **引用问题**（引用 1 次，1 个问题）：Q107 @芯站 帮我整理一下多电源域设计中常用门电路的名称和等效简易电路
- **可信度**：官方

### 2. Cadence, Functional Verification of Low-Power Designs with IEEE 1801 UPF

- **分类**：低功耗与功耗分析
- **标签（关键词）**：`UPF` `低功耗`
- **摘要**：官方文档/产品页资料，主题为「Cadence, Functional Verification of Low-Power Designs with IEEE 1801 UPF」。在问答汇总中被 1 个问题引用（Q107）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://login.cadence.com/content/dam/cadence-www/global/en_US/documents/tools/system-design-verification/low-power-wp.pdf
- **引用问题**（引用 1 次，1 个问题）：Q107 @芯站 帮我整理一下多电源域设计中常用门电路的名称和等效简易电路
- **可信度**：官方

### 3. IEEE Std 1801-2018, IEEE Standard for Design and Verification of Low-Power Integrated Circuits (UPF

- **分类**：低功耗与功耗分析
- **标签（关键词）**：`UPF` `低功耗`
- **摘要**：官方文档/产品页资料，主题为「IEEE Std 1801-2018, IEEE Standard for Design and Verification of Low-Power Integrated Circuits (UPF」。在问答汇总中被 1 个问题引用（Q107）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://standards.ieee.org/ieee/1801/6275/
- **引用问题**（引用 1 次，1 个问题）：Q107 @芯站 帮我整理一下多电源域设计中常用门电路的名称和等效简易电路
- **可信度**：官方

### 4. Liberty PG 建模与 power-aware 验证要求

- **分类**：低功耗与功耗分析
- **标签（关键词）**：`Liberty` `低功耗`
- **摘要**：技术博客/社区资料，主题为「Liberty PG 建模与 power-aware 验证要求」。原始汇总标注要点：SemiEngineering。在问答汇总中被 1 个问题引用（Q7）。
- **关键要点**：
  - SemiEngineering
- **原文链接**：https://semiengineering.com/libraries-standardization-and-requirements-for-power-aware-dynamic-simulation/
- **引用问题**（引用 1 次，1 个问题）：Q7 帮我primetime里面的db需要有pg的还是无pg，综合出来

### 5. Liberty 功耗信息全览：leakage vs internal power 的区分、温度敏感性

- **分类**：低功耗与功耗分析
- **标签（关键词）**：`leakage` `internal power` `Liberty` `低功耗`
- **摘要**：技术博客/社区资料，主题为「Liberty 功耗信息全览：leakage vs internal power 的区分、温度敏感性」。在问答汇总中被 1 个问题引用（Q35）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://chipverify.com/rtl-synthesis/power-information-in-liberty-files
- **引用问题**（引用 1 次，1 个问题）：Q35 静态功耗是看liberty文件里的cell_leakage_po

### 6. Liberty 里 leakage 变量的定义与 fallback 链

- **分类**：低功耗与功耗分析
- **标签（关键词）**：`leakage` `Liberty` `低功耗`
- **摘要**：技术博客资料，主题为「Liberty 里 leakage 变量的定义与 fallback 链」。原始汇总标注要点：lelin：静态功耗计算及工艺库说明。在问答汇总中被 1 个问题引用（Q35）。
- **关键要点**：
  - lelin：静态功耗计算及工艺库说明
- **原文链接**：https://devpress.csdn.net/v1/article/detail/120666235
- **引用问题**（引用 1 次，1 个问题）：Q35 静态功耗是看liberty文件里的cell_leakage_po

### 7. Nangate 库解析：leakage 与 internal_power 分层、internal_power 不含负载功耗

- **分类**：低功耗与功耗分析
- **标签（关键词）**：`leakage` `internal power` `低功耗`
- **摘要**：技术博客/社区资料，主题为「Nangate 库解析：leakage 与 internal_power 分层、internal_power 不含负载功耗」。在问答汇总中被 1 个问题引用（Q35）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://kwkr.cn/news/535826
- **引用问题**（引用 1 次，1 个问题）：Q35 静态功耗是看liberty文件里的cell_leakage_po

### 8. PT-048 错误相关说明

- **分类**：低功耗与功耗分析
- **标签（关键词）**：`PT-048` `签核` `低功耗`
- **摘要**：CSDN 文库问答资料，主题为「PT-048 错误相关说明」。原始汇总标注要点：找不到 pg_pin。在问答汇总中被 1 个问题引用（Q7）。
- **关键要点**：
  - 找不到 pg_pin
- **原文链接**：https://wenku.csdn.net/answer/9ywdzerstw61
- **引用问题**（引用 1 次，1 个问题）：Q7 帮我primetime里面的db需要有pg的还是无pg，综合出来

### 9. Power Compiler NLPM 模型：状态无关 vs 状态相关漏电、优先使用状态相关数据的规则

- **分类**：低功耗与功耗分析
- **标签（关键词）**：`NLPM` `低功耗`
- **摘要**：技术博客资料，主题为「Power Compiler NLPM 模型：状态无关 vs 状态相关漏电、优先使用状态相关数据的规则」。原始汇总标注要点：含 AND2 实例。在问答汇总中被 1 个问题引用（Q35）。
- **关键要点**：
  - 含 AND2 实例
- **原文链接**：https://blog.csdn.net/mmm90/article/details/152645283
- **引用问题**（引用 1 次，1 个问题）：Q35 静态功耗是看liberty文件里的cell_leakage_po

### 10. Power Intent UPF 术语条目

- **分类**：低功耗与功耗分析
- **标签（关键词）**：`UPF` `低功耗`
- **摘要**：技术博客/社区资料，主题为「Power Intent UPF 术语条目」。在问答汇总中被 1 个问题引用（Q107）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://chipfoundryservices.com/glossary.php?term=power-intent-upf-2
- **引用问题**（引用 1 次，1 个问题）：Q107 @芯站 帮我整理一下多电源域设计中常用门电路的名称和等效简易电路

### 11. PrimeTime PX 功耗分析介绍

- **分类**：低功耗与功耗分析
- **标签（关键词）**：`PTPX` `签核` `PrimeTime` `低功耗`
- **摘要**：高校/竞赛/标准课程资料，主题为「PrimeTime PX 功耗分析介绍」。原始汇总标注要点：ASIC Notes。在问答汇总中被 1 个问题引用（Q7）。
- **关键要点**：
  - ASIC Notes
- **原文链接**：http://asicwhale.github.io/2018/05/08/201805-2018-05-08-ptpx-introduction/
- **引用问题**（引用 1 次，1 个问题）：Q7 帮我primetime里面的db需要有pg的还是无pg，综合出来

### 12. Synopsys Multivoltage Flow User Guide

- **分类**：低功耗与功耗分析
- **标签（关键词）**：`低功耗`
- **摘要**：技术博客/社区资料，主题为「Synopsys Multivoltage Flow User Guide」。在问答汇总中被 1 个问题引用（Q7）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://picture.iczhiku.com/resource/eetop/SHKeEGKyZdaUiMbn.pdf
- **引用问题**（引用 1 次，1 个问题）：Q7 帮我primetime里面的db需要有pg的还是无pg，综合出来

### 13. UPF Isolation/Level Shifter 指南

- **分类**：低功耗与功耗分析
- **标签（关键词）**：`UPF` `低功耗`
- **摘要**：社区手册（pdVerse）资料，主题为「UPF Isolation/Level Shifter 指南」。在问答汇总中被 1 个问题引用（Q58）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://pdverse.net/prepsprint/low-power/upf-isolation-level-shifter-guide
- **引用问题**（引用 1 次，1 个问题）：Q58 帮我查找mtcmos/iso/levelshift的gds

### 14. 后端设计 PG liberty 的作用和增量式生成

- **分类**：低功耗与功耗分析
- **标签（关键词）**：`PG liberty` `Liberty` `低功耗`
- **摘要**：技术博客/社区资料，主题为「后端设计 PG liberty 的作用和增量式生成」。在问答汇总中被 1 个问题引用（Q7）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.21ic.com/a/1000097.html
- **引用问题**（引用 1 次，1 个问题）：Q7 帮我primetime里面的db需要有pg的还是无pg，综合出来

### 15. 状态相关 leakage_power 组示例与多 corner 功耗分析流程

- **分类**：低功耗与功耗分析
- **标签（关键词）**：`leakage` `MMMC` `低功耗`
- **摘要**：技术博客/社区资料，主题为「状态相关 leakage_power 组示例与多 corner 功耗分析流程」。在问答汇总中被 1 个问题引用（Q35）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://mail.chipverify.com/rtl-synthesis/low-power-techniques
- **引用问题**（引用 1 次，1 个问题）：Q35 静态功耗是看liberty文件里的cell_leakage_po
