# 05-cts · CTS 时钟树综合

> 分类说明：clock tree 调整、useful skew、skew group、clock NDR、clock gating、CCD、clock ECO。条目数 16。
> 摘要与要点来自《芯片后端问答参考来源汇总》的标题标注与引用问题上下文，未重新抓取原文；标 ⚠ 的条目引用前须实测。

### 1. IC技术圈《innovus做cts的设置和脚本》

- **分类**：CTS 时钟树综合
- **标签（关键词）**：`add_ndr` `脚本` `Innovus` `CTS`
- **摘要**：技术博客/社区资料，主题为「IC技术圈《innovus做cts的设置和脚本》」。原始汇总标注要点：add_ndr -width/-spacing/-generate_via 实例。在问答汇总中被 2 个问题引用（Q5、Q82）。
- **关键要点**：
  - add_ndr -width/-spacing/-generate_via 实例
- **原文链接**：https://iccircle.com/column?id=444
- **引用问题**（引用 2 次，2 个问题）：Q5 innovus怎么调整时钟tree；Q82 addndr帮我自信检查

### 2. CCD 技术介绍

- **分类**：CTS 时钟树综合
- **标签（关键词）**：`CCD` `CCOpt` `Innovus` `CTS`
- **摘要**：技术博客/社区资料，主题为「CCD 技术介绍」。原始汇总标注要点：基于 Innovus 引擎 CCOpt。在问答汇总中被 1 个问题引用（Q1）。
- **关键要点**：
  - 基于 Innovus 引擎 CCOpt
- **原文链接**：https://www.ewbang.com/community/article/details/961497314.html
- **引用问题**（引用 1 次，1 个问题）：Q1 Innovus 里 CCOpt 怎么调 useful skew？

### 3. CSDN zero_lz_《Innovus实用技巧：一文讲透Useful Skew的配置与避坑》

- **分类**：CTS 时钟树综合
- **标签（关键词）**：`Innovus` `CTS`
- **摘要**：技术博客资料，主题为「CSDN zero_lz_《Innovus实用技巧：一文讲透Useful Skew的配置与避坑》」。在问答汇总中被 1 个问题引用（Q93）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/zero_lz_/article/details/159687267
- **引用问题**（引用 1 次，1 个问题）：Q93 postRoute 后 hold 违例集中在同一 clock g

### 4. CSDN 文库，《EDA 工具里怎么安全删掉 CCD buffer》— remove_buffer / delete_cell

- **分类**：CTS 时钟树综合
- **标签（关键词）**：`remove_buffer` `CCD` `CTS`
- **摘要**：CSDN 文库问答资料，主题为「CSDN 文库，《EDA 工具里怎么安全删掉 CCD buffer》— remove_buffer / delete_cell」。在问答汇总中被 1 个问题引用（Q119）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://wenku.csdn.net/answer/35amzbd3cbm6
- **引用问题**（引用 1 次，1 个问题）：Q119 删buffer用什么东西

### 5. Innovus 里对 clock tree 做 ECO · IC 技术圈

- **分类**：CTS 时钟树综合
- **标签（关键词）**：`ECO` `CTS` `Innovus`
- **摘要**：技术博客/社区资料，主题为「Innovus 里对 clock tree 做 ECO · IC 技术圈」。在问答汇总中被 1 个问题引用（Q5）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://iccircle.com/column?id=449
- **引用问题**（引用 1 次，1 个问题）：Q5 innovus怎么调整时钟tree

### 6. Useful Skew 实战：Block 和 Top 怎么做才不伤 Hold

- **分类**：CTS 时钟树综合
- **标签（关键词）**：`CTS`
- **摘要**：微信公众号资料，主题为「Useful Skew 实战：Block 和 Top 怎么做才不伤 Hold」。在问答汇总中被 1 个问题引用（Q5）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzY4NTQ3ODQ1OA==&mid=2247483686&idx=1&sn=c7899a392c614b29e9e0aaa3c865f310
- **引用问题**（引用 1 次，1 个问题）：Q5 innovus怎么调整时钟tree

### 7. innovus ccopt 的一些感想 · ElabTalk

- **分类**：CTS 时钟树综合
- **标签（关键词）**：`Innovus` `CTS`
- **摘要**：技术论坛资料，主题为「innovus ccopt 的一些感想 · ElabTalk」。在问答汇总中被 1 个问题引用（Q5）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://elabtalk.com/t/topic/118
- **引用问题**（引用 1 次，1 个问题）：Q5 innovus怎么调整时钟tree

### 8. pdVerse — CTS and post-CTS qualification

- **分类**：CTS 时钟树综合
- **标签（关键词）**：`CTS` `hold` `slack`
- **摘要**：社区手册（pdVerse）资料，主题为「pdVerse — CTS and post-CTS qualification」。原始汇总标注要点：-postCTS 内部行为、-hold、-holdVioData、opt_hold_target_slack。在问答汇总中被 1 个问题引用（Q20）。
- **关键要点**：
  - -postCTS 内部行为
  - -hold
  - -holdVioData
  - opt_hold_target_slack
- **原文链接**：https://pdverse.net/innovus/chapter-9
- **引用问题**（引用 1 次，1 个问题）：Q20 帮我检索一下 Innovus 中 setup/hold

### 9. 《Ccopt configure debug complex clock network》：useful skew 三档力度与 setOptMode -usefulSkewCCopt 控制

- **分类**：CTS 时钟树综合
- **标签（关键词）**：`setOptMode` `useful skew` `CTS`
- **摘要**：技术博客资料，主题为「《Ccopt configure debug complex clock network》：useful skew 三档力度与 setOptMode -usefulSkewCCopt 控制」。在问答汇总中被 1 个问题引用（Q94）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/lzf12366/article/details/140968830
- **引用问题**（引用 1 次，1 个问题）：Q94 postRoute 后 hold 违例集中在同一 clock g

### 10. 《Innovus 时钟树综合 CTS 实战》

- **分类**：CTS 时钟树综合
- **标签（关键词）**：`CTS` `Innovus`
- **摘要**：技术博客/社区资料，主题为「《Innovus 时钟树综合 CTS 实战》」。在问答汇总中被 1 个问题引用（Q10）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.hqwc.cn/a/1644040.html
- **引用问题**（引用 1 次，1 个问题）：Q10 帮我检查set ideal network是否可用

### 11. 《数字IC后端实战：复杂时钟树综合中的典型问题与解决方案》

- **分类**：CTS 时钟树综合
- **标签（关键词）**：`CTS`
- **摘要**：技术博客资料，主题为「《数字IC后端实战：复杂时钟树综合中的典型问题与解决方案》」。在问答汇总中被 1 个问题引用（Q49）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/plant/article/details/153257705
- **引用问题**（引用 1 次，1 个问题）：Q49 接口时序怎么修

### 12. 如何在 Innovus 中做好 Clock Tree Synthesis

- **分类**：CTS 时钟树综合
- **标签（关键词）**：`Innovus` `CTS`
- **摘要**：技术博客资料，主题为「如何在 Innovus 中做好 Clock Tree Synthesis」。原始汇总标注要点：吾爱IC，-usefulSkewCCOpt 四档经验。在问答汇总中被 1 个问题引用（Q1）。
- **关键要点**：
  - 吾爱IC，-usefulSkewCCOpt 四档经验
- **原文链接**：https://blog.csdn.net/weixin_37584728/article/details/116292387
- **引用问题**（引用 1 次，1 个问题）：Q1 Innovus 里 CCOpt 怎么调 useful skew？

### 13. 尧图《Innovus 时钟树综合 CTS 五大常见问题排查》：useful skew 借过头导致 route 后 hold 反复的案例与限制手段

- **分类**：CTS 时钟树综合
- **标签（关键词）**：`CTS` `useful skew` `hold` `routing` `Innovus`
- **摘要**：技术博客/社区资料，主题为「尧图《Innovus 时钟树综合 CTS 五大常见问题排查》：useful skew 借过头导致 route 后 hold 反复的案例与限制手段」。在问答汇总中被 1 个问题引用（Q94）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://www.mwwr.cn/news_show/392762.html
- **引用问题**（引用 1 次，1 个问题）：Q94 postRoute 后 hold 违例集中在同一 clock g

### 14. 微信公众号《Innovus系列·第六篇：CTS(下)— Skew Group / NDR / Clock Gating》

- **分类**：CTS 时钟树综合
- **标签（关键词）**：`CTS` `NDR` `Innovus`
- **摘要**：微信公众号资料，主题为「微信公众号《Innovus系列·第六篇：CTS(下)— Skew Group / NDR / Clock Gating》」。在问答汇总中被 1 个问题引用（Q82）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzUyMjk4MDI4MA==&mid=2247484645&idx=1&sn=ebf089571f1c7b600ef9317bc352f4eb
- **引用问题**（引用 1 次，1 个问题）：Q82 addndr帮我自信检查

### 15. 腾讯 ima 知识库镜像 1

- **分类**：CTS 时钟树综合
- **标签（关键词）**：`CTS`
- **摘要**：文档镜像（腾讯 ima）资料，主题为「腾讯 ima 知识库镜像 1」。在问答汇总中被 1 个问题引用（Q1）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://ima.qq.com/wiki/?shareId=0e7f6060488abd05328a425a4a854baedea91354146ee2903485704e22bd7ced&mediaId=pdf_67fb1b6e51699d5bb4bfa81dc3bcc2f1_4ff525ea5424b712b1bffad4124d54c07306692937152914&action=openDetailDrawer&webFrom=10000171
- **引用问题**（引用 1 次，1 个问题）：Q1 Innovus 里 CCOpt 怎么调 useful skew？

### 16. 镜像 2

- **分类**：CTS 时钟树综合
- **标签（关键词）**：`CTS`
- **摘要**：文档镜像（腾讯 ima）资料，主题为「镜像 2」。在问答汇总中被 1 个问题引用（Q1）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://ima.qq.com/wiki/?shareId=b2d4b1bee05c9bf9090fc651045b08e410d40f9a1d0907ba688ed548fadf80a4&mediaId=pdf_643e47c7b4f8ec3d54a0dff4af01dd86_cb39b289212b97856621c331bcf31df27296755485907428&action=openDetailDrawer&webFrom=10000171
- **引用问题**（引用 1 次，1 个问题）：Q1 Innovus 里 CCOpt 怎么调 useful skew？
