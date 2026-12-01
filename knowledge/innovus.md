# Innovus 知识卡

**软件功能标注：Cadence Innovus（功能：数字后端布局布线与时序实现平台——init_design 导入、floorplan、电源规划、placement、CCOpt 时钟树综合、NanoRoute 布线、时序优化与 ECO，签核侧与 Tempus/Quantus 衔接）**

> 整理日期：2026-11-14（联网检索整理；同日增量刷新两轮：第一轮新增「宏/模拟 Pin 与绕线屏蔽」「层次化 Block LEF 导出」；第二轮新增「MMMC 配置」「Congestion 拥塞」「报错 message 速查」「DRC/天线修复实战」「Stylus CUI 迁移」「dbGet/dbSet 速查」「Hold 修复全流程」「Floorplan macro 摆放经验」「时序报告解读与 Tempus 衔接」「Filler cell DRC 坑」十节）。内容以 legacy UI 命令为主干（工程脚本中仍最常用），common UI（Stylus，`set_db`/`get_db`、下划线命令名）差异单独标注。各来源对应版本不同（15.x~23.x），引用时注意版本前提。2026-11-15 增量刷新（来源体检轮，正文命令无实质变更）：本卡 56 条来源全量校验，处置 2 条（1 条失效、1 条无法验证），各补 R2 替代来源。2026-11-22 增量刷新（第 3 轮定期刷新，来源体检轮，正文命令无实质变更）：非微信来源全量 HTTP 体检 + 异常码逐条 WebFetch 复核；jimwang99 旧路径与两条 devpress 链接更新为 301 后的新 URL；youkuaiyun 复核仍失效、Medium 复核仍无法验证；curl 的 521/403/404/406/429 均为站点反爬，WebFetch 复核正文可达，不作失效处理。

> 2026-11-23 新增配套教程知识库：`knowledge/innovus-stylus-common-ui-21-1.md` 及同级 `innovus-stylus-common-ui-21-1/` 目录，按 Cadence 原 PDF 的 Module 1~26 整理 Innovus 21.1 Stylus Common UI 的命令、属性、GUI 入口、Lab 与注意事项。凡 21.1 Common UI 教程问题优先查该资料；本卡继续用于跨版本、Legacy 主线和社区实战。涉及同一功能的两种 UI 入口或行为时，必须分别标注版本与来源并单列对比，不得混合成同一脚本。

## 全流程命令主线（各阶段一图流）

| 阶段 | 入口命令 | 说明 |
|---|---|---|
| 导入 | `init_design` | 读取 init_lef_file / init_verilog / init_mmmc_file 等 `init_*` 全局变量，建库生成 db |
| Floorplan | `floorPlan -site <site> -d W H L B R T` / `-r ratio util L B R T` | `-d` 六值 = die 宽高 + core 四边 margin（μm）；`defIn` 可在其后载入 macro/IO 位置 |
| 电源规划 | `globalNetConnect` → `addRing` → `addStripe` → `sroute` | sroute 是唯一必须项；`setSrouteMode -viaConnectToShape {stripe ring}` 按有无 ring/stripe 配置 |
| Placement | `place_opt_design` | ≈ place_design + optDesign -preCTS；前置 `setPlaceMode` |
| CTS | `create_ccopt_clock_tree_spec` → `set_ccopt_property ...` → `ccopt_design` | 之后必须 `set_propagated_clock [all_clocks]` |
| Post-CTS 优化 | `optDesign -postCTS` / `-postCTS -hold` | setup 与 hold 分开跑更可控 |
| 布线 | `routeDesign`（默认 -globalDetail） | 前置 `setNanoRouteMode` 调驱动模式与迭代 |
| Post-Route 优化 | `optDesign -postRoute [-setup] [-hold] [-drv] [-incr]` | 默认修 DRV+glitch+setup，**不修 hold** |
| 时序报告 | `timeDesign -postRoute -expandedViews -pathReports -drvReports -slackReports -numPaths 20 -prefix xxx -outDir timingReports` | hold 单独跑加 `-hold` |
| 收尾 | `addFiller` / `addMetalFill` / `verifyConnectivity` / `verify_drc` | |
| 输出 | `saveNetlist [-phys]`、`write_sdf`、`rcOut -spef`、`defOut`、`streamOut -mapFile ... -units 1000` | `.lef` 用 `write_lef_abstract` |
| 存档 | `saveDesign xxx.enc` / `restoreDesign xxx.enc.dat <top>` | 每个阶段末存档，优于 saveFPlan |

## init_design 与导入

- 依赖一组 `init_*` 全局变量：`init_lef_file`、`init_verilog`、`init_top_cell`、`init_pwr_net`、`init_gnd_net`、`init_mmmc_file`（MMMC view 文件）；常用辅助变量 `init_design_uniquify 1`、`init_design_settop 1`。
- common UI 对应写法：`read_physical -lef`、`read_netlist`、`read_mmmc` 后 `init_design`；老脚本里 `read_physical -def` 读 DEF 是常见错误，应用 `defIn`（init_design 之后任意阶段可用）。
- 导入后先 `check_design` / `checkDesign` 做 sanity，再进 floorplan。

## Floorplan 与电源规划

- `floorPlan -d W H L B R T`：W/H 为 die 尺寸，L/B/R/T 为 core 到 die 四边距离；`-fplanOrigin llcorner` 为默认原点。`-r` 形式按 aspect ratio + 利用率生成。
- `addRing -nets {VDD VSS} -type core_rings -follow core -layer {top M4 bottom M4 left M3 right M3} -width {...} -spacing {...} -offset {...}`；block 周围用 `-type block_rings`。
- `addStripe -nets {VDD VSS} -layer Mx -direction vertical -width w -spacing s -set_to_set_distance d -start_from left`。
- `sroute -connect { corePin } -nets {VDD VSS} -layerChangeRange { M1 M4 } -allowJogging 1 -allowLayerChange 1`；sroute 可能打乱先前逻辑连接，之后再补一次 `globalNetConnect ... -type pgpin`。
- 验证：`verifyConnectivity -type special -noWeakConnect -report power_connect.rpt`。
- 物理单元别漏：endcap、tapcell（well tap）、`placeSpareModule -moduleName spares -numModules N` 预埋 ECO spare cell（注意：用 `-numModules` 时 `-util` 被忽略——TCR 明确说明）。

## Placement

```tcl
setPlaceMode -place_global_place_io_pins true   ;# 自动摆 IO pin（按需）
place_opt_design
addTieHiLo -cell "TIEH TIEL"                    ;# 配合 setTieHiLoMode -maxFanout/-maxDistance
timeDesign -preCTS -outDir REPORTS/preCTS -prefix preCTS
```
- 布前可布线性检查：`check_design -type route`（报拥塞表；拥塞热点回 floorplan/placement 解决，`congRepair` 慎用——显著伤时序且可能不收敛）。
- common UI 对应：`set_db place_global_place_io_pins true` 等。

## CTS（CCOpt）

```tcl
create_ccopt_clock_tree_spec                    ;# 从 SDC 时钟定义自动生成 spec；加 -file 只写文件，须 source 后才生效
set_ccopt_property buffer_cells {CKBD...}       ;# 时钟 buffer 列表
set_ccopt_property inverter_cells {CKND...}     ;# inverter 列表（用 inv 对保证同相）
set_ccopt_property target_max_trans 100ps       ;# 写数值务必带单位；裸数字按库时间单位解释（pdVerse 特别强调此坑）
set_ccopt_property target_skew 50ps
set_ccopt_property max_fanout 20
ccopt_design -check_prerequisites               ;# 预检查
ccopt_design
set_propagated_clock [all_clocks]               ;# CTS 后必须切换，否则 STA 仍按 ideal clock
report_ccopt_clock_trees -file clock_trees.rpt
report_ccopt_skew_groups -file skew_groups.rpt
```
- **版本差异（重要）**：`ccopt_design` 在 TCR 21.19 中有完整文档；Innovus 23.x PODv2 流程新增 `clock_design` / `clock_opt_design` 作为 CTS 入口（23.x 可用，但 21.19 TCR 未收录）。以所用版本的 TCR 为准。
- useful skew 力度由 `setOptMode -opt_skew_ccopt {none|standard|extreme}` 控制：`extreme` 时钟与数据路径并发优化（concurrent clock and data），只在 `ccopt_design` 内可用，运行时间明显增加；`standard` 为 flowEffort standard 默认值。借用幅度限制：`setUsefulSkewMode -opt_skew_max_allowed_delay <t>` + `-opt_skew_apply_delay_limits_to_full_flow true`；`set_ccopt_property auto_limit_insertion_delay_factor`（默认 1.5）限制整树最长 insertion delay。
- CTS 前记得 `setDontUse` 剔除不适合时钟树的 cell；CCOpt 阶段 setup/hold view 要同时激活（`set_analysis_view -setup {...} -hold {...}`），否则优化看不到 hold corner。

## 布线（NanoRoute）

- `routeDesign` 是 super command（全局布线+track 分配+详细布线），默认 `-globalDetail`，且会临时开启时序驱动、跑完还原；默认 SMART（timing + SI 双驱动）。
- 形态差异：不带 `-globalDetail` 时先 ECO 布时钟网再布信号网；两种形态都会把时钟网从 FIXED 改成 ROUTED——时钟已手工收敛时用 `setNanoRouteMode -routeDesignFixClockNets true` 锁住。
- `setNanoRouteMode` 高频开关：
  - `-routeWithTimingDriven true` / `-routeWithSiDriven true`（routeDesign 默认开）
  - `-drouteEndIteration N`：详细布线最大迭代，默认 0=自适应；拥塞设计先试 10~20，手册指出超过 20 通常不再改善
  - `-drouteFixAntenna true` / `-routeInsertAntennaDiode true` + `-routeAntennaCellName <cell>`：天线修复（跳层或插二极管）
  - `-droutePostRouteSwapVia multiCut` + `-routeReserveSpaceForMultiCut true`：单切 via 换多切，配合 `routeDesign -viaOpt`
  - `-routeStrictlyHonorNonDefaultRule true`：NDR 默认是软约束，拥塞时可能被违反，强制遵守需开此项
- NDR 两步链路：`add_ndr -name X -width {...} -spacing {...} -min_cut {...} -generate_via` 先建规则，`create_route_type -name leaf_rule -non_default_rule X -top_preferred_layer M5 -bottom_preferred_layer M4 [-shield_net VSS]` 再绑定；时钟网经 `set_ccopt_property route_type` 施加。
- 天线/DRC 修不完的实战套路：先关 SI、低迭代粗布 → 报违例 → `editDeleteViolations` 删违例线段 → `ecoRoute` 增量重绕；时钟网天线单独开 `-routeInsertDiodeForClockNets true`（社区经验）。

## 时序优化（optDesign / setOptMode）

- **阶段参数默认行为**（官方手册 GigaOpt use model 与社区整理一致）：

| 命令 | 默认修什么 | 备注 |
|---|---|---|
| `optDesign -preCTS` | DRV + setup（fanout 违例需 `setOptMode -fixFanoutLoad true`） | ideal clock |
| `optDesign -postCTS` | 基于传播时钟优化 setup | `-hold` 显式修 hold |
| `optDesign -postRoute` | DRV + glitch + setup（含 SI 延迟） | **默认不修 hold，必须显式 `-hold`** |

- 互斥/组合规则：`-drv` 与 `-incr` 互斥，分两条跑；`-hold` 不能与 `-preCTS` 同用；`-setup -hold` 联合优化是官方合法写法。推荐顺序：先 `optDesign -postRoute`（setup+DRV+glitch），再 `optDesign -postRoute -hold`——hold 修复是 setup-aware 的，先 setup 不会被后续 hold 抵消。
- `setOptMode` 高频项：`-setupTargetSlack` / `-holdTargetSlack`（目标余量，留正 margin）、`-holdFixingCells {BUF...}`、`-maxDensity`、`-fixDrc`、`-fixFanoutLoad`、`-fixSISlew true`（SI slew 默认不修，开启前提是 `setDelayCalMode -SIAware true`）、`-fixGlitch`（默认修）。设完必须再跑 optDesign 才生效——只设不跑是新手最常见空转。
- useful skew：`setOptMode -usefulSkewPostRoute` 自 Innovus 16.1 起集成进 `optDesign -postRoute` 且默认 true；本质是拿 hold 余量换 setup，方向判断看 T_capture/T_launch，OCV 下借 1ps setup 要还 >1ps hold，postRoute 阶段一般关闭或只允许微调。
- RC 提取配合：`setExtractRCMode -engine postRoute -effortLevel low -coupled true -incremental true` + `extractRC`；ECO 反复迭代时 `-incremental true` 省时。
- 优化后验证：`timeDesign -postRoute -expandedViews ...` 看逐 view 结果而非总表；连续两轮违例不降反升 → 停手查路径组/约束/密度。
- DRV 修不动时先开失败原因日志再猜：`setOptMode -detailDrvFailureReason true`（CUI `set_db opt_detail_drv_failure_reason true`），默认只报 50 条，用 `-detailDrvFailureReasonMaxNumNets 1000` 扩大。高频原因对照：don't touch hierarchy（被约束保护）→ 检查约束；exceeding max local density → 降局部密度；no usable buffer → 库/ dont_use 列表不全；location check rejected → 查 placement blockage/fence。修复顺序铁律：先 DRV 后 timing（DRV 不干净时序计算就不准）；fanout 若不连带 transition 问题可不修（CSDN《DRV 修复完全指南》）。

## ECO

```tcl
setEcoMode -LEQCheck true -spreadInverter true -updateTiming false
ecoDesign -noEcoPlace -noEcoRoute old.enc.dat newDesign.v   ;# 网表比对式 ECO
ecoPlace -fixPlacedInsts -timing_driven true
ecoRoute -target -modifyOnlyLayers bottom:top -fix_drc
```
- `ecoPlace` 必须先于 `ecoRoute`（手册明确要求）；`ecoRoute` 不支持 FIXED 线网，须先改 ROUTED。
- 手工修过的线段务必标 fixed，否则 ecoRoute/NanoRoute 会把非 fixed 段当普通线"优化"掉（社区实战坑）。
- 交互式：`ecoAddRepeater` / `ecoDeleteRepeater` / `ecoChangeCell`（`-evaluateOnly` 预评估）；`loadECO` 加载 ECO 命令文件。
- 签核级 ECO：Innovus `setSignoffOptMode` + `signoffOptDesign` 与 Tempus `signoffTimeDesign` 联动，可 `-noEcoRoute` 分步做最后统一 ecoRoute。
- `setEcoMode` 是全局状态开关，选项名随版本有差异，以本版本 `setEcoMode -help` 为准。

## 宏 / 模拟 Pin 与绕线屏蔽

macro 上的模拟 pin 不想让数字布线器碰时，按改动成本从低到高有 5 条路（社区实战整理，非官方手册原文）：

1. **net 属性 skip_routing（改动最小）**：对已连上网表、但要留给手工/定制布线的模拟 net：
   ```tcl
   # legacy 属性写法（拾陆楼 ICC2 对照表）
   setAttribute -net <netName> -skip_routing true
   # dbSet 批量：把选中宏的所有 net 打上 skipRouting（CSDN LOVEQwei / 腾讯云 dbGet）
   deselectAll
   selectInst *<hmInstPattern>*
   dbSet selected.hinst.hnets.net.skipRouting 1
   deselectAll
   # common UI 对应（以本版本 get_db 属性列表确认为准）
   set_db [get_db nets <netName>] .skip_routing true
   ```
   注意：skip_routing 只挡布线器，不动逻辑连接，LVS 判定不受影响；适合"已连接且需手绘"的模拟 net。
2. **宏 OBS 视作 routing blockage**：`setNanoRouteMode -envMacroObsAsRoutingBlockage true`（jimwang99 培训笔记）——让 NanoRoute 把 macro 内部 OBS 当障碍整体绕开，不用逐 net 设属性。
3. **pin/区域 routing blockage（改动中等）**：`createRouteBlk -box {x1 y1 x2 y2} -layer {Mx My}` 在模拟 pin 区域加物理遮挡（可加 `-type` 限定只挡 signal；选项名随版本有差异，以本版本 `createRouteBlk -help` 为准）。blockage 随 defOut 走，换环境不丢。
4. **detachTerm / 改 PR 用 LEF（最彻底）**：对网表里未连接的模拟 pin，维护独立 `*_pr.lef`、删 PIN 或改 OBS——需与 netlist、GDS、LVS 同步维护，量产前在库上验证一致性；库层修改影响所有引用该 macro 的设计，慎用在共享库。
5. **清掉已绕进 macro 的信号线（事后补救）**：
   ```tcl
   foreach c [dbGet [dbGet -p2 top.insts.cell.baseClass block].name] {
     set j [dbGet -p top.insts.name $c]
     dbSelectObj [dbQuery -area [dbGet $j.box] -objType regular]
     editDelete -selected -type Signal -use SIGNAL
   }
   ```
   删完一般补 `ecoRoute` 让合法绕线重布。

## 层次化 Block LEF 导出（write_lef_abstract）

- 典型用法（三个独立来源写法一致）：
  ```tcl
  write_lef_abstract block.lef -5.8 -stripePin -PGPinLayers {1 2 3 4 5 6} -specifyTopLayer 6
  ```
  - `-5.8`：输出 LEF 5.8 版本格式。
  - `-stripePin`：把 PG stripe 信息写进 abstract——顶层据此 drop power via、检查 stripe 是否对齐（CSDN《Block PD 应该提交哪些数据》明确说明）。
  - `-PGPinLayers {…}` / `-specifyTopLayer N`：限定导出 PG pin 的层范围与最上层——**abstract 里冒出不需要的上层 layer 时，优先检查这两个参数和 stripe 实际所在层**。
- 前置坑：tech LEF 须包含 `LAYER OVERLAP TYPE OVERLAP ; END OVERLAP` 定义，缺失时 write_lef_abstract 可能失败（ExASIC 实战笔记）。
- abstract 的定位：block 的"壳"= 形状大小 + IO pin 位置 + PG pin，顶层视角就是一颗 hard macro。
- 配套交付（Block PD → Top 的完整清单）：LEF + ETM（`do_extract_model -view <view> xxx.lib`，max/min 各一份，提取前临时切 `set_analysis_view`，提完恢复——ICCircle 有完整示例）+ clock 平均 latency（`report_ccopt_skew_groups -summary -skew_groups -delay_corners -late`，顶层做 balance 时设对应 insertion delay）+ netlist（`saveNetlist`）+ DEF（`defOut -floorplan -netlist -routing -withShield`）+ SPEF + fill GDS + cdl（v2lvs 转换）。
- 并行周期打法：macro 正式 LEF 未就绪时，可先建空 block 摆好 pin/PG、用 write_lef_abstract 导 dummy LEF 占位，正式 LEF 到了再替换（Medium 经验文，单一来源，未交叉验证）。

## MMMC 配置与常见错误

- view_definition 骨架（创建顺序不可乱：library_set → rc_corner → delay_corner → constraint_mode → analysis_view → set_analysis_view）：
  ```tcl
  create_library_set -name MAX_TIMING -timing {ss.lib io_typ.lib}
  create_rc_corner -name rc_max -T 125 -qx_tech_file ./qrc/max.tch
  create_delay_corner -name dc_max -library_set {MAX_TIMING} -rc_corner rc_max
  create_constraint_mode -name func -sdc_files {./sdc/func.sdc}
  create_analysis_view -name av_max -delay_corner dc_max -constraint_mode func
  set_analysis_view -setup {av_max} -hold {av_min}
  ```
- **create vs activate（面试陷阱级坑）**：`create_analysis_view` 只是把 view 注册进数据库，**不算时序**；`set_analysis_view` 才激活并让时序引擎建图、算 slack。只建不激活 → 工具不报错但对该 view 零分析（pdVerse 明确说明）。早期 PnR 可"全量创建、只激活主导 view"省内存与运行时间。
- setup/hold corner 别用同一个 delay corner：setup 用最慢（max RC、高温），hold 用最快（min RC、低温）——新人高频错误（优快云博客实战文）。
- 导入后 sanity：`report_clocks` + `report_timing` 确认每条 clock 都被正确约束再往下走。
- CTS/优化阶段 setup 与 hold view 必须同时激活，否则优化看不到 hold corner（见 CTS 节）。

## Congestion 拥塞分析与解决

- 查看：GUI `Overlay/Display → Congestion` 热力图（红=严重）；命令 `reportCongestion` / `report_congestion`。**overflow < 1% 基本可绕通**（爱代码爱编程 lab 笔记）。
- 时序：place 阶段的拥塞图是预估值，先跑一次 `global_route`（legacy）/ `route_early_global`（CUI）再看图，更接近真实布线结果（CSDN Jony_M 笔记）。
- 解决手段按改动成本排序：
  1. 降密度：`setPlaceMode -congestion_effort high` + `set_place_density -max 0.7`（CUI：`set_db place_global_max_density`）；
  2. 局部 partial blockage：`createPlaceBlockage -type partial -blockage 0.5` 限区域密度；
  3. 调电源网格：stripe 过密会吃掉走线资源，加大间距或上移高层；
  4. macro 间距/通道调整（回 floorplan）；
  5. `congRepair` 慎用——显著伤时序且可能不收敛（见 Placement 节）。
- blockage 分层策略（DAMO 开发者矩阵）：严重结构性拥塞区用 partial blockage 限利用率；电源通道/预留区用 hard；关键/时钟路径撒 soft；与 guide/fence/region 联动（fence 限模块范围，partial 防内部拥塞，soft 给 level shifter/isolation 留位）。加完必须重新生成拥塞图复查，防"溢出"效应。
- 热点位置判因：热点集中在 macro 边界/狭窄通道 → 多半是 macro 摆放或面积估算问题；回 floorplan 解，别在布线阶段硬修。

## 报错 message 速查（IMPSP / 环境类）

- **IMPSP-9099/9100（scan chain 未定义，place 中断）**：网表里有 scan 连接（Q→SI）但缺 scan DEF。三条路（CSDN 三方案文 + Cadence 官方论坛帖交叉验证）：
  1. 找综合要 scan chain DEF，place 前 `defIn` 读入（最优，工具可 scan reorder 改善拥塞）；
  2. `setPlaceMode -reset` 后设 `-place_global_ignore_scan true` + `-place_global_reorder_scan false` + `-place_global_exp_allow_missing_scan_chain true`；
  3. 临时断开 scan 链端口连接（等效无 scan 链）。
  注意：某些版本（如 19.1）`-place_global_ignore_scan` 默认 true 却异常触发报错，属工具行为问题。误用 `-place_design_floorplan_mode true` 绕过不可取——那是可行性原型模式，不保证 legal 摆放（Cadence 论坛 DimoM 指出）。
- **IMPSP-190（利用率超标，place 中断）**：`setPlaceMode -place_global_max_density` 设太小，或 place 前加了过量 soft/partial blockage——checkPlace 看着正常、place 时可布区域不足而失败（CSDN 拾陆楼笔记）。
- **消息控制三件套**（公众号「强行续跑全攻略」）：
  - `set_message -id {IMPLF-81} -severity warn|info` 降级；`-severity reset` 恢复。降级后不再触发 on_error 动作——这是"忽略 error 继续跑"的正统做法。
  - `set_message -on_error msg_only|stop_script|exit`：默认 msg_only（带 ID 的 ERROR 只打印不停手）；排查时开 stop_script，error 一出即停，比翻几万行 log 快。
  - `suppressMessage SOCLF 80 200` / `unsuppressMessage` 屏蔽打印（不管执行，不支持通配符）；`setMessageLimit 10` 限量（默认每 ID 20 次）。
  - 注意区分：带消息 ID 的命令级 ERROR 默认不拦 flow；真正深夜杀手是 Tcl 级 error（语法错/变量不存在/unknown command），会 halt 整个 source 脚本。
- **环境类**：`Unable to open report file for writing` → 查路径存在性/权限/文件被占用/非法字符空格（CSDN 问答）；`createTrack` 失败 → tech LEF 未加载、层名拼写（M3 vs MET3）、pitch/offset 违反工艺规则（CSDN 问答，部分内容为 AI 生成，需实测确认）。

## DRC 与天线修复实战

- **关键认知：`verify_drc` 默认不查天线**，必须单独跑 `verify_antenna`（新，支持 LEF58 规则）或 `verifyProcessAntenna`（老，带浮空面积/PG 选项）——"DRC 干净就送 signoff，antenna 报告一开两百条"是高频事故（lpqz 实战文）。
- 天线修复三手法：跳层（layer hopping，首选）、插 buffer 断长线、插二极管泄放（`attachDiode -diodeCell ANT -pin {inst term} -loc {x y}`，或 `addInst` + `attachTerm` 手工组合）。cut layer 天线违例只能插二极管修；PG net 上的 antenna 报假错可忽略（吾爱IC 社区）。
- 布线期自动修（Innovus 系列第八篇，手册逻辑）：NanoRoute 两阶段——search-and-repair 阶段温和跳层，postroute 阶段激进（跳层+插二极管+删线重绕）；修复后补 `globalNetConnect` 保证二极管 PG pin 连接。"两遍走"技巧：先 `-routeInsertAntennaDiode false` 强制只跳层，修完再设回 true 补一轮。
- **十条消除 DRC/Antenna 套路**（21IC 转载，与既有"editDeleteViolations+ecoRoute"一致并更完整）：① 关天线修复+关 SI 低强度粗布；② 开 OCV/CPPR + 天线修复 + `editDeleteViolations` 删违例线段 + `ecoRoute`；③ 时钟网单独开 `-routeInsertDiodeForClockNets true`；④ 长线先修 cap/tran（`setOptMode -fixCap true -fixTran true` 后 `optDesign -postRoute`）；⑤ 拐角违例→挪 cell/插 buffer 强制让开；⑥ 局部 partial blockage（如 20%）稀疏 cell；⑦ 加迭代次数以时间换效果。
- **short 修复实战**（吾爱IC + lpqz 指南）：先高亮违例 net 定位（`selectNet <name>` 按 F 适中显示），判断是物理交叠还是间距不足；物理交叠可挪开其中一颗 cell 再 `ecoRoute`；parallel run-length spacing 删一根线 ecoRoute（或加局部 routing blockage）。批量 short 修前固定 checkpoint（`saveDesign xxx.enc` 带时间戳），每轮修复前后对比违例数。`Short between VDD and VSS` 高频坑：多为 PG stripe 间距过窄，加宽间距根治。
- **手工拉线技巧**（ICCircle）：修 DRC 时关闭实时 DRC 高亮（去掉 Violation 可选属性勾）；dangling wire 用 s 挪开重接或 `ecoRoute -target` 重连；快捷键 k=刻度尺 / shift-k=清除 / Ctrl-d=取消选中。
- **Multi-pattern 工艺 mask 修改**（公众号「集成电路设计及EDA教程」）：Innovus 里选中 wire/via 按 q 改不了 mask，须用命令：`dbGet selected.mask` / `dbSet selected.mask <n>`（wire），`dbGet selected.topMask` / `dbSet selected.botMask <n>`（via）。

## Stylus Common UI（CUI）迁移

> Innovus 21.1 Common UI 的教程级细节、GUI 入口与原 PDF 页码，优先查 `knowledge/innovus-stylus-common-ui-21-1.md`；本节保留迁移与跨版本社区经验，回答时与教程来源分开标注。

- 两套 UI 边界（公众号「数字后端物理设计知识库」两篇）：LUI 驼峰动作式（setPlaceMode/routeDesign/dbGet），CUI 小写下划线属性式（set_db/get_db/place_opt_design）。**一个会话只能存在一套**：`innovus` 默认 LUI，`innovus -stylus` 进 CUI，会话内不可互切（Genus 可以 `set_db common_ui 0/1`，Innovus 不行）；用 `is_common_ui_mode` 判断当前模式。
- 迁移三工具：`get_common_ui_map <legacyCmd>` 查单条映射；`convert_legacy_to_common_ui` 批量转脚本（转不了的地方加注释，**dbGet/dbSet 等 db 系命令转不了，需人工重写——这是迁移最大工作量**）；`eval_legacy {...}` / `eval_common_ui {...}` 临时互调（过渡手段，未来版本将移除，能用 set_db 就别绕）。Stanford garnet 项目 issue 印证了 eval_legacy 的临时定位与 IMPSE-110 报错场景。
- 对象名映射（常用）：topCell→design、libCell→base_cell、term(libCell)→base_pin、term(topCell)→port、instTerm→pin、hinstTerm→hpin、viaInst→via、sViaInst→special_via。
- LUI 下也可用 get_db/set_db（19.x 起），但无帮助信息、调试体验差。CUI 数据访问支持 `-if` / `-foreach` / `-unique` / `-match_hier` 过滤，比 dbGet 写法顺手（CSDN get_db 使用方法）。
- 高频对照速记：`setMultiCpuUsage -localCpu N`→`set_multi_cpu_usage -local_cpu N`；`setDesignMode -process N`→`set_db design_process_node N`；`setAnalysisMode -analysisType onChipVariation -cppr both`→`set_db timing_analysis_type ocv` + `set_db timing_analysis_cppr both`；`checkPlace`→`check_place`；`verify_drc`→`check_drc`；`verifyConnectivity`→`check_connectivity`；`saveDesign`→`write_db`；`addRing/addStripe`→`add_rings/add_stripes`；`sroute`→`route_special`；`global_route`→`route_early_global`；`timeDesign -preCTS`→`time_design -pre_cts`。完整对照见公众号「LUI/CUI 速查表」长文。

## dbGet/dbSet 速查扩充

精选高频查询（吾爱IC dbGet 合集 + ExASIC 心得，均在既有知识卡基础上增量）：

```tcl
# 摆放状态分类
dbGet [dbGet -p top.insts.pStatus unplaced].name   ;# placed/fixed/cover/softfixed 同理
# dont touch / size only
dbGet [dbGet -p top.insts.dontTouch true -p].name
dbSet [dbGetInstByName $inst].dontTouch sizeOk     ;# dontTouch→sizeOk 允许换驱动
# multibit 控制
dbSet [dbGetInstByName $inst].dontSplitMultibit 1  ;# 防拆分(debanking)
dbSet [dbGetInstByName $inst].dontMergeMultibit 1  ;# 防合并(banking)
# NDR 与 route rule
dbGet head.rules.name                              ;# 列出全部 NDR
dbGet [dbGet -p top.nets.name <net>].rule.name     ;# 查某 net 的 route rule
# blockage / halo
select_obj [dbGet top.fplan.pBlkgs.type hard -p]
dbGet top.fplan.rBlkgs.shapes.rect
dbGet [dbGet -p2 top.insts.cell.subClass block*].pHaloTop   ;# rHaloSideSize/rHaloBotLayer 同理
# tie cell 完整性检查（应返回 0x0）
dbGet top.insts.instTerms.isTieHi 1
dbGet top.insts.instTerms.isTieLo 1
# 设计进度状态
dbGet top.statusIoPlaced / statusPlaced / statusClockSynthesized / statusRouted / statusRCExtracted
# net 操作
dbSet [dbGet -p top.nets.name <net>].wires.status fixed     ;# ROUTED→FIXED 锁线
dbGet [dbGet -p top.nets.isClock 1].name                    ;# 全部时钟 net（须先 timeDesign）
# 物理单元 / spare / PG
dbGet [dbGet -p top.insts.isPhysOnly 1].name
dbGet [dbGet -p top.insts.isSpareGate 1].name
dbGet [dbGet top.insts.name $inst -p].pgInstTerms.name
# 高亮（ExASIC）
highlight [dbGet -p2 -regexp top.insts.cell.name {^NOR2X.*}] -color #0000ff
```
- dbGet 三段式调用：`dbGet 对象.属性 [-if 条件] [-p|-p2] [-regexp]`；`-p` 按值取指针、`-p2` 两级指针跳转（选 inst→cell）。批量场景远胜 GUI（sheratonhq 实战文）。
- 查 CCOpt  clustering 阶段插入的 buffer：名字带 ccd/cci/ccl/ccf 字样，可 `dbGet top.insts.name *cc*` 过滤（CSDN get_db 使用方法）。

## Hold 修复全流程策略

按阶段分层（公众号「Hold 违例救援手册」+ lpqz CTS 高频问题 + CSDN postCTS 避坑，交叉一致）：

1. **Pre-CTS 提前布防**（此时无 skew，应只有很小 hold 违例；大违例先查 `set_clock_uncertainty -hold` 和硬宏 timing model）：
   ```tcl
   timeDesign -prePlace -hold                        ;# 早期 hold 分析
   createPlaceBlockage -type soft ...                ;# soft blockage 包裹 hard macro 预留 buffer 空间
   setOptMode -opt_max_density 0.85                  ;# CUI: set_db place_global_max_density 0.85
   specifyCellPad DFFX1 5                            ;# 特定 cell 加 padding（修 hold 前 deleteCellPad 删掉！）
   setPlaceMode -place_global_clock_gate_aware 1
   ```
2. **CTS 阶段**：skew 出现会放大 hold 违例（正常现象）；useful skew 修 setup 会加剧 hold——用 `set_ccopt_property auto_limit_insertion_delay_factor <v>` 限制；个别 pin 禁 skew：`set_ccopt_property schedule off -pin <pinName>`。CCOpt 可在 CTS 阶段直接修 hold：`set_ccopt_property hold_fixing_enable true` + `hold_fixing_mode both|hold_only` + `hold_fixing_slack_threshold 0.03~0.05` + `hold_fixing_cells {DEL...}` + `hold_fixing_max_delay_cells <N>`（防面积失控，建议 ≤ 触发器总数 5%~10%——lpqz 经验，单一来源）。
3. **修复前检查清单**：有无足够空间放 hold buffer；setup 现状（修后对比）；SDC hold margin；异步域 false_path；delay/buffer cell 是否被 dont_use 挡住（`set_dont_use [get_lib_cells *DLY*] false` 放行）；hold dominant view 是否 active。
4. **执行与调试**：
   ```tcl
   setOptMode -opt_hold_cells {BUF...}               ;# 指定 hold 修复 cell，优先 HVT（漏电小延时大）
   setOptMode -opt_hold_target_slack 0.005           ;# over-constrain 留 margin
   setOptMode -opt_hold_ignore_path_groups {in2reg reg2out in2out}   ;# 不碰 IO 路径
   optDesign -postRoute -setup -hold
   optDesign -holdVioData hold_rpt                   ;# 生成 top50 hold 违例三件套(.txt/.csv/Detailed.txt)
   selectInst *PHC*                                  ;# 查看插入的 hold 修复 cell
   ```
   修不好时开 `setOptMode -opt_verbose true` 看日志原因。
5. **修过头排查**（buffer 插太多）：delay cell 被 dont_use？OCV derate 太离谱？clock skew 太大（修 skew 比堆 buffer 管用）？target_slack 太正？uncertainty 太悲观？`setAnalysisMode -cppr both` 开了没？
6. **保护 setup 的护栏**：`setOptMode -opt_hold_allow_setup_tns_degradation false`；setup margin 不够时先 over-constrain setup（`group_path` + `setPathGroupOptions -slackAdjustment -0.5 -late` + `optDesign -postCTS -incr`）再修 hold。

## Floorplan macro 摆放经验

- 核心原则（集成电路设计及EDA教程 + 2048/CSDN mix-place 笔记 + Yodalee，多来源一致）：大 macro 贴边贴角、出 pin 方向朝 core 内部；靠近对应 IO pad；macro 间留布线通道（相邻边界 pin 多则通道加宽）；std cell 区域保持连续、宽高比近 1；避免十字形摆放；电源网络预留足够空间；模拟 IP 与数字逻辑留隔离距离。
- Halo 经验值（Yodalee）：placement halo 一般 1μm、routing halo 0.5μm；两 macro 很近时 placement halo 填满缝隙；**macro 带 power ring 时 placement halo 必须把 ring 包进去**，否则 Innovus 会在 ring 下面摆 cell，绕线时易出 DRC/时序问题。命令：`addHaloToBlock {1 1 1 1} <macros>`（或 GUI Floorplan→Edit Halo）。
- follow pin 陷阱：能放 std cell 的地方就会长 follow pin——placement halo 内的缝隙会长出短 follow pin 甚至摆进 cell，需检查清理（Yodalee）。
- 摆完固定：`set_instance_placement_status -all_hard_macros -status fixed`（CUI）/ `dbSet ...pStatus fixed`；自动 Place Macro 会挪动 IO pad，IO 须先 fixed（Yodalee）。
- 质量检查清单（CSDN 布图规划实战）：利用率与布线余量、macro 数据流方向与 pin access（`report_pin_access`）、通道间距、PG ring/stripe 是否满足 IR drop 目标、IO 路径、密度热点与 blockage、时钟顶层通道预留、region/fence 约束、数模隔离、各金属层资源冲突。
- 早期评估：floorplan 阶段即可 `global_route` 预布看拥塞热点；`early_pg_check`/早期 IR drop 找供电死角（hqwc 实操复盘）。

## 时序报告解读与 Tempus 签核衔接

- **Innovus timing report 要点**（CSDN DevPress 解析）：C 家引入 Leading Edge（周期内第一个跳变沿）/ Trailing Edge（第二次跳变沿）概念，≠ Rising/Falling edge；Phase Shift = (CE−LE)−(C1−L1)，无 multicycle 时等于周期。Setup 公式：Slack = Require − Arrival；Require = Capture Edge + Network latency − Tsetup − uncertainty。
- **POCV/SOCV 报告**（DevPress POCV 解析）：Path delay value = Path mean ± 3×Path sensit（setup 取 +、hold 取 −）；Path mean 为各级 Incr mean 累加，Path sensit 为各级 sensit 的 RSS；某 cell corner 值很大但对整 path 贡献可能很小，看 Value 不看 Corner。CPPR 不再是简单的 launch/capture 公共点 arrival 之差。
- **GBA vs PBA**：GBA 全芯片快速保守（fanout 点 worst slew 合并），PBA 逐路径重推精确 slew、可追回 5~15% 悲观度——标准打法：GBA 全量，PBA 只跑最接近违例的少数路径（embeddedroad STA 综述）。
- **Innovus↔Tempus ECO 握手**（DeepChip DAC'19 用户证言 + 既有 signoffOptDesign 条目印证）：从 Innovus 内发起 signoff timing → Tempus 算时序给 ECO 建议 → Innovus 实现 ECO 并 ecoRoute → 回送 Tempus 复验，可多轮迭代无需单独开 Tempus；两工具共享数据模型与命令格式（同 set_analysis_view/read_spef/update_timing 语法），ECO 传递无格式损耗。Tempus 签核输入：netlist + DEF + Quantus SPEF（每 corner 一份）+ lib + SDC，`set_analysis_view` 激活后 `update_timing` → `report_timing -late/-early`。

## Filler cell 与收尾 DRC 坑

- **add_fillers 引入 M1 DRC**（EDAboard 2026-11 帖，社区讨论中未定论）：布线后插 filler 报 0 gap 但带出约 77 个 M1 short/spacing 违例（filler pin 与已布线相交）；`set_db add_fillers_with_drc false` 可消 DRC 但留下 gap。排查方向：隔离涉事 filler master 对比邻近 cell 的 M1 几何（特定 master/方向/边界触发）；检查是否本不该允许 M1 信号布线（metal stack 假设问题）。变通打法：布线前先插大尺寸 filler、布线后补小尺寸，或接受部分 gap 交由 metal fill 兜底。
- filler/endcap/tapcell 属于 physical only cell，用 `dbGet [dbGet -p top.insts.isPhysOnly 1].name` 可全量列出核查。

## 关键坑速查

1. `routeDesign` 会把时钟网 FIXED→ROUTED；时钟不想被动先 `-routeDesignFixClockNets true`。
2. `optDesign -postRoute` 默认不修 hold；`-drv` 默认不修 fanout（需 `-fixFanoutLoad true`）。
3. `set_ccopt_property target_max_trans 100` 这类裸数字按库时间单位解释，务必写 `100ps`。
4. CTS 后忘记 `set_propagated_clock [all_clocks]` → 时序报告全是 ideal clock 假象。
5. `-file` 形式的 `create_ccopt_clock_tree_spec` 只写文件不执行，须 source。
6. NDR 是软约束；ECO 会抹掉非 fixed 手工线。
7. common UI 与 legacy 命令混用时注意同一开关的两套名字（如 `setExtractRCMode` vs `set_db extract_rc_*`），别设了一个查另一个。
8. `create_analysis_view` 只注册不算时序，漏了 `set_analysis_view` 激活 → 该 view 零分析且不报错。
9. `verify_drc` 不查天线；收尾必须单独 `verify_antenna`，否则 signoff 前 antenna 违例集中爆发。
10. IMPSP-9099/9100 别用 `-place_design_floorplan_mode true` 硬绕（原型模式不保证 legal），首选补 scan DEF 或 `-place_global_exp_allow_missing_scan_chain true`。
11. macro 带 power ring 时 placement halo 必须包住整个 ring，否则 std cell 摆进 ring 下方引发 DRC/时序连锁问题。
12. 一个 Innovus 会话只能跑一套 UI；`innovus -stylus` 进 CUI 后不可切回，`eval_legacy` 仅为过渡手段。

## 参考来源

- 微信公众号《Innovus系列·第二篇:Floorplan》（floorPlan -d 六值/defIn/placeSpareModule -util 陷阱/saveDesign）: http://mp.weixin.qq.com/s?__biz=MzUyMjk4MDI4MA==&mid=2247484614&idx=1&sn=54fbfbce013481b625dc455cad2fc93c&chksm=f82298c1ac8ab64bf23b08233430d60f89e6edde6eea5ae669fe9f963c9c75cb297fdccc877b#rd
- 微信公众号《Innovus系列·第三篇:电源规划 — addRing/addStripe/sroute》: http://mp.weixin.qq.com/s?__biz=MzUyMjk4MDI4MA==&mid=2247484620&idx=1&sn=00ffb48d908dde86c9a61a18e09646b3&chksm=f8b914dbc4ebc4f15d66c8d8fb0b326dde885e4333fad82b3c73c05da16c03591b3638308c5b#rd
- 微信公众号《Innovus系列·第五篇:CTS — clock_design CCOpt》（PODv2 入口命令、23.x/TCR 21.19 版本说明、set_propagated_clock）: http://mp.weixin.qq.com/s?__biz=MzUyMjk4MDI4MA==&mid=2247484635&idx=1&sn=0bb69841586356e99cecbbb3e15a59ae&chksm=f89b7d84e15f94eb6d9e167a0d722ed4e77001c8e5c073ddec4a55631408a946618ea21f3ed5#rd
- 微信公众号《Innovus系列·第七篇:布线(上)——routeDesign 与 NanoRoute 控制》（形态差异/NDR 两步链路/setNanoRouteMode 开关）: http://mp.weixin.qq.com/s?__biz=MzUyMjk4MDI4MA==&mid=2247484651&idx=1&sn=fef5cddaecda9b76ba4efc8dd67e6abb&chksm=f8041da7ca030e673165aa84a7c5bea9e918a1f0b727a55bab5f361d73c239e9351f0f93d812#rd
- 微信公众号《Innovus系列·第九篇:时序收敛全解》（optDesign 阶段默认行为/-drv 与 -incr 互斥/setOptMode 总开关/useful skew 16.1 起/ECO 收尾顺序）: http://mp.weixin.qq.com/s?__biz=MzUyMjk4MDI4MA==&mid=2247484691&idx=1&sn=42a808498914da8fb348c9321a1dd856&chksm=f8bc90ac48be6df603c1af8641b46bc08d50a2023cf03b4cf14215743c26cead8a459323cbf9#rd
- 微信公众号《Innovus Useful Skew 实战》（opt_skew_ccopt 三档、借用幅度限制、OCV 代价）: http://mp.weixin.qq.com/s?__biz=MzY4NTQ3ODQ1OA==&mid=2247483686&idx=1&sn=c7899a392c614b29e9e0aaa3c865f310&chksm=f24fdf7d3901b6b6c1f170dcc7d08e4ef8e2955853298e443baf2b9d54392387cf687c0bb261#rd
- pdVerse《Clock tree synthesis readiness》（K-05/K-06：target 单位陷阱、spec -file 语义，标注对照 Innovus Legacy TCR 校验）: https://pdverse.net/innovus/chapter-8?from=learn-path-physical-design
- Cornell ECE 6745 Lab 8: Commercial Block Flow（legacy 全流程参考脚本：init_*/floorPlan/place_opt_design/ccopt/routeDesign/streamOut）: https://cornell-ece6745.github.io/ece6745-mkdocs/ece6745-lab8
- GitHub dinokev6/Cadence-Notes Wiki: Innovus（init_* OA 变量、addStripe 参数、usefulSkew 提示）: https://github.com/dinokev6/Cadence-Notes/wiki/Innovus
- GitHub zhang3x7/innovus_command（ecoDesign/ecoPlace/ecoRoute ECO 脚本骨架、metal fill signoff）: https://github.com/zhang3x7/innovus_command/blob/main/basic_innovus_command.md
- jimwang99 INNOVUS Training Notes（pre/postmask ECO、signoffOptDesign 与 Tempus 联动、输出命令清单）: https://jimwang99.github.io/posts/chip-design/innovus-training-notes/（旧 /posts/notes/ 路径已 301 重定向至此，2026-11-22 更新）
- CSDN《Innovus 时序优化完全指南》（optDesign 分步修 setup/hold 策略）: https://blog.csdn.net/zero_lz_/article/details/159786507
- 云恒制造转载《十条消除 DRC 和 Antenna 的方法》（editDeleteViolations + ecoRoute 实战套路）: https://www.yhzz.com.cn/a/10478.html
- 2026-11-14 增量补充（绕线屏蔽）：拾陆楼《ICC2与INNOVUS命令对照表》（setAttribute -net -skip_routing true）: https://ic16thfloor.blog.csdn.net/article/details/131391972
- 2026-11-14 增量补充（绕线屏蔽）：CSDN LOVEQwei《dbget/innovus常用的命令》（dbSet selected.hinst.hnets.net.skipRouting、macro 区域删信号线脚本）: https://blog.csdn.net/LOVEQwei/article/details/155812973
- 2026-11-14 增量补充（绕线屏蔽）：腾讯云《innovus dbGet 一文打尽》（skiproutesOnHmsNets proc）: https://developer.cloud.tencent.com/article/1762493
- 2026-11-14 增量补充（绕线屏蔽）：jimwang99 INNOVUS Training Notes（setNanoRouteMode -envMacroObsAsRoutingBlockage）: https://jimwang99.github.io/posts/chip-design/innovus-training-notes/（旧路径 /posts/notes/ 已 301 重定向至此）
- 2026-11-14 增量补充（LEF 导出）：CSDN《知否？知否？Block PD应该提交哪些数据?》（write_lef_abstract -5.8 -stripePin -PGPinLayers、ETM/latency/netlist/DEF/SPEF 交付清单）: https://blog.csdn.net/weixin_35043838/article/details/112685265
- 2026-11-14 增量补充（LEF 导出）：腾讯云 ExASIC《【Innovus】记录后端的一些小心得》（tech LEF 需含 OVERLAP 层定义、write_lef_abstract 实例）: https://cloud.tencent.cn/developer/article/2187397
- 2026-11-14 增量补充（LEF 导出）：ICCircle《innovus apr完成后如何提取lef和lib》（do_extract_model 提 max/min lib 完整示例）: https://iccircle.com/column?id=441
- 2026-11-14 增量补充（LEF 导出）：Medium《Dummy LEF generation》（dummy LEF 并行周期打法，单一来源，未交叉验证）: https://medium.com/@anneshabaruah/dummy-lef-generation-c7c02249d5e1 ⚠️ 无法验证（2026-11-15 两轮抓取 fetch failed；2026-11-22 第三轮复检仍 fetch failed，未拿到正文；搜索引擎摘要显示文章仍在线，判定为站点常态反爬而非删除。结论本身仍属单一来源，未交叉验证；同主题 write_lef_abstract 链路已由下方 R2 替代来源覆盖）
- 替代来源（2026-11-15 补，R2）：公众号《知否？知否？Block PD 应该提交哪些数据？》（dummy LEF 同一命令链路的权威说明：write_lef_abstract -5.8 -stripePin -PGPinLayers/-specifyTopLayer 参数、抽象必须含 PG pin、与 ETM/DEF/SPEF 交付项的关系）: http://mp.weixin.qq.com/s?__biz=MzI1MzAyNTA1Mg==&mid=2652113637&idx=1&sn=8e9b19c628d42fed821fcb44cf0d3c01&chksm=f34433e7c727328f5ee7a0253daf55e018041db3d27299725bf8d7b74ca6ac7e9c47a55670a3#rd
- 2026-11-14 第二轮增量（报错排查）：CSDN 吾爱IC《Innovus place报错案例 IMPSP-9099/9100 三种解决方案》: https://blog.csdn.net/weixin_37584728/article/details/143920827
- 2026-11-14 第二轮增量（报错排查）：Cadence 官方社区论坛《ERROR: (IMPSP-9099)…》（官方论坛帖，含 floorplan_mode 误用纠正）: https://community.cadence.com/cadence_technology_forums/f/digital-implementation/57299/error-impsp-9099-scan-chains-exist-in-this-design-but-are-not-defined-for-xx-flops
- 2026-11-14 第二轮增量（报错排查）：CSDN 拾陆楼《innovus: IMPSP-190 利用率超标,place中断问题》: https://blog.csdn.net/m0_61544122/article/details/132356963
- 2026-11-14 第二轮增量（报错排查）：公众号 数字后端物理设计知识库《跑了一夜的 flow 被一个 error 截胡？Innovus/PT/RedHawk 强行续跑全攻略》（set_message/-on_error/suppressMessage/setMessageLimit）: http://mp.weixin.qq.com/s?__biz=MzI3MTU4MDk1OQ==&mid=2247484948&idx=1&sn=ff66778f5b446cc043a4dd6e791ca6a6&chksm=ea0440ec65e1c4cf00dfadd3497f2eae1a33d6dd5c07f44dd54da03a187b81e24331ecc33275#rd
- 2026-11-14 第二轮增量（MMMC）：优快云转载《Cadence Innovus各阶段核心命令详解与实战避坑指南》（view_definition 骨架、setup/hold corner 搭配）: https://blog.youkuaiyun.com/weixin_33924312/article/details/94182829 ⚠️ 链接失效(2026-11-15，2026-11-22 复核仍 403 Forbidden)（该域名已转为建站/域名服务站点，原文章 301 跳转到站点首页、正文不可达；保留原条目以备回溯，替代来源见下一行 R2 条目）
- 替代来源（2026-11-15 补，R2）：本卡已收录的同主题可达来源 —— pdVerse《Creating an analysis view vs activating it》（create_analysis_view 与 set_analysis_view 的分工、view 骨架示例）: https://pdverse.net/prepsprint/mmmc/create-vs-activate-analysis-view ；Digital System Design《MMMC file setup for PnR using INNOVUS》（create_rc_corner/create_library_set/create_delay_corner/create_analysis_view 完整 view 文件）: https://digitalsystemdesign.in/mmmc-file-setup-for-pnr-using-innovus
- 2026-11-14 第二轮增量（MMMC）：pdVerse《Create vs activate analysis view》（只建不激活零分析、选择性激活省运行时）: https://pdverse.net/prepsprint/mmmc/create-vs-activate-analysis-view
- 2026-11-14 第二轮增量（MMMC）：Digital System Design《MMMC file setup for PnR using INNOVUS》（MMMC Browser 与 view 文件完整示例）: https://digitalsystemdesign.in/mmmc-file-setup-for-pnr-using-innovus
- 2026-11-14 第二轮增量（拥塞）：CSDN zero_lz_《Innovus 中解决 Congestion 的常用方法》: https://blog.csdn.net/zero_lz_/article/details/159967355
- 2026-11-14 第二轮增量（拥塞）：CSDN Jony_M《学习笔记_innovus_congestion》（global_route 预评估、reportCongestion、overflow<1%）: https://blog.csdn.net/Jony_M/article/details/161290084
- 2026-11-14 第二轮增量（拥塞）：DAMO 开发者矩阵《用Placement Blockage解决Innovus中的拥塞问题》（分层分级 blockage 策略与收敛复查）: https://damodev.csdn.net/6aa3cbbc1a35784c8420f37e.html
- 2026-11-14 第二轮增量（DRC/天线）：公众号 Innovus 系列《第八篇:布线(下)——SI 感知、天线修复与 via 治理》（两阶段天线修复、verify_antenna、两遍走技巧、shield/sroute 配合）: http://mp.weixin.qq.com/s?__biz=MzUyMjk4MDI4MA==&mid=2247484664&idx=1&sn=6c2be8b0d4ba12079c47852cce2be008&chksm=f8c71e945fd561cbe4a06c7556d8eb698abccd66c1c9aaa53bb2ae5126c069d4c58bada5e364#rd
- 2026-11-14 第二轮增量（DRC/天线）：公众号 吾爱IC社区《手把手教你分析解决Innovus DRC Violation 和Antenna Effect Violation》（short 定位高亮、搬 cell+ecoRoute、批量天线自动修复）: http://mp.weixin.qq.com/s?__biz=MzU5NzQ1NDI5Nw==&mid=2247494580&idx=1&sn=74b02e63910b186f2956a055dd750f5b&chksm=ff9d7cc2204fd2572afea1e319235fcd84a1abf65be3bed46fe34590c9aec43b28ff09563606#rd
- 2026-11-14 第二轮增量（DRC/天线）：21IC《总结了十条消除DRC和Antenna的方法》（七步套路完整版）: https://www.21ic.com/a/911319.html
- 2026-11-14 第二轮增量（DRC/手工修线）：ICCircle《innovus中如何手动拉线及常用快捷键》（attachDiode、关实时DRC、dangling wire 处理）: https://iccircle.com/column?id=16
- 2026-11-14 第二轮增量（DRC/multi-pattern）：公众号 集成电路设计及EDA教程《Multi pattern工艺修复DRC技巧》（dbGet/dbSet selected.mask/topMask/botMask）: http://mp.weixin.qq.com/s?__biz=MzIyMjc3MDU5Mw==&mid=2247492952&idx=2&sn=c4dcc6a345747168fa751ca1683ae571&chksm=e91fb70a6151662cec6aaf0ee8e74252f83c1cb777b808ae3ffc8f29978f398aa1930d216a54#rd
- 2026-11-14 第二轮增量（short 修复）：lpqz《数字IC后端PR short修复实战：Innovus与ICC2自动化ECO指南》及续篇（修前 checkpoint、场景速查表）: http://www.lpqz.cn/news/179543 , http://www.lpqz.cn/news/190178
- 2026-11-14 第二轮增量（CUI 迁移）：公众号 数字后端物理设计知识库《Innovus 全流程常用命令速查表(LUI/CUI 对照)》: http://mp.weixin.qq.com/s?__biz=MzI3MTU4MDk1OQ==&mid=2247485050&idx=1&sn=342c87a04a25939e9abbf63933cd3d3a&chksm=ea48aea864d89d2c11cf01f7cae1ada1c0e135c521f51f11e14050f746dd01a0ac51decd8cef#rd
- 2026-11-14 第二轮增量（CUI 迁移）：公众号 同号《setPlaceMode 还是 set_db?Innovus 两套 UI 别再混着用》（会话单 UI、对象名映射、迁移三工具）: http://mp.weixin.qq.com/s?__biz=MzI3MTU4MDk1OQ==&mid=2247485267&idx=1&sn=3bde60bfc86601459d5bcd22fb6f3aac&chksm=ea125d3489b4afed8c6c91ba873fe14f5c0186a95160e90b7fade6ac379d994ea4e7aaa61b57#rd
- 2026-11-14 第二轮增量（CUI 迁移）：GitHub StanfordAHA/garnet issue #355（eval_legacy 临时定位、get_common_ui_map 实例）: https://github.com/StanfordAHA/garnet/issues/355
- 2026-11-14 第二轮增量（CUI 迁移）：CSDN《get_db的使用方法(2)》（get_db/set_db 替代 dbGet/dbSet、链式过滤）: https://blog.csdn.net/weixin_48518726/article/details/145861087
- 2026-11-14 第二轮增量（dbGet）：公众号 吾爱IC社区《Innovus dbGet常用命令合集》（pStatus/dontTouch/NDR/halo/tie/状态查询全集）: http://mp.weixin.qq.com/s?__biz=MzU5NzQ1NDI5Nw==&mid=2247484702&idx=1&sn=92db53c5d03914c9dedd13c61dfcab3b&chksm=ff92b13579b676ed2f4db63bf9027cb56d11a64e253c852e89601ba43a180ad32fc0a69b6f5f#rd
- 2026-11-14 第二轮增量（dbGet）：ICCircle《innovus中的dont touch与size only》: https://iccircle.com/column?id=8
- 2026-11-14 第二轮增量（Hold）：公众号《Innovus Hold 违例"救援手册"——从诊断到修复》（pre-CTS 布防/修复前清单/holdVioData/修过头排查）: http://mp.weixin.qq.com/s?__biz=MzYzMjkzNTM3Nw==&mid=2247484056&idx=1&sn=bcf5ff7eea33eb95ef9ab67211c32e78&chksm=f1f8afedcea73e4ae2da464dbe0e3e6cc48ad311831828a74f2740983810988baf4d6a174958#rd
- 2026-11-14 第二轮增量（Hold）：lpqz《Innovus时钟树综合CTS五大高频问题与TCL脚本实战》（ccopt hold_fixing_* 属性组，单一来源）: http://www.lpqz.cn/news/129062
- 2026-11-14 第二轮增量（Hold/postCTS）：CSDN zero_lz_《PostCTS阶段的optDesign配置与避坑指南》: https://blog.csdn.net/zero_lz_/article/details/159687576
- 2026-11-14 第二轮增量（DRV）：CSDN zero_lz_《Innovus DRV 修复完全指南》（detailDrvFailureReason、失败原因对照表、先DRV后timing）: https://blog.csdn.net/zero_lz_/article/details/159788377
- 2026-11-14 第二轮增量（Floorplan）：公众号 集成电路设计及EDA教程《Innovus教程-Flow系列-摆放宏单元》（边缘摆放四原则、mix placer 提示）: http://mp.weixin.qq.com/s?__biz=MzIyMjc3MDU5Mw==&mid=2247488189&idx=1&sn=5ef16528844365b5fe08b047114e4590&chksm=e9ecf42eb39e321b9f82d03edcf0e255575f896579d2233091eb528a6978d88826af60a10d75#rd
- 2026-11-14 第二轮增量（Floorplan）：Yodalee's Note《INNOVUS Floorplan》（halo 经验值 1μm/0.5μm、power ring 必须包进 halo、follow pin 陷阱）: https://yodalee.me/2026/06/aprfloorplan/
- 2026-11-14 第二轮增量（Floorplan）：CSDN《数字后端布图规划实战:Innovus宏单元摆放与电源网络设计要点》（质量检查清单、症状-原因速查表）: https://blog.csdn.net/weixin_26775679/article/details/164580573
- 2026-11-14 第二轮增量（时序报告）：CSDN DevPress《ICC&Innovus Timing Report解析》（Leading/Trailing Edge、Phase Shift 公式）: https://devpress.csdn.net/v1/article/detail/116292602 → https://2048ai.net/6822ffc7a5baf817cf4af61e.html（2026-11-22 复核：devpress 已 301 迁移至 2048 AI 社区，正文同主题可达，新 URL 已 WebFetch 验证）
- 2026-11-14 第二轮增量（时序报告）：CSDN DevPress《POCV/SOCV 时序报告解析》（mean±3σ、RSS、CPPR 差异）: https://devpress.csdn.net/v1/article/detail/131643706 → https://2048ai.net/6822ffd3a5baf817cf4af643.html（2026-11-22 复核：devpress 已 301 迁移至 2048 AI 社区，正文同主题可达，新 URL 已 WebFetch 验证）
- 2026-11-14 第二轮增量（签核衔接）：SiliconPath《Cadence Tempus》（Tempus flow 与 Quantus SPEF、report_timing -late/-early）: https://siliconpath.in/learn/static-timing-analysis/cadence-tempus
- 2026-11-14 第二轮增量（签核衔接）：DeepChip DAC'19《Cadence Tempus fast ECOs》（Innovus↔Tempus ECO 握手流、用户证言）: https://deepchip.com/items/dac19-08b.html
- 2026-11-14 第二轮增量（STA 通用）：EmbeddedRoad《STA: PrimeTime/Tempus》（GBA vs PBA 5~15% 悲观度、增量时序更新）: https://embeddedroad.com/branches/digital-electronics/digital-electronics-static-timing-analysis-sta-primetime-tempus
- 2026-11-14 第二轮增量（Filler 坑）：EDAboard《Innovus: Filler Cell Insertion Causes M1 DRC Violations After Routing》（add_fillers_with_drc、master 隔离排查，社区讨论未定论）: https://www.edaboard.com/threads/innovus-filler-cell-insertion-causes-m1-drc-violations-after-routing.418427/

> 版本与出处说明：CCOpt 属性语法参考 TCR 21.19；`clock_design`/`clock_opt_design` 为 23.x PODv2 命令（TCR 21.19 未收录，以 23.x 官方文档为准）；useful skew postRoute 集成起点 16.1 来自公众号文章转述手册。Cadence 官方 TCR/UG 需 support 账号访问，检索路径：Cadence Support → Innovus Documentation → Text Command Reference / User Guide。
