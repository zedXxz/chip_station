# 11-extraction-signoff · 寄生提取与签核衔接

> 分类说明：extractRC/QRC tech、layer map、SPEF、rc 提取、SDF、后仿/GLS、PT/Tempus 签核 correlation。条目数 20。
> 摘要与要点来自《芯片后端问答参考来源汇总》的标题标注与引用问题上下文，未重新抓取原文；标 ⚠ 的条目引用前须实测。

### 1. GLS 在芯片流程中的定位与检查重点

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`GLS` `后仿/GLS` `寄生提取` `签核`
- **摘要**：技术博客/社区资料，主题为「GLS 在芯片流程中的定位与检查重点」。在问答汇总中被 2 个问题引用（Q25、Q26）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://chipverify.com/verification/verification-in-chip-design-flow
- **引用问题**（引用 2 次，2 个问题）：Q25 数字电路中SDF是什么文件，哪个工具写出来的？哪些flow会使用；Q26 后仿是什么流程？用什么工具

### 2. QRC layer map 错误排查与 techgen / 自动生成 layermap.log 的方法

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`layer map` `QRC` `日志解读` `寄生提取` `签核`
- **摘要**：技术博客/社区资料，主题为「QRC layer map 错误排查与 techgen / 自动生成 layermap.log 的方法」。在问答汇总中被 2 个问题引用（Q37、Q38）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://code84.com/797051.html
- **引用问题**（引用 2 次，2 个问题）：Q37 Error (NREX-94) there are 9 rout；Q38 Innovus没有读layer map文件

### 3. SDF 反标机制详解

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`SDF` `寄生提取` `签核`
- **摘要**：技术博客/社区资料，主题为「SDF 反标机制详解」。在问答汇总中被 2 个问题引用（Q25、Q26）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://vlsitrainers.com/gls-sdf-back-annotation/
- **引用问题**（引用 2 次，2 个问题）：Q25 数字电路中SDF是什么文件，哪个工具写出来的？哪些flow会使用；Q26 后仿是什么流程？用什么工具

### 4. SPEF 抽取层映射排查总览

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`setExtractMode` `SPEF` `寄生提取` `签核`
- **摘要**：CSDN 文库问答资料，主题为「SPEF 抽取层映射排查总览」。原始汇总标注要点：techgen / setExtractMode 配置。在问答汇总中被 2 个问题引用（Q37、Q38）。
- **关键要点**：
  - techgen / setExtractMode 配置
- **原文链接**：https://wenku.csdn.net/answer/68e2h12eiuok
- **引用问题**（引用 2 次，2 个问题）：Q37 Error (NREX-94) there are 9 rout；Q38 Innovus没有读layer map文件

### 5. postRoute 抽取与 timing 对比的常规流程

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`setDelayCalMode` `timeDesign` `寄生提取` `签核`
- **摘要**：技术博客资料，主题为「postRoute 抽取与 timing 对比的常规流程」。原始汇总标注要点：setDelayCalMode -SIAware false + timeDesign -postRoute。在问答汇总中被 2 个问题引用（Q9、Q39）。
- **关键要点**：
  - setDelayCalMode -SIAware false + timeDesign -postRoute
- **原文链接**：https://blog.csdn.net/matthew8749/article/details/162788968
- **引用问题**（引用 2 次，2 个问题）：Q9 检查上面命令是不是innovus的；Q39 routeDesign时跳过RC环节，怎么设置

### 6. DeepChip / ESNUG 431《5 Ways Users Can Mess Up Their Calibre-xRC Parasitic Extraction》

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`LVS` `寄生提取` `Calibre` `签核`
- **摘要**：技术博客/社区资料，主题为「DeepChip / ESNUG 431《5 Ways Users Can Mess Up Their Calibre-xRC Parasitic Extraction》」。原始汇总标注要点：原厂支持工程师总结，第 3 条“LVS 未 clean 就提寄生”、。在问答汇总中被 1 个问题引用（Q68）。
- **关键要点**：
  - 原厂支持工程师总结，第 3 条“LVS 未 clean 就提寄生”
- **原文链接**：https://mail.deepchip.com/items/0431-03.html
- **引用问题**（引用 1 次，1 个问题）：Q68 lvs不过对后仿真影响大吗

### 7. IEEE 1497 标准原文

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`SDF` `寄生提取` `签核`
- **摘要**：官方文档/产品页资料，主题为「IEEE 1497 标准原文」。原始汇总标注要点：SDF 3.0。在问答汇总中被 1 个问题引用（Q25）。
- **关键要点**：
  - SDF 3.0
- **原文链接**：https://www.eda-stds.org/sdf/sdf_3.0.pdf
- **引用问题**（引用 1 次，1 个问题）：Q25 数字电路中SDF是什么文件，哪个工具写出来的？哪些flow会使用
- **可信度**：官方

### 8. LayoutForge《Parasitic Extraction》

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`LVS` `PEX` `寄生提取` `签核`
- **摘要**：技术博客/社区资料，主题为「LayoutForge《Parasitic Extraction》」。原始汇总标注要点：提取流程第一步即“准备 LVS clean 的版图与 PEX rule file”。在问答汇总中被 1 个问题引用（Q68）。
- **关键要点**：
  - 提取流程第一步即“准备 LVS clean 的版图与 PEX rule file”
- **原文链接**：https://layoutforge.cn/post/14
- **引用问题**（引用 1 次，1 个问题）：Q68 lvs不过对后仿真影响大吗

### 9. PEX 提取命令 calibre -hier -64 -hyper -turbo -spice 逐项解读

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`PEX` `Calibre` `寄生提取` `签核`
- **摘要**：CSDN 文库问答资料，主题为「PEX 提取命令 calibre -hier -64 -hyper -turbo -spice 逐项解读」。在问答汇总中被 1 个问题引用（Q42）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://wenku.csdn.net/answer/7ixerg26z1
- **引用问题**（引用 1 次，1 个问题）：Q42 calibre 命令有哪些选项

### 10. RC 提取流程

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`extractRC` `rcOut` `spefIn` `SPEF` `寄生提取` `Innovus` `签核`
- **摘要**：技术博客资料，主题为「RC 提取流程」。原始汇总标注要点：INNOVUS：extractRC 建立寄生数据 → rcOut -spef 输出 → spefIn 反标的完整链路，对应“parasitics 数据库在 extractRC 时建”的说法。在问答汇总中被 1 个问题引用（Q41）。
- **关键要点**：
  - INNOVUS：extractRC 建立寄生数据 → rcOut -spef 输出 → spefIn 反标的完整链路，对应“parasitics 数据库在 extractRC 时建”的说法
- **原文链接**：https://blog.csdn.net/qq_44347276/article/details/132605588
- **引用问题**（引用 1 次，1 个问题）：Q41 你的标注的参考文献是不是丢失了？

### 11. SDF 格式详解与 STA 写出流程

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`SDF` `STA` `寄生提取` `签核`
- **摘要**：技术博客/社区资料，主题为「SDF 格式详解与 STA 写出流程」。在问答汇总中被 1 个问题引用（Q25）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://vlsi.pro/timing/standard-delay-format-sdf-file
- **引用问题**（引用 1 次，1 个问题）：Q25 数字电路中SDF是什么文件，哪个工具写出来的？哪些flow会使用

### 12. Siemens Calibre xRC 官方 FAQ

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`DRC` `LVS` `寄生提取` `Calibre` `签核`
- **摘要**：官方文档/产品页资料，主题为「Siemens Calibre xRC 官方 FAQ」。原始汇总标注要点：明确写出 prerequisite：layout must be DRC & LVS clean，需 foundry-qualified extraction/LVS rules。在问答汇总中被 1 个问题引用（Q68）。
- **关键要点**：
  - 明确写出 prerequisite：layout must be DRC & LVS clean，需 foundry-qualified extraction/LVS rules
- **原文链接**：https://www.siemens.com/en-gb/products/ic/calibre-design/circuit-verification/xrc/
- **引用问题**（引用 1 次，1 个问题）：Q68 lvs不过对后仿真影响大吗
- **可信度**：官方

### 13. Synopsys VCS 官方产品页

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`寄生提取` `签核`
- **摘要**：官方文档/产品页资料，主题为「Synopsys VCS 官方产品页」。在问答汇总中被 1 个问题引用（Q48）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.synopsys.com/verification/simulation/vcs.html
- **引用问题**（引用 1 次，1 个问题）：Q48 vcs是什么
- **可信度**：官方

### 14. Tempus 签核衔接与 ECO 握手 —— DeepChip DAC'19 用户证言

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`ECO` `签核` `Tempus` `寄生提取`
- **摘要**：技术博客/社区资料，主题为「Tempus 签核衔接与 ECO 握手 —— DeepChip DAC'19 用户证言」。在问答汇总中被 1 个问题引用（Q91）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://deepchip.com/items/dac19-08b.html
- **引用问题**（引用 1 次，1 个问题）：Q91 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 15. pdVerse — Innovus Extraction and Signoff Correlation

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`MMMC` `Innovus` `寄生提取` `签核`
- **摘要**：社区手册（pdVerse）资料，主题为「pdVerse — Innovus Extraction and Signoff Correlation」。原始汇总标注要点：-expandedViews 语义、总表 TNS 非逐 view 求和。在问答汇总中被 1 个问题引用（Q20）。
- **关键要点**：
  - -expandedViews 语义
  - 总表 TNS 非逐 view 求和
- **原文链接**：https://pdverse.net/innovus/chapter-14
- **引用问题**（引用 1 次，1 个问题）：Q20 帮我检索一下 Innovus 中 setup/hold

### 16. pdverse, Correlating pre-CTS timing with signoff PrimeTime

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`CTS` `derate` `签核` `PrimeTime` `寄生提取`
- **摘要**：社区手册（pdVerse）资料，主题为「pdverse, Correlating pre-CTS timing with signoff PrimeTime」。原始汇总标注要点：社区经验，四个 gap：约束/提取/derate/uncertainty 预算。在问答汇总中被 1 个问题引用（Q4）。
- **关键要点**：
  - 社区经验，四个 gap：约束/提取/derate/uncertainty 预算
- **原文链接**：https://pdverse.net/prepsprint/pnr/correlating-pre-cts-virtual-timing-with-primetime
- **引用问题**（引用 1 次，1 个问题）：Q4 sdc里面的约束相对严格，pt里面时序约束宽松，实际要求按照pt
- **可信度**：社区经验，非官方

### 17. setExtractRCMode 与 extractRC 各 effort level 对应的引擎

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`setExtractRCMode` `extractRC` `QRC` `寄生提取` `签核`
- **摘要**：文档镜像（第三方）资料，主题为「setExtractRCMode 与 extractRC 各 effort level 对应的引擎」。原始汇总标注要点：TQRC/IQRC/Standalone Quantus。在问答汇总中被 1 个问题引用（Q40）。
- **关键要点**：
  - TQRC/IQRC/Standalone Quantus
- **原文链接**：http://www.gitmemories.com/bojackchen/digital-flow
- **引用问题**（引用 1 次，1 个问题）：Q40 那些命令里会用到qrctechfile

### 18. 《芯片后仿实战指南：SDF反标、门级仿真与 PVT corner 验证》

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`PVT` `后仿/GLS` `MMMC` `寄生提取` `签核`
- **摘要**：技术博客资料，主题为「《芯片后仿实战指南：SDF反标、门级仿真与 PVT corner 验证》」。在问答汇总中被 1 个问题引用（Q48）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/weixin_29172963/article/details/165083917
- **引用问题**（引用 1 次，1 个问题）：Q48 vcs是什么

### 19. 《读懂 SPICE PEX 文件：反相器寄生参数分析与后仿排查实战》

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`PEX` `LVS` `后仿/GLS` `寄生提取` `签核`
- **摘要**：技术博客/社区资料，主题为「《读懂 SPICE PEX 文件：反相器寄生参数分析与后仿排查实战》」。原始汇总标注要点：社区实践经验：LVS 中一个 source/drain 接错的管子，PEX 后寄生挂到相邻节点，后仿能跑但延迟偏 30%+；属社区案例，非官方文档，可作风险佐证）。在问答汇总中被 1 个问题引用（Q68）。
- **关键要点**：
  - 社区实践经验：LVS 中一个 source/drain 接错的管子，PEX 后寄生挂到相邻节点，后仿能跑但延迟偏 30%+
  - 属社区案例，非官方文档，可作风险佐证）
- **原文链接**：http://www.lpqz.cn/news/195309
- **引用问题**（引用 1 次，1 个问题）：Q68 lvs不过对后仿真影响大吗

### 20. 易百纳《芯片后仿（一）》

- **分类**：寄生提取与签核衔接
- **标签（关键词）**：`后仿/GLS` `寄生提取` `签核`
- **摘要**：技术博客/社区资料，主题为「易百纳《芯片后仿（一）》」。在问答汇总中被 1 个问题引用（Q48）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.ebaina.com/articles/140000013528
- **引用问题**（引用 1 次，1 个问题）：Q48 vcs是什么
