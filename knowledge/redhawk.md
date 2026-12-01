# RedHawk / RedHawk-SC 知识卡

**软件功能标注：ANSYS RedHawk / RedHawk-SC（功能：电源完整性（PI）签核工具——静态/动态 IR 压降（DVD）分析、电源网格电迁移 EM 检查、PDN 等效电阻（EffR/最小路径电阻）评估、电压降感知时序衔接、3DIC/多 die 堆叠与自加热热电耦合分析）**

> 整理日期：2026-10-25（2026-11-14 增量刷新：来源链接体检，1 条微信公众号链接标注访问受限并补替代来源）（2026-11-15 来源体检轮：5 条来源复核，4 条可达；1 条公众号链接复检仍被拦，标注续期，正文无变更）（2026-11-22 第 3 轮定期刷新·来源体检轮：5 条来源复核，5 条全部可达；公众号《RedHawk PI 分析综述》第三轮复检恢复可达、移除"无法验证"标注，正文与卡内输入文件/APL/PLOC/TWF/三种电流/EffR/miss via 各节互相印证；正文命令无实质变更）

## 独立（standalone）静态 IR/EM 流程四步法（Tcl shell）

```tcl
import gsr design.gsr                 ;# GSR 统一导入 tech/LEF/DEF/lib/APL/PAD 等
setup_design                          ;# 建库 + 数据完整性检查
perform pwrcalc                       ;# 计算 instance 功耗 → adsRpt/power_summary.rpt
perform extraction -power -ground     ;# PG 网络连接与电阻提取
perform analysis -static              ;# 静态压降求解 → .ir.worst 报告（每网最差 5 点）
perform emcheck                       ;# EM 检查（AVG/RMS/PEAK 模式）→ .em.worst 报告
perform gridcheck                     ;# 早期网格弱点检查（按相对网格电阻排序 instance）
perform min_res_path                  ;# 最小路径电阻分析，暴露缺 via/弱连接
```

## 关键输入文件（决定仿真精度）

| 文件 | 作用 | 要点 |
|---|---|---|
| tech 文件（ITF/iRCX 转换） | 金属/通孔 RC 寄生 + EM 规则 | 工艺底层精度基准 |
| LEF/DEF | 单元物理结构 / 摆放与 PG 网格 | PG 提取核心物理依据 |
| Liberty | 静态功耗与漏电 | 静态 IR 不需要 APL |
| **APL**（Apache Power Library） | 单元真实瞬时电流波形 + 本征去耦电容 CDEV/ESR | **动态 DVD 与瞬态 EM 必备**；缺失则降级为 Liberty 三角波，动态 IR 偏悲观；宏单元用 AVM 模型；APL/tech/Liberty 必须 Corner 一一对应 |
| PLOC | 供电点（C4 bump/虚拟 tap）坐标、层、网络名 | Block 仿真供电点必须放边界 PG Port，禁止放内部（否则 EffR 虚低、结果过于乐观） |
| TWF（Timing Window File） | PT 经 pt2timing.tcl 导出的时序窗口 | 无向量动态仿真的核心激励；没有它工具默认全程随机翻转，峰值电流虚假巨大 |
| VCD/FSDB/SAIF | 真实翻转波形 | 精度最高但体量大，适合小模块；Gate-level VCD + SDF 为 signoff 级动态分析 |

## 三种电流不可混用

- **Average 平均电流** → 静态 IR / DC-EM
- **RMS 均方根电流** → Transient-EM 瞬态 EM（焦耳热）
- **Peak 峰值电流** → 动态 DVD / Inrush 冲击
- 大小关系固定 Peak > RMS > Average；用 Peak 跑静态 IR 会极度悲观。

## 动态分析三种模式选型

1. **Vectorless Dynamic**：GSR 配 toggle rate/时序窗口即可，早期 floorplan 快速评估（约 5 min）
2. **VCD-driven vectorless（state propagation）**：RTL 综合后 + VCD，需含 reset/assert 信号
3. **Gate-level VCD Dynamic**：门级网表 + VCD + SDF 时序标注，signoff 级（数小时）

GSR 动态关键字坑：`DYNAMIC_SIMULATION_TIME` 是窗口宽度（单值，写两个数会触发 PWR-330）；`START_TIME` 是钉死窗口的开关（钉窗后 cycle selection 跳过）。窗口自动选择结果看 `adsRpt/worst_power_cycle.rpt` 与 log 中 "Time span selected"。压降百分比 = (ideal_VDD − min_pg_tw) / ideal_VDD，逐层数据在 `adsRpt/Dynamic/layer_drop.rpt`。

## 与 Innovus/STA 工具的衔接

- **Innovus → RedHawk-SC 数据交接**：数字实现侧以 Innovus 导出的 LEF/DEF（PG 网格 + 单元摆放）为核心输入，配合 Liberty/APL、PLOC、TWF/VCD 走上面的 standalone 四步法；交接前先在 Innovus 内做 PG 网格自查（如 verifyPowerVia 查供电 via 断点、verifyPowerShort 类检查），把明显缺陷挡在签核前。
- **实现期压降预检（Innovus 内嵌 Voltus 引擎）**：Innovus 可调用内嵌的 Voltus 电源完整性引擎做实现期 rail 分析，用于布线前后的快速 IR 预检与 PG 结构迭代（具体入口、命令与许可要求随版本变化，以对应版本官方文本为准）；signoff 结论仍以 RedHawk-SC standalone 为准。
- **电压感知时序**：PrimeTime `timing_enable_dvd_analysis true` + `read_dvd -mode 0 xxx.dvd` + `report_timing -pba_mode exhaustive -voltage`；`write_rh_file -filetype irdrop` 把时序数据喂给 RedHawk-SC。

## 修复原则

- IR 热点修复优先级：**加密网格/加宽金属/加 via/加 decap/分散单元** > 盲目 upsize。在热点区 upsize 会让电流更大、压降更糟（恶性循环）。
- EM 超标（>100% 限值）：加宽金属、加 via、减小该段电流。
- 静态 IR 点状异常≈局部 decap 不足；带状异常≈网格设计缺陷。

## 参考来源
- pdVerse《Standalone RedHawk static IR/EM flow》: https://pdverse.net/prepsprint/pnr/redhawk-standalone-flow
- 微信公众号《RedHawk PI 分析综述》（输入文件/APL/PLOC/TWF/三种电流/EffR/miss via）: http://mp.weixin.qq.com/s?__biz=MzUzMjU1MTgzOQ==&mid=2247492283&idx=1&sn=04e855925ab7807f51fa979dda0d40c8（2026-11-14/15 曾被微信风控拦截标"无法验证"；2026-11-22 第三轮复检恢复可达，已取到完整正文，逐项覆盖输入文件五分类、ITF/APL(CDEV/ESR)/PLOC/TWF、RMS/Average/Peak 三种电流、effr 计算、RedHawk 与 PR 工具 miss via 区别，与卡内各节一致，移除标注）
- ICCircle《动态 IR drop 最坏情形模板及复用》: https://iccircle.com/column?id=610
- Locus IT《Static / Dynamic IR Drop Analysis in RedHawk-SC》课程大纲: https://locusit.com/learning/advanced-and-trending-it-trainings/static-ir-drop-analysis-voltage-drop-analysis-in-redhawk-sc/
- 替代来源（2026-11-14 补，R2）：墨天轮《PA基础知识(一)——RedHawk输入数据简介》（tech/DEF/SPEF/STA(TWF)/ploc/VCD/LEF/LIB/APL/AVM 逐项说明）: https://modb.pro/db/100748
