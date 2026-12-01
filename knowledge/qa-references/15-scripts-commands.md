# 15-scripts-commands · 脚本与命令参考

> 分类说明：dbGet/get_db、Tcl 教程、命令速查、LUI/CUI 对照、几何查询脚本。条目数 42。
> 摘要与要点来自《芯片后端问答参考来源汇总》的标题标注与引用问题上下文，未重新抓取原文；标 ⚠ 的条目引用前须实测。

### 1. 腾讯云开发者社区《innovus dbGet 一文打尽》

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbGet` `Innovus` `Tcl` `命令参考`
- **摘要**：技术博客资料，主题为「腾讯云开发者社区《innovus dbGet 一文打尽》」。原始汇总标注要点：dbu 取法 dbGet head.dbUnits、driver 取法 allTerms.isOutput。在问答汇总中被 6 个问题引用（Q75、Q79、Q84、Q97、Q105、Q116）。
- **关键要点**：
  - dbu 取法 dbGet head.dbUnits
  - driver 取法 allTerms.isOutput
- **原文链接**：https://cloud.tencent.com/developer/article/1762493
  - 镜像：https://developer.cloud.tencent.com/article/1762493
- **引用问题**（引用 6 次，6 个问题）：Q75 怎么抓一个cell的instbasename；Q79 帮我写一个innovus的legacy ui的tcl脚本，使其能；Q84 写一个commonui 脚本，抓取长线；Q97 写一个可直接在 Innovus 中 source 的 Tcl 脚；Q105 帮我写一个抓取innovus长线的脚本；Q116 @芯站 Innovus怎么获取inst的pinshape坐标

### 2. net 长度统计 dbGet net.wires.length

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbGet` `Tcl` `命令参考`
- **摘要**：技术博客/社区资料，主题为「net 长度统计 dbGet net.wires.length」。在问答汇总中被 3 个问题引用（Q84、Q105、Q106）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://iccircle.com/column?id=445
- **引用问题**（引用 3 次，3 个问题）：Q84 写一个commonui 脚本，抓取长线；Q105 帮我写一个抓取innovus长线的脚本；Q106 请继续执行任务

### 3. teamVLSI，《50 most useful dbGet commands for Innovus》

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbGet` `Innovus` `Tcl` `命令参考`
- **摘要**：技术博客/社区资料，主题为「teamVLSI，《50 most useful dbGet commands for Innovus》」。原始汇总标注要点：#39 instTerms.pt 取 pin 坐标、#49 box 展开、dbGet 语法与 -p/-e 参数。在问答汇总中被 3 个问题引用（Q80、Q84、Q116）。
- **关键要点**：
  - #39 instTerms.pt 取 pin 坐标
  - #49 box 展开
  - dbGet 语法与 -p/-e 参数
- **原文链接**：https://teamvlsi.com/2022/06/50-most-useful-dbget-commands.html
- **引用问题**（引用 3 次，3 个问题）：Q80 帮我验证检查代码是否可用；Q84 写一个commonui 脚本，抓取长线；Q116 @芯站 Innovus怎么获取inst的pinshape坐标

### 4. 公众号《Innovus 全流程常用命令速查表》

- **分类**：脚本与命令参考
- **标签（关键词）**：`LUI/CUI` `Innovus` `Tcl` `命令参考`
- **摘要**：微信公众号资料，主题为「公众号《Innovus 全流程常用命令速查表》」。原始汇总标注要点：LUI/CUI 对照。在问答汇总中被 3 个问题引用（Q75、Q77、Q85）。
- **关键要点**：
  - LUI/CUI 对照
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzI3MTU4MDk1OQ==&mid=2247485050&idx=1&sn=342c87a04a25939e9abbf63933cd3d3a&chksm=ea48aea864d89d2c11cf01f7cae1ada1c0e135c521f51f11e14050f746dd01a0acc1a53ccef#rd
  - 镜像：http://mp.weixin.qq.com/s?__biz=MzI3MTU4MDk1OQ==&mid=2247485050&idx=1&sn=342c87a04a25939e9abbf63933cd3d3a&chksm=ea48aea864d89d2c11cf01f7cae1ada1c0e135c521f51f11e14050f746dd01a0ac51decd8cef#rd
  - 镜像：http://mp.weixin.qq.com/s?__biz=MzI3MTU4MDk1OQ==&mid=2247485050&idx=1&sn=342c87a04a25939e9abbf63933cd3d3a
- **引用问题**（引用 3 次，3 个问题）：Q75 怎么抓一个cell的instbasename；Q77 请在 common ui 中编写一个脚本：根据传入的路径名匹配不；Q85 innovus的verifydrc的时候标志了很多具体坐标的re

### 5. EET-China《innovus dbGet 一文打尽》

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbGet` `Innovus` `Tcl` `命令参考`
- **摘要**：技术博客/社区资料，主题为「EET-China《innovus dbGet 一文打尽》」。原始汇总标注要点：terms/instTerms 属性查询惯例，Cadence Support 文章搬运。在问答汇总中被 2 个问题引用（Q57、Q100）。
- **关键要点**：
  - terms/instTerms 属性查询惯例，Cadence Support 文章搬运
- **原文链接**：https://www.eet-china.com/mp/a36203.html
- **引用问题**（引用 2 次，2 个问题）：Q57 切换lef，lef改动了pin的direct和use，其它不变，；Q100 写一个可直接在 Innovus 中 source 的 Tcl 脚

### 6. code84《Innovus dbGet常用命令合集》

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbGet常用命令合集` `Innovus` `Tcl` `命令参考`
- **摘要**：技术博客/社区资料，主题为「code84《Innovus dbGet常用命令合集》」。在问答汇总中被 2 个问题引用（Q2、Q78）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://code84.com/160915.html
- **引用问题**（引用 2 次，2 个问题）：Q2 帮我检索一下 Innovus中，macro上有模拟相关pin，我；Q78 用leagcy ui写一个对比

### 7. 公众号《Innovus dbGet常用命令合集》

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbGet常用命令合集` `dbGet` `Innovus` `Tcl` `命令参考`
- **摘要**：微信公众号资料，主题为「公众号《Innovus dbGet常用命令合集》」。原始汇总标注要点：pin→net dbGet 查询。在问答汇总中被 2 个问题引用（Q75、Q81）。
- **关键要点**：
  - pin→net dbGet 查询
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzU5NzQ1NDI5Nw==&mid=2247484702&idx=1&sn=92db53c5d03914c9dedd13c61dfcab3b
  - 镜像：http://mp.weixin.qq.com/s?__biz=MzU5NzQ1NDI5Nw==&mid=2247484702&idx=1&sn=92db53c5d03914c9dedd13c61dfcab3b&chksm=ff92b13579b676ed2f4db63bf9027cb56d11a64e253c852e89601ba43a180ad32fc0a69b6f5f#rd
- **引用问题**（引用 2 次，2 个问题）：Q75 怎么抓一个cell的instbasename；Q81 innovus怎么修改走线的宽度，使其某几个指定pin的绕线宽度

### 8. 常用dbGet命令

- **分类**：脚本与命令参考
- **标签（关键词）**：`Tcl` `命令参考`
- **摘要**：技术博客资料，主题为「常用dbGet命令」。原始汇总标注要点：拾陆楼，含 head.layers.type routing -p、allTreeInsts.cell.baseClass block。在问答汇总中被 2 个问题引用（Q100、Q106）。
- **关键要点**：
  - 拾陆楼，含 head.layers.type routing -p
  - allTreeInsts.cell.baseClass block
- **原文链接**：https://ic16thfloor.blog.csdn.net/article/details/132181011
- **引用问题**（引用 2 次，2 个问题）：Q100 写一个可直接在 Innovus 中 source 的 Tcl 脚；Q106 请继续执行任务

### 9. DeepWiki / ArtNet《Graph Data Extraction》

- **分类**：脚本与命令参考
- **标签（关键词）**：`DIRECTION` `Tcl` `命令参考`
- **摘要**：文档镜像（第三方）资料，主题为「DeepWiki / ArtNet《Graph Data Extraction》」。原始汇总标注要点：net.instTerms.isOutput、net.terms.direction 语义。在问答汇总中被 1 个问题引用（Q80）。
- **关键要点**：
  - net.instTerms.isOutput
  - net.terms.direction 语义
- **原文链接**：https://deepwiki.com/shypark98/ArtNet/2.2.1-graph-data-extraction
- **引用问题**（引用 1 次，1 个问题）：Q80 帮我验证检查代码是否可用

### 10. Design & Reuse, "Enhancing VLSI Design Efficiency... with ICC2" — remove_routes 删 shorted nets 并重布

- **分类**：脚本与命令参考
- **标签（关键词）**：`remove_routes` `short` `routing` `Tcl` `命令参考`
- **摘要**：技术博客/社区资料，主题为「Design & Reuse, "Enhancing VLSI Design Efficiency... with ICC2" — remove_routes 删 shorted nets 并重布」。在问答汇总中被 1 个问题引用（Q118）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://us.design-reuse.com/articles/?id=54881&print=yes
- **引用问题**（引用 1 次，1 个问题）：Q118 删除版图的走线用什么命令

### 11. ICC2 与 INNOVUS 命令对照表

- **分类**：脚本与命令参考
- **标签（关键词）**：`skip_routing` `routing` `Innovus` `Tcl` `命令参考`
- **摘要**：技术博客资料，主题为「ICC2 与 INNOVUS 命令对照表」。原始汇总标注要点：skip_routing / routeSelectedNetOnly。在问答汇总中被 1 个问题引用（Q2）。
- **关键要点**：
  - skip_routing / routeSelectedNetOnly
- **原文链接**：https://blog.csdn.net/m0_61544122/article/details/131391972
- **引用问题**（引用 1 次，1 个问题）：Q2 帮我检索一下 Innovus中，macro上有模拟相关pin，我

### 12. Innovus TCR add_ndr 条目

- **分类**：脚本与命令参考
- **标签（关键词）**：`add_ndr` `Innovus` `Tcl` `命令参考`
- **摘要**：文档镜像（腾讯 ima）资料，主题为「Innovus TCR add_ndr 条目」。原始汇总标注要点：-width / -width_multiplier / -min_cut / -use_via_cut_class 参数原文。在问答汇总中被 1 个问题引用（Q82）。
- **关键要点**：
  - -width / -width_multiplier / -min_cut / -use_via_cut_class 参数原文
- **原文链接**：https://ima.qq.com/wiki/?shareId=fae7893dc71c6cc472dec7a6cd11453f5f24690e224c23ccef7af582e1bc0052&mediaId=pdf_35061941ffedfab81512acb66e170287_c079d65976ead124a163616912b1a1d17306625492735305
- **引用问题**（引用 1 次，1 个问题）：Q82 addndr帮我自信检查

### 13. Innovus 全流程命令主线与各阶段最佳实践

- **分类**：脚本与命令参考
- **标签（关键词）**：`CTS` `routing` `floorplan` `Innovus` `Tcl` `命令参考`
- **摘要**：微信公众号资料，主题为「Innovus 全流程命令主线与各阶段最佳实践」。原始汇总标注要点：芯站本地知识卡（2026-11-22 刷新，含公众号《Innovus 系列》Floorplan/电源/CTS/布线/时序收敛各篇）。在问答汇总中被 1 个问题引用（Q91）。
- **关键要点**：
  - 芯站本地知识卡（2026-11-22 刷新，含公众号《Innovus 系列》Floorplan/电源/CTS/布线/时序收敛各篇）
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzUyMjk4MDI4MA==&mid=2247484614&idx=1&sn=54fbfbce013481b625dc455cad2fc93c877b#rd
- **引用问题**（引用 1 次，1 个问题）：Q91 拿到一个新 netlist 要一路做到 GDS，请按阶段列出全流

### 14. TCL 脚本语言学习

- **分类**：脚本与命令参考
- **标签（关键词）**：`Tcl` `脚本` `命令参考`
- **摘要**：技术博客资料，主题为「TCL 脚本语言学习」。在问答汇总中被 1 个问题引用（Q9）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/weixin_44606964/article/details/128875218
- **引用问题**（引用 1 次，1 个问题）：Q9 检查上面命令是不是innovus的

### 15. UCLA ECE201D TCL Tutorial

- **分类**：脚本与命令参考
- **标签（关键词）**：`Tcl` `命令参考`
- **摘要**：高校/竞赛/标准课程资料，主题为「UCLA ECE201D TCL Tutorial」。在问答汇总中被 1 个问题引用（Q9）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://nanocad.ee.ucla.edu/download-file/927/
- **引用问题**（引用 1 次，1 个问题）：Q9 检查上面命令是不是innovus的

### 16. UCSD ABKGroup / Cadence 授权脚本 gen_pb.tcl，get_orient 转换函数

- **分类**：脚本与命令参考
- **标签（关键词）**：`Tcl` `脚本` `命令参考`
- **摘要**：开源仓库资料，主题为「UCSD ABKGroup / Cadence 授权脚本 gen_pb.tcl，get_orient 转换函数」。原始汇总标注要点：8 种逐项对照的实现。在问答汇总中被 1 个问题引用（Q115）。
- **关键要点**：
  - 8 种逐项对照的实现
- **原文链接**：https://github.com/RustamC/MacroPlacement/blob/main/Flows/util/gen_pb.tcl
- **引用问题**（引用 1 次，1 个问题）：Q115 @芯站 给一下R0 R90和N S的对照表，一共8种

### 17. VLSI PD for Freshers，《ICC2 Tool Commands》— remove_cells [get_selection]、connect_net/disconnect_net

- **分类**：脚本与命令参考
- **标签（关键词）**：`remove_cells` `Tcl` `命令参考`
- **摘要**：技术博客/社区资料，主题为「VLSI PD for Freshers，《ICC2 Tool Commands》— remove_cells [get_selection]、connect_net/disconnect_net」。在问答汇总中被 1 个问题引用（Q119）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://vlsipdforfreshers.blogspot.com/2019/08/icc2-tool-commands.html
- **引用问题**（引用 1 次，1 个问题）：Q119 删buffer用什么东西

### 18. db command to get power pin co-ordinates

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbTransform` `Tcl` `命令参考`
- **摘要**：官方社区（Cadence Community）资料，主题为「db command to get power pin co-ordinates」。原始汇总标注要点：Cadence 官方论坛，dbTransform 用法。在问答汇总中被 1 个问题引用（Q2）。
- **关键要点**：
  - Cadence 官方论坛，dbTransform 用法
- **原文链接**：https://community.cadence.com/cadence_technology_forums/f/33/t/13085
- **引用问题**（引用 1 次，1 个问题）：Q2 帮我检索一下 Innovus中，macro上有模拟相关pin，我
- **可信度**：官方

### 19. dbGet 常用命令

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbGet` `Tcl` `命令参考`
- **摘要**：技术博客/社区资料，主题为「dbGet 常用命令」。原始汇总标注要点：含 dbGet head.dbUnits、cell.subClass。在问答汇总中被 1 个问题引用（Q106）。
- **关键要点**：
  - 含 dbGet head.dbUnits
  - cell.subClass
- **原文链接**：https://www.bianchengbaodian.com/article/d3946e576eae86ea791f18fc4385c83c.html
- **引用问题**（引用 1 次，1 个问题）：Q106 请继续执行任务

### 20. dbGet 常用指令详解

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbGet` `Tcl` `命令参考`
- **摘要**：技术博客资料，主题为「dbGet 常用指令详解」。原始汇总标注要点：pt_x/pt_y 与 box 属性。在问答汇总中被 1 个问题引用（Q15）。
- **关键要点**：
  - pt_x/pt_y 与 box 属性
- **原文链接**：https://blog.csdn.net/zero_lz_/article/details/159881698
- **引用问题**（引用 1 次，1 个问题）：Q15 抓Pad中心点和io中心点距离

### 21. dbget/innovus 常用命令集

- **分类**：脚本与命令参考
- **标签（关键词）**：`Innovus` `Tcl` `命令参考`
- **摘要**：技术博客资料，主题为「dbget/innovus 常用命令集」。在问答汇总中被 1 个问题引用（Q15）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/LOVEQwei/article/details/155812973
- **引用问题**（引用 1 次，1 个问题）：Q15 抓Pad中心点和io中心点距离

### 22. hqwc《Innovus dbGet 实战》

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbGet` `Innovus` `Tcl` `命令参考`
- **摘要**：技术博客/社区资料，主题为「hqwc《Innovus dbGet 实战》」。原始汇总标注要点：-if 过滤、dbGet xxx.??? 属性探查。在问答汇总中被 1 个问题引用（Q97）。
- **关键要点**：
  - -if 过滤
  - dbGet xxx.??? 属性探查
- **原文链接**：https://www.hqwc.cn/a/1852167.html
- **引用问题**（引用 1 次，1 个问题）：Q97 写一个可直接在 Innovus 中 source 的 Tcl 脚

### 23. icode.best《dbGet(一)》

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbGet` `Tcl` `命令参考`
- **摘要**：技术博客/社区资料，主题为「icode.best《dbGet(一)》」。原始汇总标注要点：top.nets.instTerms、-d 单位。在问答汇总中被 1 个问题引用（Q80）。
- **关键要点**：
  - top.nets.instTerms
  - -d 单位
- **原文链接**：https://icode.best/i/30989643337353
- **引用问题**（引用 1 次，1 个问题）：Q80 帮我验证检查代码是否可用

### 24. innovus dbGet命令的使用

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbGet命令的使用` `dbGet` `Innovus` `Tcl` `命令参考`
- **摘要**：技术博客资料，主题为「innovus dbGet命令的使用」。原始汇总标注要点：CSDN，含 dbGet -p2 top.insts.instTerms.layer.name 按层选 pin。在问答汇总中被 1 个问题引用（Q100）。
- **关键要点**：
  - CSDN，含 dbGet -p2 top.insts.instTerms.layer.name 按层选 pin
- **原文链接**：https://blog.csdn.net/qq_34110120/article/details/103565742
- **引用问题**（引用 1 次，1 个问题）：Q100 写一个可直接在 Innovus 中 source 的 Tcl 脚

### 25. innovus dbGet命令的使用

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbGet命令的使用` `Innovus` `Tcl` `命令参考`
- **摘要**：技术博客资料，主题为「innovus dbGet命令的使用」。原始汇总标注要点：DevPress，含 top.terms.pins.allShapes.layer.name。在问答汇总中被 1 个问题引用（Q100）。
- **关键要点**：
  - DevPress，含 top.terms.pins.allShapes.layer.name
- **原文链接**：https://devpress.csdn.net/v1/article/details/110089843
- **引用问题**（引用 1 次，1 个问题）：Q100 写一个可直接在 Innovus 中 source 的 Tcl 脚

### 26. lpqz《Innovus 命令手册高效检索指南》

- **分类**：脚本与命令参考
- **标签（关键词）**：`ecoAddRepeater` `ecoRoute` `ECO` `Innovus` `Tcl` `命令参考`
- **摘要**：技术博客/社区资料，主题为「lpqz《Innovus 命令手册高效检索指南》」。原始汇总标注要点：ecoAddRepeater + ecoRoute 闭环。在问答汇总中被 1 个问题引用（Q79）。
- **关键要点**：
  - ecoAddRepeater + ecoRoute 闭环
- **原文链接**：http://www.lpqz.cn/news/79536
- **引用问题**（引用 1 次，1 个问题）：Q79 帮我写一个innovus的legacy ui的tcl脚本，使其能

### 27. lpqz，《innovus dbget的用法》

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbShape` `Innovus` `Tcl` `命令参考`
- **摘要**：技术博客/社区资料，主题为「lpqz，《innovus dbget的用法》」。原始汇总标注要点：allShapes.layer.extName、dbShape -output polygon/poly 等几何查询。在问答汇总中被 1 个问题引用（Q116）。
- **关键要点**：
  - allShapes.layer.extName
  - dbShape -output polygon/poly 等几何查询
- **原文链接**：http://www.lpqz.cn/news/32606
- **引用问题**（引用 1 次，1 个问题）：Q116 @芯站 Innovus怎么获取inst的pinshape坐标

### 28. pdVerse Innovus 命令表

- **分类**：脚本与命令参考
- **标签（关键词）**：`attachTerm` `detachTerm` `Innovus` `Tcl` `命令参考`
- **摘要**：社区手册（pdVerse）资料，主题为「pdVerse Innovus 命令表」。原始汇总标注要点：attachTerm/detachTerm。在问答汇总中被 1 个问题引用（Q2）。
- **关键要点**：
  - attachTerm/detachTerm
- **原文链接**：https://pdverse.net/innovus/chapter-15
- **引用问题**（引用 1 次，1 个问题）：Q2 帮我检索一下 Innovus中，macro上有模拟相关pin，我

### 29. 《Innovus 各个阶段常用命令汇总》

- **分类**：脚本与命令参考
- **标签（关键词）**：`create_rectilinear_block_boundary` `setObjFPlanBoxList` `异形 floorplan` `floorplan` `Innovus` `Tcl` `命令参考`
- **摘要**：技术博客/社区资料，主题为「《Innovus 各个阶段常用命令汇总》」。原始汇总标注要点：含 create_rectilinear_block_boundary / setObjFPlanBoxList 实战。在问答汇总中被 1 个问题引用（Q23）。
- **关键要点**：
  - 含 create_rectilinear_block_boundary / setObjFPlanBoxList 实战
- **原文链接**：http://www.tpcf.cn/news/883402.shtml
- **引用问题**（引用 1 次，1 个问题）：Q23 如何写出异形的fp的lef

### 30. 《Innovus 里怎么把模块端口从 input 改成 output》

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbSet` `DIRECTION` `Innovus` `Tcl` `命令参考`
- **摘要**：CSDN 文库问答资料，主题为「《Innovus 里怎么把模块端口从 input 改成 output》」。原始汇总标注要点：dbSet .direction 示例，AI 生成内容，需实测。在问答汇总中被 1 个问题引用（Q57）。
- **关键要点**：
  - dbSet .direction 示例，AI 生成内容，需实测
- **原文链接**：https://wenku.csdn.net/answer/2cqgs8fkimpg
- **引用问题**（引用 1 次，1 个问题）：Q57 切换lef，lef改动了pin的direct和use，其它不变，
- **可信度**：⚠ 含 AI 生成内容，需实测

### 31. 《Innovus：统计走线长度的脚本》

- **分类**：脚本与命令参考
- **标签（关键词）**：`长线/线长` `脚本` `routing` `Innovus` `Tcl` `命令参考`
- **摘要**：技术博客资料，主题为「《Innovus：统计走线长度的脚本》」。原始汇总标注要点：分层统计思路。在问答汇总中被 1 个问题引用（Q105）。
- **关键要点**：
  - 分层统计思路
- **原文链接**：https://xiaoyudetianxia.blog.csdn.net/article/details/161860241
- **引用问题**（引用 1 次，1 个问题）：Q105 帮我写一个抓取innovus长线的脚本

### 32. 《Warning when I try create a pin in layout but does not create a pin》

- **分类**：脚本与命令参考
- **标签（关键词）**：`Tcl` `命令参考`
- **摘要**：官方社区（Cadence Community）资料，主题为「《Warning when I try create a pin in layout but does not create a pin》」。原始汇总标注要点：同名 terminal 不覆盖、terminal 名不必等于 net 名、需先。在问答汇总中被 1 个问题引用（Q117）。
- **关键要点**：
  - 同名 terminal 不覆盖
  - terminal 名不必等于 net 名
  - 需先
- **原文链接**：https://community.cadence.com/cadence_technology_forums/f/custom-ic-skill/57271/warning-when-i-try-create-a-pin-in-layout-but-does-not-create-a-pin
- **引用问题**（引用 1 次，1 个问题）：Q117 @芯站 CreatePhysicalPin创建时写错了net名，
- **可信度**：官方

### 33. 《get_db的使用方法(2)》

- **分类**：脚本与命令参考
- **标签（关键词）**：`Tcl` `命令参考`
- **摘要**：技术博客资料，主题为「《get_db的使用方法(2)》」。在问答汇总中被 1 个问题引用（Q75）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/weixin_48518726/article/details/145861087
- **引用问题**（引用 1 次，1 个问题）：Q75 怎么抓一个cell的instbasename

### 34. 《innovus 中常用命令整理》— ecoDeleteRepeater / ecoAddRepeater

- **分类**：脚本与命令参考
- **标签（关键词）**：`ecoDeleteRepeater` `ecoAddRepeater` `ECO` `Innovus` `Tcl` `命令参考`
- **摘要**：技术博客资料，主题为「《innovus 中常用命令整理》— ecoDeleteRepeater / ecoAddRepeater」。在问答汇总中被 1 个问题引用（Q119）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://devpress.csdn.net/v1/article/detail/106691506
- **引用问题**（引用 1 次，1 个问题）：Q119 删buffer用什么东西

### 35. 《每天学命令 createPhysicalPin》

- **分类**：脚本与命令参考
- **标签（关键词）**：`createPhysicalPin` `Tcl` `命令参考`
- **摘要**：技术博客资料，主题为「《每天学命令 createPhysicalPin》」。原始汇总标注要点：语法 createPhysicalPin pinName [-geom layerName llx lly urx ury] [-net netName] 及 pin 名与。在问答汇总中被 1 个问题引用（Q117）。
- **关键要点**：
  - 语法 createPhysicalPin pinName [-geom layerName llx lly urx ury] [-net netName] 及 pin 名与
- **原文链接**：https://blog.csdn.net/Tao_ZT/article/details/102426235
- **引用问题**（引用 1 次，1 个问题）：Q117 @芯站 CreatePhysicalPin创建时写错了net名，

### 36. 《每天学命令 set_interactive_constraint_modes》

- **分类**：脚本与命令参考
- **标签（关键词）**：`set_interactive_constraint_modes` `Tcl` `命令参考`
- **摘要**：技术博客资料，主题为「《每天学命令 set_interactive_constraint_modes》」。在问答汇总中被 1 个问题引用（Q10）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/Tao_ZT/article/details/104765708
- **引用问题**（引用 1 次，1 个问题）：Q10 帮我检查set ideal network是否可用

### 37. 创新网 hqwc，《Innovus dbGet命令实战：从PG term查询到批量脚本》

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbGet命令实战` `脚本` `Innovus` `Tcl` `命令参考`
- **摘要**：技术博客/社区资料，主题为「创新网 hqwc，《Innovus dbGet命令实战：从PG term查询到批量脚本》」。原始汇总标注要点：三级嵌套 .pins.name CLK → .box、PG pin 路径速查表。在问答汇总中被 1 个问题引用（Q116）。
- **关键要点**：
  - 三级嵌套 .pins.name CLK → .box
  - PG pin 路径速查表
- **原文链接**：http://www.hqwc.cn/a/1852216.html
- **引用问题**（引用 1 次，1 个问题）：Q116 @芯站 Innovus怎么获取inst的pinshape坐标

### 38. 博客园《macro出pin》

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbTransform` `macro` `Tcl` `命令参考`
- **摘要**：技术博客/社区资料，主题为「博客园《macro出pin》」。原始汇总标注要点：term.pins.layerShapeShapes.shapes.rect + dbTransform 取 pin 全局矩形写法。在问答汇总中被 1 个问题引用（Q97）。
- **关键要点**：
  - term.pins.layerShapeShapes.shapes.rect + dbTransform 取 pin 全局矩形写法
- **原文链接**：https://www.cnblogs.com/yjxmike/p/19169502
- **引用问题**（引用 1 次，1 个问题）：Q97 写一个可直接在 Innovus 中 source 的 Tcl 脚

### 39. 反例

- **分类**：脚本与命令参考
- **标签（关键词）**：`dbGet` `Tcl` `命令参考`
- **摘要**：CSDN 文库问答资料，主题为「反例」。原始汇总标注要点：错误 dbGet $box.llx 写法。在问答汇总中被 1 个问题引用（Q85）。
- **关键要点**：
  - 错误 dbGet $box.llx 写法
- **原文链接**：https://wenku.csdn.net/answer/6jamycbpmy
- **引用问题**（引用 1 次，1 个问题）：Q85 innovus的verifydrc的时候标志了很多具体坐标的re

### 40. 微信公众号，《Innovus：create_bump 命令》

- **分类**：脚本与命令参考
- **标签（关键词）**：`create_bump` `orientation` `Innovus` `Tcl` `命令参考`
- **摘要**：微信公众号资料，主题为「微信公众号，《Innovus：create_bump 命令》」。原始汇总标注要点：-orientation 列出 {R0 R90 R180 R270 MX MX90 MY MY90} 八种。在问答汇总中被 1 个问题引用（Q115）。
- **关键要点**：
  - -orientation 列出 {R0 R90 R180 R270 MX MX90 MY MY90} 八种
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzUyMDM0NTg0Mg==&mid=2247484638&idx=1&sn=6beb7ed6d598a224262c223f96ed0cf7
- **引用问题**（引用 1 次，1 个问题）：Q115 @芯站 给一下R0 R90和N S的对照表，一共8种

### 41. 每天学命令 <createRouteBlk>

- **分类**：脚本与命令参考
- **标签（关键词）**：`createRouteBlk` `Tcl` `命令参考`
- **摘要**：技术博客资料，主题为「每天学命令 <createRouteBlk>」。在问答汇总中被 1 个问题引用（Q2）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/Tao_ZT/article/details/102426240
- **引用问题**（引用 1 次，1 个问题）：Q2 帮我检索一下 Innovus中，macro上有模拟相关pin，我

### 42. 每天学命令 get_object_name

- **分类**：脚本与命令参考
- **标签（关键词）**：`get_object_name` `Tcl` `命令参考`
- **摘要**：技术博客资料，主题为「每天学命令 get_object_name」。在问答汇总中被 1 个问题引用（Q9）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/tao_zt/article/details/104958327
- **引用问题**（引用 1 次，1 个问题）：Q9 检查上面命令是不是innovus的
