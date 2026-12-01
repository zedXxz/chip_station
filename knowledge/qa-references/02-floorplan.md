# 02-floorplan · Floorplan 规划

> 分类说明：macro 摆放与 halo、异形/多边形 floorplan、die/core 坐标、IO pin 摆放、orientation 方向、physical-only cell、模块切分。条目数 19。
> 摘要与要点来自《芯片后端问答参考来源汇总》的标题标注与引用问题上下文，未重新抓取原文；标 ⚠ 的条目引用前须实测。

### 1. Macro 摆放/halo 经验 —— Yodalee's Note《INNOVUS Floorplan》

- **分类**：Floorplan 规划
- **标签（关键词）**：`halo` `floorplan` `placement` `Innovus`
- **摘要**：技术博客/社区资料，主题为「Macro 摆放/halo 经验 —— Yodalee's Note《INNOVUS Floorplan》」。在问答汇总中被 6 个问题引用（Q18、Q91、Q92、Q96、Q103、Q104）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://yodalee.me/2026/06/aprfloorplan/
- **引用问题**（引用 6 次，6 个问题）：Q18 讲一下preplace步骤需要进行的工作；Q91 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q92 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q96 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q103 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流；Q104 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 2. Innovus 提取 floorplan / core boundary 坐标

- **分类**：Floorplan 规划
- **标签（关键词）**：`die/core 边界` `floorplan` `Innovus`
- **摘要**：技术博客/社区资料，主题为「Innovus 提取 floorplan / core boundary 坐标」。在问答汇总中被 2 个问题引用（Q15、Q22）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.imspm.com/index.php/dev/741769.html
- **引用问题**（引用 2 次，2 个问题）：Q15 抓Pad中心点和io中心点距离；Q22 innovus 的如何做异形的fp

### 3. AI社区《Innovus FloorPlan 篇》

- **分类**：Floorplan 规划
- **标签（关键词）**：`halo` `macro` `placement` `Innovus` `floorplan`
- **摘要**：技术博客/社区资料，主题为「AI社区《Innovus FloorPlan 篇》」。原始汇总标注要点：macro 摆 periphery、halo、通道预留。在问答汇总中被 1 个问题引用（Q44）。
- **关键要点**：
  - macro 摆 periphery
  - halo
  - 通道预留
- **原文链接**：https://2048ai.net/68231d0ca5baf817cf4b22fe.html
- **引用问题**（引用 1 次，1 个问题）：Q44 lef多切了一部分，这部分能不能放在core2die区域里面？

### 4. Cadence Community《External Macro Placement and Constraining》

- **分类**：Floorplan 规划
- **标签（关键词）**：`macro` `floorplan`
- **摘要**：官方社区（Cadence Community）资料，主题为「Cadence Community《External Macro Placement and Constraining》」。原始汇总标注要点：macro 与顶层衔接场景。在问答汇总中被 1 个问题引用（Q44）。
- **关键要点**：
  - macro 与顶层衔接场景
- **原文链接**：https://community.cadence.com/cadence_technology_forums/f/digital-implementation/48214/external-macro-placement-and-constraining
- **引用问题**（引用 1 次，1 个问题）：Q44 lef多切了一部分，这部分能不能放在core2die区域里面？
- **可信度**：官方

### 5. Coriolis DEF DIEAREA

- **分类**：Floorplan 规划
- **标签（关键词）**：`DEF` `die/core 边界` `floorplan`
- **摘要**：技术博客/社区资料，主题为「Coriolis DEF DIEAREA」。在问答汇总中被 1 个问题引用（Q86）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：http://coriolis.lip6.fr/doc/lefdef/defapi/ch6DEFwriter.html
- **引用问题**（引用 1 次，1 个问题）：Q86 lef形状不规则的情况下，应该怎么抽取lef？或者BLOCK放在

### 6. E shaped floorplan

- **分类**：Floorplan 规划
- **标签（关键词）**：`异形 floorplan` `floorplan`
- **摘要**：官方社区（Cadence Community）资料，主题为「E shaped floorplan」。原始汇总标注要点：IO cell 导致切不了的官方确认。在问答汇总中被 1 个问题引用（Q22）。
- **关键要点**：
  - IO cell 导致切不了的官方确认
- **原文链接**：https://community.cadence.com/cadence_technology_forums/f/digital-implementation/21833/e-shaped-floorplan
- **引用问题**（引用 1 次，1 个问题）：Q22 innovus 的如何做异形的fp
- **可信度**：官方

### 7. Innovus learning notes

- **分类**：Floorplan 规划
- **标签（关键词）**：`orientation` `placement` `Innovus` `floorplan`
- **摘要**：高校/竞赛/标准课程资料，主题为「Innovus learning notes」。原始汇总标注要点：sram 摆放方向与旋转限制。在问答汇总中被 1 个问题引用（Q114）。
- **关键要点**：
  - sram 摆放方向与旋转限制
- **原文链接**：https://bwoah-kimi.github.io/Tape-out_learning_notes/4_innovus_backend_workflow/
- **引用问题**（引用 1 次，1 个问题）：Q114 @芯站 Innovus中placeInstance 和addin

### 8. Innovus实战：Macro摆放与电源规划- CSDN

- **分类**：Floorplan 规划
- **标签（关键词）**：`reportWireLength` `placement` `Innovus` `floorplan`
- **摘要**：技术博客资料，主题为「Innovus实战：Macro摆放与电源规划- CSDN」。原始汇总标注要点：含 reportWireLength 用法。在问答汇总中被 1 个问题引用（Q84）。
- **关键要点**：
  - 含 reportWireLength 用法
- **原文链接**：https://blog.csdn.net/weixin_30457465/article/details/99768608
- **引用问题**（引用 1 次，1 个问题）：Q84 写一个commonui 脚本，抓取长线

### 9. attachIOBuffer 与 dont_touch 属性

- **分类**：Floorplan 规划
- **标签（关键词）**：`attachIOBuffer` `floorplan`
- **摘要**：技术博客资料，主题为「attachIOBuffer 与 dont_touch 属性」。在问答汇总中被 1 个问题引用（Q8）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/m0_61544122/article/details/145698153
- **引用问题**（引用 1 次，1 个问题）：Q8 为什么place阶段给BLOCK的模拟pin上加上了buff？

### 10. hqwc《数字后端布图规划详解》

- **分类**：Floorplan 规划
- **标签（关键词）**：`floorplan`
- **摘要**：技术博客/社区资料，主题为「hqwc《数字后端布图规划详解》」。原始汇总标注要点：early_pg_check 早期 IR、供电死角排查。在问答汇总中被 1 个问题引用（Q88）。
- **关键要点**：
  - early_pg_check 早期 IR
  - 供电死角排查
- **原文链接**：http://www.hqwc.cn/a/1641570.html
- **引用问题**（引用 1 次，1 个问题）：Q88 我们在powerplan的时候，知道金属最小线宽要，要怎么设置合

### 11. 《FP阶段相关命令》

- **分类**：Floorplan 规划
- **标签（关键词）**：`floorplan`
- **摘要**：技术博客资料，主题为「《FP阶段相关命令》」。在问答汇总中被 1 个问题引用（Q22）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/W215879wjj/article/details/134883665
- **引用问题**（引用 1 次，1 个问题）：Q22 innovus 的如何做异形的fp

### 12. 《Innovus 单元硬边框做法》

- **分类**：Floorplan 规划
- **标签（关键词）**：`create_halo` `setObjFPlanPolygon` `LEF` `halo` `floorplan` `Innovus`
- **摘要**：CSDN 文库问答资料，主题为「《Innovus 单元硬边框做法》」。原始汇总标注要点：create_halo / 改 LEF SIZE / setObjFPlanPolygon。在问答汇总中被 1 个问题引用（Q44）。
- **关键要点**：
  - create_halo / 改 LEF SIZE / setObjFPlanPolygon
- **原文链接**：https://wenku.csdn.net/answer/45u3ouj6ag3o
- **引用问题**（引用 1 次，1 个问题）：Q44 lef多切了一部分，这部分能不能放在core2die区域里面？

### 13. 《to delete all the io pins in a design and load a new io file》

- **分类**：Floorplan 规划
- **标签（关键词）**：`selectPhyPin` `deleteSelectedFromFPlan` `floorplan`
- **摘要**：官方社区（Cadence Community）资料，主题为「《to delete all the io pins in a design and load a new io file》」。原始汇总标注要点：selectPhyPin + deleteSelectedFromFPlan 删除 phys。在问答汇总中被 1 个问题引用（Q117）。
- **关键要点**：
  - selectPhyPin + deleteSelectedFromFPlan 删除 phys
- **原文链接**：https://community.cadence.com/cadence_technology_forums/f/digital-implementation/35473/to-delete-all-the-io-pins-in-a-design-and-load-a-new-io-file
- **引用问题**（引用 1 次，1 个问题）：Q117 @芯站 CreatePhysicalPin创建时写错了net名，
- **可信度**：官方

### 14. 《从零到流片：Innovus FloorPlan 的 Physical-Only Cell》

- **分类**：Floorplan 规划
- **标签（关键词）**：`tie cell` `tapeout` `physical-only cell` `Innovus` `floorplan`
- **摘要**：CSDN 文库问答资料，主题为「《从零到流片：Innovus FloorPlan 的 Physical-Only Cell》」。原始汇总标注要点：Decap/Filler/Tie cell 功能对比。在问答汇总中被 1 个问题引用（Q43）。
- **关键要点**：
  - Decap/Filler/Tie cell 功能对比
- **原文链接**：https://wenku.csdn.net/column/75u4698wnuw
- **引用问题**（引用 1 次，1 个问题）：Q43 电源围绕decap是什么，有什么用，实际用例是什么样子？

### 15. 《数字后端之Floorplan》

- **分类**：Floorplan 规划
- **标签（关键词）**：`macro` `floorplan` `placement`
- **摘要**：技术博客资料，主题为「《数字后端之Floorplan》」。原始汇总标注要点：macro 摆放间距与流程。在问答汇总中被 1 个问题引用（Q18）。
- **关键要点**：
  - macro 摆放间距与流程
- **原文链接**：https://m.blog.csdn.net/qq_43442627/article/details/148517765
- **引用问题**（引用 1 次，1 个问题）：Q18 讲一下preplace步骤需要进行的工作

### 16. 《数字后端基本概念介绍

- **分类**：Floorplan 规划
- **标签（关键词）**：`orientation` `floorplan`
- **摘要**：技术博客资料，主题为「《数字后端基本概念介绍」。原始汇总标注要点：方向》（N/S/W/E 与 Rotate、FN/FS/FW/FE 与 Mirror 的对应，逆时针 90° 定义）。在问答汇总中被 1 个问题引用（Q115）。
- **关键要点**：
  - 方向》（N/S/W/E 与 Rotate
  - FN/FS/FW/FE 与 Mirror 的对应，逆时针 90° 定义）
- **原文链接**：https://blog.csdn.net/tao_zt/article/details/102456641
- **引用问题**（引用 1 次，1 个问题）：Q115 @芯站 给一下R0 R90和N S的对照表，一共8种

### 17. 吾爱IC社区《Innovus中如何创建一个多边形的floorplan?》

- **分类**：Floorplan 规划
- **标签（关键词）**：`异形 floorplan` `floorplan` `Innovus`
- **摘要**：技术博客资料，主题为「吾爱IC社区《Innovus中如何创建一个多边形的floorplan?》」。在问答汇总中被 1 个问题引用（Q22）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/weixin_37584728/article/details/144722555
- **引用问题**（引用 1 次，1 个问题）：Q22 innovus 的如何做异形的fp

### 18. 宏单元摆放 core 外围惯例（减 detour / IR）：爱代码爱编程《数字IC后端基础》

- **分类**：Floorplan 规划
- **标签（关键词）**：`placement` `floorplan`
- **摘要**：技术博客/社区资料，主题为「宏单元摆放 core 外围惯例（减 detour / IR）：爱代码爱编程《数字IC后端基础》」。原始汇总标注要点：day2。在问答汇总中被 1 个问题引用（Q44）。
- **关键要点**：
  - day2
- **原文链接**：https://icode.best/i/210991407628255
- **引用问题**（引用 1 次，1 个问题）：Q44 lef多切了一部分，这部分能不能放在core2die区域里面？

### 19. 拾陆楼《innovus 如何写出 floorplan 信息》

- **分类**：Floorplan 规划
- **标签（关键词）**：`floorplan` `Innovus`
- **摘要**：技术博客资料，主题为「拾陆楼《innovus 如何写出 floorplan 信息》」。原始汇总标注要点：-noCoreCells vs -noStdCells。在问答汇总中被 1 个问题引用（Q87）。
- **关键要点**：
  - -noCoreCells vs -noStdCells
- **原文链接**：https://ic16thfloor.blog.csdn.net/article/details/139832167
- **引用问题**（引用 1 次，1 个问题）：Q87 def里面没有fdcap，可能是什么原因
