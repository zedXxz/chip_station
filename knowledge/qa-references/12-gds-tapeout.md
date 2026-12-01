# 12-gds-tapeout · GDS Out 与 Tapeout

> 分类说明：streamOut/merge、GDS/OASIS、tapeout checklist、chip finishing、Skipper/KLayout。条目数 15。
> 摘要与要点来自《芯片后端问答参考来源汇总》的标题标注与引用问题上下文，未重新抓取原文；标 ⚠ 的条目引用前须实测。

### 1. Innovus streamOut 命令参考

- **分类**：GDS Out 与 Tapeout
- **标签（关键词）**：`streamOut` `Innovus` `GDS` `tapeout`
- **摘要**：官方文档/产品页资料，主题为「Innovus streamOut 命令参考」。原始汇总标注要点：Cadence Support，检索 "streamOut mapFile"。在问答汇总中被 11 个问题引用（Q59、Q60、Q66、Q72、Q73、Q74、Q76、Q77、Q78、Q83、Q90）。
- **关键要点**：
  - Cadence Support，检索 "streamOut mapFile"
- **原文链接**：https://support.cadence.com
  - 镜像：https://support.cadence.com/
- **引用问题**（引用 11 次，11 个问题）：Q59 cdl是什么；Q60 网表怎么生成cdl？；Q66 lef怎么转换成gds？；Q72 globalNetConnect怎么用；Q73 impdb 1259怎么办；Q74 globalnetconnect需要basename这个怎么抓；Q76 继续；Q77 请在 common ui 中编写一个脚本：根据传入的路径名匹配不；Q78 用leagcy ui写一个对比；Q83 写一个commonui 脚本，抓取长线；Q90 def里面没有fdcap，可能是什么原因
- **可信度**：官方

### 2. Innovus Final implementation handoff

- **分类**：GDS Out 与 Tapeout
- **标签（关键词）**：`Innovus` `GDS` `tapeout`
- **摘要**：社区手册（pdVerse）资料，主题为「Innovus Final implementation handoff」。在问答汇总中被 3 个问题引用（Q19、Q45、Q46）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://pdverse.net/pnr-cheat-sheets/innovus-stage-16
- **引用问题**（引用 3 次，3 个问题）：Q19 legacy ui下，各个步骤需要吐出的报告以及指令；Q45 顶层网表和BLOCK之间的网表不连接起来；Q46 顶层的网表里面不包含里面的BLOCK的网表，这个需要怎么接起来

### 3. Skipper IP merge 与版图裁剪功能

- **分类**：GDS Out 与 Tapeout
- **标签（关键词）**：`IP` `Skipper` `GDS` `tapeout`
- **摘要**：官方文档/产品页资料，主题为「Skipper IP merge 与版图裁剪功能」。在问答汇总中被 2 个问题引用（Q62、Q65）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.synopsys.com
- **引用问题**（引用 2 次，2 个问题）：Q62 我要跟领导解释一下，BLOCK电路变动gds有变动的情况下，不能；Q65 drc怎么盖住BLOCK
- **可信度**：官方

### 4. VLSI Shuttle《Tapeout Execution Process》

- **分类**：GDS Out 与 Tapeout
- **标签（关键词）**：`GDS` `netlist` `tapeout`
- **摘要**：技术博客/社区资料，主题为「VLSI Shuttle《Tapeout Execution Process》」。原始汇总标注要点：netlist handoff→GDS acceptance，失败点。在问答汇总中被 2 个问题引用（Q95、Q101）。
- **关键要点**：
  - netlist handoff→GDS acceptance，失败点
- **原文链接**：https://www.vlsishuttle.com/en/tapeout-process
- **引用问题**（引用 2 次，2 个问题）：Q95 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q101 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 5. CSDN streamOut 消失排查

- **分类**：GDS Out 与 Tapeout
- **标签（关键词）**：`streamOut` `GDS` `tapeout`
- **摘要**：技术博客资料，主题为「CSDN streamOut 消失排查」。在问答汇总中被 1 个问题引用（Q58）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/weixin_33681778/article/details/94081002
- **引用问题**（引用 1 次，1 个问题）：Q58 帮我查找mtcmos/iso/levelshift的gds

### 6. Cadence Community

- **分类**：GDS Out 与 Tapeout
- **标签（关键词）**：`streamOut` `GDS` `tapeout`
- **摘要**：官方社区（Cadence Community）资料，主题为「Cadence Community」。原始汇总标注要点：无 std cell GDS 时 streamOut 行为。在问答汇总中被 1 个问题引用（Q58）。
- **关键要点**：
  - 无 std cell GDS 时 streamOut 行为
- **原文链接**：https://community.cadence.com/cadence_technology_forums/f/digital-implementation/34685/
- **引用问题**（引用 1 次，1 个问题）：Q58 帮我查找mtcmos/iso/levelshift的gds
- **可信度**：官方

### 7. Cornell ECE6745 Lab 7

- **分类**：GDS Out 与 Tapeout
- **标签（关键词）**：`streamOut` `GDS` `tapeout`
- **摘要**：高校/竞赛/标准课程资料，主题为「Cornell ECE6745 Lab 7」。原始汇总标注要点：streamOut -merge 示例。在问答汇总中被 1 个问题引用（Q58）。
- **关键要点**：
  - streamOut -merge 示例
- **原文链接**：https://cornell-ece6745.github.io/ece6745-mkdocs/ece6745-lab7
- **引用问题**（引用 1 次，1 个问题）：Q58 帮我查找mtcmos/iso/levelshift的gds

### 8. EcrioniX, Physical Design Signoff — IR Drop, EM & Tapeout

- **分类**：GDS Out 与 Tapeout
- **标签（关键词）**：`antenna` `EM` `GDS` `tapeout`
- **摘要**：技术博客/社区资料，主题为「EcrioniX, Physical Design Signoff — IR Drop, EM & Tapeout」。原始汇总标注要点：天线比定义、28nm 限值示例、jumper/diode 两种修复。在问答汇总中被 1 个问题引用（Q112）。
- **关键要点**：
  - 天线比定义
  - 28nm 限值示例
  - jumper/diode 两种修复
- **原文链接**：https://ecrionix.org/physical-design/day-20-enhanced
- **引用问题**（引用 1 次，1 个问题）：Q112 @芯站 后端中，如何避免天线效应

### 9. KLayout LEF/DEF Reader 说明

- **分类**：GDS Out 与 Tapeout
- **标签（关键词）**：`LEF` `DEF` `layer map` `KLayout` `GDS` `tapeout`
- **摘要**：技术博客/社区资料，主题为「KLayout LEF/DEF Reader 说明」。原始汇总标注要点：layer map 配置、纯 LEF 输入。在问答汇总中被 1 个问题引用（Q66）。
- **关键要点**：
  - layer map 配置
  - 纯 LEF 输入
- **原文链接**：https://www.klayout.de/doc/manual/lef_def.html
- **引用问题**（引用 1 次，1 个问题）：Q66 lef怎么转换成gds？

### 10. Semirai《什麼是 Tape-out》

- **分类**：GDS Out 与 Tapeout
- **标签（关键词）**：`GDS` `tapeout`
- **摘要**：技术博客/社区资料，主题为「Semirai《什麼是 Tape-out》」。在问答汇总中被 1 个问题引用（Q95）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://semirai.com/tw/glossary/tape-out
- **引用问题**（引用 1 次，1 个问题）：Q95 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 11. Stream-out 检查清单

- **分类**：GDS Out 与 Tapeout
- **标签（关键词）**：`GDS` `tapeout`
- **摘要**：社区手册（pdVerse）资料，主题为「Stream-out 检查清单」。在问答汇总中被 1 个问题引用（Q58）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://pdverse.net/prepsprint/pnr/gds-oasis-streamout
- **引用问题**（引用 1 次，1 个问题）：Q58 帮我查找mtcmos/iso/levelshift的gds

### 12. VLSIShuttle Tapeout Checklist

- **分类**：GDS Out 与 Tapeout
- **标签（关键词）**：`GDS` `tapeout`
- **摘要**：技术博客/社区资料，主题为「VLSIShuttle Tapeout Checklist」。在问答汇总中被 1 个问题引用（Q58）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.vlsishuttle.com/en/mpw/tapeout-checklist
- **引用问题**（引用 1 次，1 个问题）：Q58 帮我查找mtcmos/iso/levelshift的gds

### 13. pdVerse《Chip Finishing and Signoff Handoff》

- **分类**：GDS Out 与 Tapeout
- **标签（关键词）**：`defOut` `streamOut` `签核` `GDS` `tapeout`
- **摘要**：社区手册（pdVerse）资料，主题为「pdVerse《Chip Finishing and Signoff Handoff》」。原始汇总标注要点：defOut 无 signoff fill 选项，fill 走 streamOut -signoff_fill。在问答汇总中被 1 个问题引用（Q87）。
- **关键要点**：
  - defOut 无 signoff fill 选项，fill 走 streamOut -signoff_fill
- **原文链接**：https://pdverse.net/guides/innovus-pnr-mentor-guide/08-chip-finishing-signoff-handoff/index.html
- **引用问题**（引用 1 次，1 个问题）：Q87 def里面没有fdcap，可能是什么原因

### 14. pdVerse《Chip finishing and post-fill qualification》

- **分类**：GDS Out 与 Tapeout
- **标签（关键词）**：`deleteFiller` `addDeCap` `checkFiller` `decap` `legacy UI` `GDS` `tapeout`
- **摘要**：社区手册（pdVerse）资料，主题为「pdVerse《Chip finishing and post-fill qualification》」。原始汇总标注要点：legacy 命令核对：deleteFiller 默认连带、addDeCap、checkFiller。在问答汇总中被 1 个问题引用（Q87）。
- **关键要点**：
  - legacy 命令核对：deleteFiller 默认连带
  - addDeCap
  - checkFiller
- **原文链接**：https://pdverse.net/pnr-cheat-sheets/innovus-stage-13
- **引用问题**（引用 1 次，1 个问题）：Q87 def里面没有fdcap，可能是什么原因

### 15. 从RTL到流片：GDS 和 OASIS 文件实践

- **分类**：GDS Out 与 Tapeout
- **标签（关键词）**：`GDS` `OASIS` `tapeout`
- **摘要**：技术博客/社区资料，主题为「从RTL到流片：GDS 和 OASIS 文件实践」。在问答汇总中被 1 个问题引用（Q99）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：http://www.hqwc.cn/a/2613489.html
- **引用问题**（引用 1 次，1 个问题）：Q99 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流
