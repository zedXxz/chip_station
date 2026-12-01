# Calibre 知识卡

**软件功能标注：Siemens Calibre（功能：版图物理验证签核工具——nmDRC 设计规则检查 / nmLVS 版图与原理图一致性检查 / xRC、xACT 寄生参数提取（输出 SPEF 供签核 STA）/ PERC 电气规则检查 / metal fill 生成）**

> 整理日期：2026-10-25（2026-11-14 增量刷新：来源链接体检全通过；新增「DRC 豁免（Waiver / Auto-Waivers）」一节）（2026-11-15 来源体检轮：9 条来源复核，8 条可达；东财股吧 1 条被滑块风控拦截，改标"无法验证"并补 R2 替代来源，正文无变更）（2026-11-22 第 3 轮定期刷新·来源体检轮：9 条来源复核，9 条可达；东财股吧链接第三轮复检恢复可达、移除"无法验证"标注，Iowa State PDF 复核 200 application/pdf 可达；正文命令无实质变更）

## 核心概念

- **规则语言 SVRF（Standard Verification Rule Format）**：规则文件是"大脑"，把几何规则翻译成几何操作流水线；常配合 Tcl 语法 TVF 生成动态规则。
- 图层定义本质是"读入图形集合"：`POLY = LAYER 11 0` 表示把 GDS 中 11/0 的图形读入内部逻辑层 POLY，可继续做 AND/OR/NOT/SIZE 运算。
- **规则文件自上而下顺序执行**，先定义 POLY/ACTIVE 再算 GATE，顺序颠倒会报错或得到空层。
- 规则 deck 由 foundry 提供，**禁止编辑**；签核必须用与工艺、版本匹配的 certified deck。

## 三大任务的典型运行方式

| 任务 | 批处理命令 | 说明 |
|---|---|---|
| DRC | `calibre -drc -hier -turbo 16 drc_run.svrf` | -hier 层次化、-turbo N 多线程；可加 -hyper |
| LVS | `calibre -lvs -hier -turbo 16 lvs_run.svrf` | 源网表为 SPICE；Verilog 需先经 `v2lvs` 转换 |
| 寄生提取 | Calibre xRC / xACT | 输出 SPEF 供签核 STA |
| Fill | `calibre -drc -hier fill_run.svrf` | fill deck 以 DRC job 方式跑出图形 |
| 查看结果 | `calibre -rve chip_top.drc.results` | RVE 结果浏览器高亮违例 |

两步 LVS 流程（便于调试）：
```bash
calibre -spice layout.net -hier layout.gds rules        # 先提取版图网表
calibre -lvs -hier layout.net source.spi rules          # 再做网表对比
```

LVS 常用 SVRF 设置：`LAYOUT CASE YES` / `SOURCE CASE YES` / `LVS COMPARE CASE NAMES`；在 Supply 中声明 power/ground nets；hcell 文件（`LVS HCELL ...`）可做增量提取，迭代时间可减半以上，但改动过的 cell 需重新生成 hcell。

## 关键坑

1. **退出码 0 ≠ 无违例**：DRC 有违例、LVS 不匹配时退出码同样是 0，脚本判 PASS/FAIL 必须解析报告（如 `TOTAL VIOLATIONS`、`CORRECT`），不能只看退出码。
2. 临时目录放 NFS 会极慢，建议指向本地磁盘。
3. 回归与签核要用同一组参数（-hyper 等选项与老版本规则偶有等价性差异）。
4. 结果库文件名建议带日期/git commit 号，便于追溯违例对应的版图版本。
5. 增量验证策略：block 级先清干净 → top 级全量验证看跨 block 规则与连接。

## GUI（Virtuoso 集成）入口
- `Calibre → Run nmDRC` / `Run nmLVS` / `Run PEX`；首次弹 runset 加载窗可 Cancel，手动设 Rules File 与 Run Directory；Inputs 勾选 Export from layout viewer（LVS 另需 Export from source viewer）；runset 可保存复用。
- PEX 输出：Extraction Type 常选 RCC；Netlist Format 选 CALIBREVIEW 或 HSPICE。

## DRC 豁免（Waiver / Calibre Auto-Waivers）

- **豁免的本质**：foundry 对特定 IP/结构的书面"受控例外"，不是设计错误，也不是自行放行；豁免记录精确到规则号 + 几何上下文 + 单元层级（CSDN 豁免管理实践指南）。
- **交互式（RVE）**：选中违例右键 `Waive > Waive`，可导入既有 `.waived` 文件预选；`Tools > Export Waivers` 导出豁免文件。创建时务必填注释（豁免依据 + 确认人）；豁免存在独立豁免库，不污染原始 GDS。
- **批处理（Auto-Waivers）**：
  ```bash
  calibre -drc -hier -turbo 16 -waiver setup.waiver drc.rules
  ```
  waiver setup 文件声明 waive GDS 的 layer/datatype 对应关系与匹配策略（criteria）；Calibre 先跑完常规 DRC，再启动 waiver 子流程比对豁免图形（Mentor 白皮书 / 实操文一致）。
- **输出与存档**：used_waiver.rdb（生效豁免）/ unused_waiver.rdb（未匹配的豁免）/ calibre-waiver.summary；waive 后的 DRC db 不再含被豁免违例，但上述 waiver 文件须随 DRC db 一并存档，保证完整查验可追溯。
- **流程定位**：IP 级预生成豁免图形 → 随 GDS 交付下游 → 全芯片签核 DRC 自动过滤，签核报告只剩"净结果"。
- **集成注意**：模块级豁免到顶层可能因上下文变化（布尔运算、层级提升、例化名改变）失配重现——顶层重现时按①层级路径②图形变化③rule deck 版本④豁免文件加载日志四项排查；unused_waiver 变多就是失配信号。

## 参考来源
- SiliconPath, PV Tool Knowledge: https://siliconpath.in/learn/physical-verification/pv-tool-knowledge
- Iowa State EE330 Calibre 指南（GUI 全流程）: https://class.ece.iastate.edu/ee330/labs/Calibre_guide.pdf
- CSDN《Calibre物理验证全流程》（命令行/hcell/退出码）: https://blog.csdn.net/weixin_28837817/article/details/164381829
- CSDN《Calibre DRC Rule File实战：SVRF图层定义》: https://blog.csdn.net/weixin_28835583/article/details/164729728
- CSDN《Calibre LVS Circuit Comparison(1)》（两步流程/v2lvs）: https://xiaoyudetianxia.blog.csdn.net/article/details/156393169
- GF65 PDK 教程（DRC/LVS/PEX 配置）: https://vlsi.xiangyuxu.com/gf65/
- 2026-11-14 增量补充（Waiver）：Mentor 白皮书中文版《使用 CALIBRE AUTO-WAIVERS 的物理 IP 豁免管理》（-waiver 运行方式、used/unused waiver 报告，PDF）: https://www.edntaiwan.com/wp-content/uploads/sites/6/downloads/Mentor_WP_TC_201711_01.pdf
- 2026-11-14 增量补充（Waiver）：CSDN《芯片设计DRC豁免管理：从手动筛选到自动化签核的实践指南》（RVE 交互豁免/Auto-Waivers 流程/顶层失配排查）: https://blog.csdn.net/weixin_30629653/article/details/94929752
- 2026-11-14 增量补充（Waiver）：东方财富股吧转载《Calibre Auto Waiver介绍》（waiver setup 文件、calibre-waiver.summary、存档清单，社区转载，未交叉验证）: https://guba.eastmoney.com/news,cfhpl,1666832945,z.html（2026-11-15 曾被东财"身份核实"滑块风控拦截，标"无法验证"；2026-11-22 第三轮复检恢复可达，已取到完整正文，移除标注）
- 替代来源（2026-11-15 补，R2）：本卡已收录的 CSDN《芯片设计DRC豁免管理：从手动筛选到自动化签核的实践指南》已完整覆盖 waiver setup / used-unused 报告 / 顶层失配排查（2026-11-22 复核：curl 521 为 CSDN UA 反爬，WebFetch 返回完整正文可达）（注：原东财股吧链接已于 2026-11-22 恢复可达，本条保留作同主题交叉验证，不删除）: https://blog.csdn.net/weixin_30629653/article/details/94929752
