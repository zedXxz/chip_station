# Skipper 知识卡

**软件功能标注：Synopsys Skipper（功能：面向超大规模版图数据库的查看与编辑平台，用于 chip-finishing 收尾阶段——GDSII/OASIS/.gz 高速读写、版图编辑、LVL 层次对比、在线 DRC/LVS/PE、DRC 结果反标（对接 Argus PVE）、IP merge、trace net & short、PAD 信息报告）**

> 整理日期：2026-10-25（2026-11-14 增量刷新：来源链接体检，2 条微信公众号链接标注访问受限并补替代来源）（2026-11-15 来源体检轮：6 条来源复核，4 条可达；2 条公众号链接复检仍被拦，标注续期，正文无变更）（2026-11-22 第 3 轮定期刷新·来源体检轮：6 条来源复核，5 条可达；「启动和定制化(1)」第三轮复检恢复可达、移除"无法验证"标注，「GUI 全解析(idx=2)」第三轮仍被微信风控拦截、标注续期；正文命令无实质变更）

## 两种运行模式

| 模式 | 命令 | 用途 |
|---|---|---|
| GUI | `skipper`（带终端）/ `skipper -noterm`（不带终端） | 交互式查看与编辑 |
| 只读查看器 | `skipper -viewer` | 禁止编辑 |
| 批处理 | `ski-db` 交互 / `ski-db run.tcl` 执行脚本 | 无 GUI 自动化；`-cmdout` 开启命令日志 |

## 常用启动参数

- `-i FILE1.gds` 打开版图；`-dispCell CELL` 启动即显示指定单元
- `-type1Tech / -type1Disp` 加载工艺与显示文件；`-skiDisp` 加载自定义显示文件（不与 type1/2 同用）
- `-layerMap` 4 列层映射文件（layerNo1/dataType1/layerNo2/dataType2），配 `-mappedOnly` 只加载映射层
- `-drcResult resultFile` 直接载入 ASCII DRC 结果（可多次指定）
- `-dbPrecision` 精度（DBU/μm：100~25000）；`-init init.tcl` 预加载脚本；`-waitLicense N` 排队等 license

## GUI 核心组件（版图导入后才出现五大窗口）

- **Layout Design Window**：主画布；**Layers 图层面板**：显隐/可选/配色；**Library Browser**：层次树；**Cell Search List**：支持通配符 `*` 搜索 cell；**World View**：全局缩略导航
- **Select Filter**：按对象类型过滤选择（Instance/Text/Path/Polygon/Rectangle/Circle）——密集 bump 阵列只勾 Instance 防误选；批量清 label 只勾 Text
- **Gravity 吸附**：Vertex/Edge/Center/Center Line/Mid-Point/Aperture 六种
- **坐标栏可输入跳转**：输入 X,Y 回车即平移到该点并打 marker，适合 bump vs ball 坐标核对
- **Detail 显示过滤**：大版图卡顿时 Filter 调 3~5 或切 Fast 档，抠细节再回 Best

## 层操作要点

- `.layers` / `.layergroup` 可导出/导入，建议纳入版本管理统一团队显示
- **Delete selected layers 不可 undo**，操作前先另存库
- System layers 10 层专用于 DRC/LVL 高亮，不要拿来画版图

## Cell 检查与库体检

- Cells Dock 层次树中**红色 = undefined cell**（LVS/DRC 前必清项）；`Mark Cell` 打标记便于复盘
- **Summarize Lib**：拿到外部 GDS 第一件事——检查 precision/unit、undefined cells、空 cell，可提前拦截坐标缩放与层次缺失问题

## 扩展机制

- 启动时按优先级 source `gui_ext.tcl`：`$SKI_EXT_PATH` > `$HOME/.skipper/ext` > `$INSTALL_PATH/.../conf/library`
- 编辑操作自动记录到 `~/.skipper/cmd/cmds.tcl`（ski-db 需 `-cmdout`），可回放复用
- `tool_box.tcl` + `skiExt -add` 可自建带参数表单的团队工具箱（参数类型 VT_STR/VT_LAYER/VT_BOX 等）

## 参考来源
- 微信公众号《Skipper 版图—GUI 全解析（工具栏/图层面板/Cell Dock/Summarize）》: http://mp.weixin.qq.com/s?__biz=MzUyMDM0NTg0Mg==&mid=2247485498&idx=2&sn=b480a77c22ddf0bc2e2246298248f948 ⚠️ 无法验证（微信风控拦截"环境异常"，2026-11-14 两轮抓取均被拦；搜索缓存显示文章仍在线，微信客户端内可正常打开；2026-11-15 复检仍被拦，而同日其他公众号共 16 条链接均正常抓取 → 判定为该文自身受限概率上升，非抓取环境问题；2026-11-22 第三轮复检仍被拦，而同批「启动和定制化(1)」等公众号链接已恢复可达 → 确认该文自身受限、非环境波动。按上轮预案转"存档方案"：正文要点（GUI 五大窗口/Select Filter/Gravity/层操作/Cell 检查）已由下方 2 条 R2 替代来源及卡内正文覆盖，不再重复补来源，保留原条目以备回溯）
- 微信公众号《Skipper 版图—启动和定制化(1)》（安装/参数/gui_ext.tcl/工具箱）: http://mp.weixin.qq.com/s?__biz=MzUyMDM0NTg0Mg==&mid=2247485498&idx=1&sn=453e25d5d12c7410ae59ec218cc777f4（2026-11-14/15 曾被微信风控拦截标"无法验证"；2026-11-22 第三轮复检恢复可达，已取到《Skipper 版图—启动和定制化（1）》完整正文，覆盖两种运行模式、启动参数速查、gui_ext.tcl 三级优先级、tool_box.tcl 参数类型表，与卡内各节一致，移除标注）
- CSDN《Synopsys Skipper 核心功能与使用指南》: https://xiaoyudetianxia.blog.csdn.net/article/details/156144583
- CSDN 文库《Skipper 查看 DRC/LVS 结果流程》: https://wenku.csdn.net/answer/1j22mah3jafe
- 替代来源（2026-11-14 补，R2）：CSDN《如何使用Skipper工具命令实现脚本化》（ski-db/db 命令/dbImport/dbExport/dbIPMerge）: https://blog.csdn.net/kobayashiyou/article/details/126096146
- 替代来源（2026-11-14 补，R2）：博客园 YEUNGCHIE《Skipper & Tcl 笔记》（dbImport/dbLibGet/dbCellGet/ski-flashlvl 快速 LVL）: https://www.cnblogs.com/yeungchie/p/15898202.html
