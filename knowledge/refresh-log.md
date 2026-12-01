# 芯站知识库刷新日志

> 本日志由每周定时刷新任务追加维护，只增不改。规则见 refresh-policy.md 第 5 节。

## 2026-11-14 20:55 刷新记录
- 结果：SUCCESS（机制初始化 + 冒烟验证，非正式刷新轮）
- 逐卡状态：未执行逐卡刷新（机制建立日）；抽查 innovus.md 来源 2 条：pdVerse OK（一次可达）、Cornell ECE6745（首次超时，重试 1 次后可达——验证了重试规则有效性）
- 新增/修改条目摘要：新建 refresh-policy.md（刷新策略配置）；创建系统自动化「芯站知识库每周刷新」（每周日 09:00）；本日志建档
- 失效链接处置：无
- 遗留问题：Cornell 链接偶发超时，下轮正式刷新时重点复核；其余 4 张卡（calibre/skipper/shell/python-tcl）将于 2026-11-15 09:00 首轮自动刷新

## 2026-11-14 20:55 刷新记录
- 结果：SUCCESS（首轮正式刷新，36 条来源全部体检完毕）
- 逐卡状态：innovus OK（13/13 链接可达，含 jimwang99 重定向 /posts/notes/→/posts/chip-design/ 已按新 URL 复核可达）/ calibre OK（6/6，Iowa State PDF 服务器正常返回 PDF）/ skipper OK（2/4 链接微信风控拦截，已标注+补 2 条替代来源）/ redhawk OK（1/4 微信风控拦截，已标注+补 1 条替代来源）/ shell OK（4/4）/ python-tcl OK（5/5，github.es 跳转 github.com 正常）
- 新增/修改条目摘要：无新增知识条目（R1 未触发：近 30 天仅 3 段相关对话，LEF 主题出现 2 次未达 ≥3 次门槛；R4 待办队列为空）；时效复核全部 SKIP（卡片整理日期 2026-10-25/11-14，距今 < 60 天）
- 失效链接处置：3 条微信公众号链接（skipper×2、redhawk×1）两轮抓取均被微信风控"环境异常"拦截，判定为"无法验证"而非确认失效——按不删除原则标注 `⚠️ 无法验证（微信风控拦截，2026-11-14）`；R2 补充替代来源：skipper +2（CSDN kobayashiyou 脚本化、博客园 yeungchie Tcl 笔记，均已验证可达）、redhawk +1（墨天轮 modb.pro RedHawk 输入数据简介，已验证可达）
- 遗留问题：①微信风控拦截可能为抓取环境所致，下轮复检若恢复可达则移除标注；②jimwang99 旧 URL 已重定向，下轮可直接更新为新 URL（/posts/chip-design/innovus-training-notes/）；③两张改动卡片卡头已加「整理日期 2026-10-25（2026-11-14 增量刷新）」标注

## 2026-11-14 21:10 刷新记录（手动增补轮）
- 结果：SUCCESS（用户对话中点名要求检索补充，按 R4 执行）
- 逐卡状态：innovus OK(+2节：宏/模拟 Pin 与绕线屏蔽、层次化 Block LEF 导出) / calibre OK(+1节：DRC 豁免 Waiver/Auto-Waivers) / 其余 4 卡本轮无改动（无匹配新主题）
- 新增/修改条目摘要：innovus +2 节（5 级绕线屏蔽方案含 skip_routing/envMacroObsAsRoutingBlockage/createRouteBlk/改 LEF/事后删线；write_lef_abstract 参数与 Block PD 交付清单）、calibre +1 节（RVE 交互豁免、calibre -waiver 批处理、used/unused waiver 与存档、顶层失配排查）；新增来源 11 条均已验证可达
- 失效链接处置：上轮 3 条微信链接本轮复检仍被风控拦截（2 条已复测，第 3 条同环境推断一致），维持"无法验证"标注不动
- 遗留问题：Medium dummy LEF、股吧 Auto Waiver 转载为单一来源已标注未交叉验证；jimwang99 引用已更新为重定向后新路径

## 2026-11-15 15:24 刷新记录
- 结果：SUCCESS（第 2 轮正式定期刷新，85 条来源全量体检；前两次执行被中断未落盘，本轮重跑完成）
- 逐卡状态：innovus OK（56 条逐条校验，54 条可达；1 条失效、1 条无法验证，均标注+补替代）/ calibre OK（9 条，8 条可达；1 条风控拦截标注+补替代）/ skipper OK（6 条，4 条可达；2 条公众号复检仍拦，标注续期）/ redhawk OK（5 条，4 条可达；1 条公众号复检仍拦，标注续期）/ shell OK（4/4 可达，无改动）/ python-tcl OK（5/5 可达，无改动）
- 新增/修改条目摘要：无新增知识条目。R1 未触发（近 30 天 conversation_search 命中 3 段对话：LEF 主题 2 次、SDC 主题 1 次，均 <3 次门槛，且 LEF/Pin 屏蔽主题已在 2026-11-14 建节覆盖）；R4 待办队列为空；时效复核全 SKIP（各卡整理日期 2026-10-25/11-14，距今 1~21 天 <60 天）。改动均为来源条目级：innovus 卡头加体检说明、calibre/skipper/redhawk 卡头加体检记录
- 失效链接处置：①确认失效 1 条——优快云 blog.youkuaiyun.com 已转为建站/域名服务站点，原 MMMC 命令详解文章 301 跳首页、正文不可达，标 ⚠️ 链接失效(2026-11-15)，R2 补同主题可达替代（pdVerse create-vs-activate、Digital System Design MMMC setup）；②无法验证 5 条——Medium《Dummy LEF generation》（两轮 fetch failed，搜索摘要显示仍在线，R2 补公众号《Block PD 应该提交哪些数据？》覆盖同一 write_lef_abstract 链路）、东财股吧《Calibre Auto Waiver介绍》（滑块风控，R2 指向卡内 CSDN 94929752）、skipper 2 条 + redhawk 1 条公众号（复检仍被拦，同日其他 16 条公众号链接均可达，判定为该文自身受限概率上升）。全部按"不删除原条目"原则保留
- 遗留问题：①3 条公众号（skipper×2、redhawk×1）连续两轮拦截，同日对照实验排除环境因素，若第三轮仍拦建议改用站内缓存或客户端截图存档替代；②Medium、东财两站反爬为常态，后续体检可降级为"摘要+搜索结果存在"判定，避免无谓重试；③dummy LEF 的"并行周期打法"仍缺可访问权威来源（现仅有搜索结果摘要），暂不写入正文；④各卡将在 2027-01 前后陆续进入 60 天时效复核期，届时需安排定向 WebSearch 核对版本与命令语法

## 2026-11-22 00:30 刷新记录
- 结果：SUCCESS（第 3 轮正式定期刷新，85 条来源全量体检；网络整体可用，未触发整轮失败；无卡片 FAIL）
- 逐卡状态：innovus OK（56 条来源全量校验，正文命令无实质变更；来源条目级改动：jimwang99 旧路径→新 URL、devpress 2 条 301→2048ai.net、youkuaiyun 失效标注续期、Medium 无法验证标注第三轮复检续期）/ calibre OK（9 条全可达；东财股吧第三轮恢复可达移除标注、R2 条目注明定位变化）/ skipper OK（6 条，5 可达；idx=1 恢复可达移除标注、idx=2 第三轮仍拦标注续期并转存档方案）/ redhawk OK（5 条全可达；公众号综述第三轮恢复可达移除标注）/ shell OK（4→6 条；linuxml 确认失效标注 + 补 2 条 R2 替代、卡头新增整理日期行）/ python-tcl OK（5/5 可达，无改动）
- 新增/修改条目摘要：无新增知识卡（R1 未触发：近 30 天仅 1 段对话、LEF/rectilinear 主题 1 次未达 ≥3 门槛且已被 2026-11-14 建节覆盖；R4 待办队列为空；时效复核全 SKIP，各卡整理日期 2026-10-25/11-14 距今 8~28 天 <60 天）。新增来源条目 2 条（shell R2 替代，双来源交叉验证命令语法一致）；修改来源条目 12 处（innovus 5 / calibre 2 / skipper 2 / redhawk 1 / shell 2）；卡头增量刷新 5 张（innovus/calibre/skipper/redhawk/shell）。README.md 与 agents/chip-station.md 表格本轮无新增卡片，未改。
- 失效链接处置：①本轮新确认失效 1 条——shell 卡 linuxml《grep、sed、awk 三剑客完全教程》因站点改版内容迁移（旧 /articles/ 并入 /cmd/ 命令页，原 URL 返回"关于/地址调整"页），标 ⚠️ 链接失效(2026-11-22)，按 R2 补 2 条同主题可达替代（datarekha 三剑客指南、CSDN DevPress《Linux 基础指令详解(下篇)》→ 2048ai.net，均 WebFetch 复核完整正文、命令语法交叉一致），保留原条目不删除。②恢复可达、移除"无法验证"标注 3 条——东财股吧《Calibre Auto Waiver介绍》、skipper 公众号「启动和定制化(1)」、redhawk 公众号《RedHawk PI 分析综述》，第三轮复检均返回完整正文且与卡内各节互相印证。③仍失效/无法验证、标注续期 3 条——youkuaiyun（复核仍 403 Forbidden）、Medium《Dummy LEF generation》（第三轮仍 fetch failed）、skipper「GUI 全解析(idx=2)」（第三轮仍被微信风控拦截，同批其他公众号已恢复→确认该文自身受限，按上轮预案转存档方案，正文要点由卡内+R2 覆盖，不再重复补来源）。④301 重定向更新 3 条——jimwang99 /posts/notes/→/posts/chip-design/、devpress 2 条→2048ai.net，均按新 URL WebFetch 复核同主题正文可达。⑤反爬误判澄清：curl 批量体检中 blog.csdn.net 主域 521、Cadence 论坛 403、EDAboard 403、deepchip 406、21ic 404、DeepWiki 429，逐条 WebFetch 复核均返回完整正文，判定为站点 UA 反爬而非失效，不作处理、不标注。⑥PDF 校验：Iowa State Calibre_guide.pdf curl 200 application/pdf 可达；EDN Taiwan Mentor 白皮书 WebFetch 返回 application/pdf 二进制响应（非失效），curl 直连 000 超时、GET 重试 1 次仍超时，按"可达但抓取环境受限"处理，不改卡、下轮用 Bash 下载复核。
- 遗留问题：①skipper 公众号 idx=2 连续三轮微信风控拦截，已转存档方案，后续恢复可达时再去标注；②Medium dummy LEF 结论仍单一来源未交叉验证、并行周期打法缺可访问权威来源，不写入正文；③devpress→2048ai.net、linuxml 站点改版导致的 URL 迁移，下轮留意新 URL 稳定性；④各卡 2027-01 前后陆续进入 60 天时效复核期，届时定向 WebSearch 核对版本与命令语法；⑤EDN Taiwan 白皮书 PDF curl 直连超时，下轮用 Bash 下载 + Read 复核。
