# 14-errors-runtime · 报错消息与运行环境

> 分类说明：具体 message code（IMPSYC/NREX/NRDB/IMPDB/EXTGRMP/IMPLF/PT-048）排查、日志分级、NIS/RPC、CPU/线程/license。条目数 18。
> 摘要与要点来自《芯片后端问答参考来源汇总》的标题标注与引用问题上下文，未重新抓取原文；标 ⚠ 的条目引用前须实测。

### 1. CERN HGC/TLP 项目同款 NREX-94 案例

- **分类**：报错消息与运行环境
- **标签（关键词）**：`NREX-94` `LEF` `QRC` `报错排查`
- **摘要**：科研机构文档（CERN）资料，主题为「CERN HGC/TLP 项目同款 NREX-94 案例」。原始汇总标注要点：qrcTechFile 与 LEF 层数不一致，7LM vs 8 层设计。在问答汇总中被 1 个问题引用（Q37）。
- **关键要点**：
  - qrcTechFile 与 LEF 层数不一致，7LM vs 8 层设计
- **原文链接**：https://indico.cern.ch/event/933860/contributions/3924216/attachments/2071748/3478084/hgtd_digital_dot_questions_2.pdf
- **引用问题**（引用 1 次，1 个问题）：Q37 Error (NREX-94) there are 9 rout

### 2. CPU 占用极低的排查思路

- **分类**：报错消息与运行环境
- **标签（关键词）**：`多线程/CPU` `license` `报错排查`
- **摘要**：CSDN 文库问答资料，主题为「CPU 占用极低的排查思路」。原始汇总标注要点：多线程设置、内存 swap、license 并行模块、串行阶段。在问答汇总中被 1 个问题引用（Q28）。
- **关键要点**：
  - 多线程设置
  - 内存 swap
  - license 并行模块
  - 串行阶段
- **原文链接**：https://wenku.csdn.net/answer/c2fwbsuark8z
- **引用问题**（引用 1 次，1 个问题）：Q28 Innovus日志中cpu时间和real时间差别

### 3. EXTGRMP-528 "layer map is ignored" 的实际案例

- **分类**：报错消息与运行环境
- **标签（关键词）**：`EXTGRMP-528` `layer map` `报错排查`
- **摘要**：微信公众号资料，主题为「EXTGRMP-528 "layer map is ignored" 的实际案例」。在问答汇总中被 1 个问题引用（Q38）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzI4NjE5NTM0Ng==&mid=2247490667&idx=1&sn=c295df04edf40b04bff0e49fba38aeaf
- **引用问题**（引用 1 次，1 个问题）：Q38 Innovus没有读layer map文件

### 4. Innovus 19.1 User Guide

- **分类**：报错消息与运行环境
- **标签（关键词）**：`setDistributeHost` `setMultiCpuUsage` `分布式` `Innovus` `报错排查`
- **摘要**：文档镜像（第三方）资料，主题为「Innovus 19.1 User Guide」。原始汇总标注要点：setDistributeHost / setMultiCpuUsage 分布式处理章节。在问答汇总中被 1 个问题引用（Q69）。
- **关键要点**：
  - setDistributeHost / setMultiCpuUsage 分布式处理章节
- **原文链接**：https://studylib.net/doc/26262729/innovus-user-guide-19.1
- **引用问题**（引用 1 次，1 个问题）：Q69 找一个dmsa脚本或者修时序的脚本

### 5. Innovus 日志中 compute_cpu_time_total / compute_real_time_total 的语义

- **分类**：报错消息与运行环境
- **标签（关键词）**：`多线程/CPU` `日志解读` `Innovus` `报错排查`
- **摘要**：技术博客/社区资料，主题为「Innovus 日志中 compute_cpu_time_total / compute_real_time_total 的语义」。原始汇总标注要点：real time = wall clock，cpu = 所有核之和。在问答汇总中被 1 个问题引用（Q28）。
- **关键要点**：
  - real time = wall clock，cpu = 所有核之和
- **原文链接**：https://edaac.readthedocs.io/en/latest/guide/collecting-metrics.html
- **引用问题**（引用 1 次，1 个问题）：Q28 Innovus日志中cpu时间和real时间差别

### 6. Innovus 日志解读与 WARNING/ERROR 分级处理思路

- **分类**：报错消息与运行环境
- **标签（关键词）**：`日志解读` `Innovus` `报错排查`
- **摘要**：技术博客资料，主题为「Innovus 日志解读与 WARNING/ERROR 分级处理思路」。在问答汇总中被 1 个问题引用（Q73）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/s8t9u0v1w/article/details/153710175
- **引用问题**（引用 1 次，1 个问题）：Q73 impdb 1259怎么办

### 7. NIS 客户端排查

- **分类**：报错消息与运行环境
- **标签（关键词）**：`NIS/RPC` `报错排查`
- **摘要**：技术论坛资料，主题为「NIS 客户端排查」。原始汇总标注要点：systemctl status ypbind、rpcinfo、111/387 端口与 firewalld 放行。在问答汇总中被 1 个问题引用（Q30）。
- **关键要点**：
  - systemctl status ypbind
  - rpcinfo
  - 111/387 端口与 firewalld 放行
- **原文链接**：https://ask.csdn.net/questions/9398679
- **引用问题**（引用 1 次，1 个问题）：Q30 do_ypcall: clnt_call: RPC : Unab

### 8. NRDB-629 / NRDB-733 / NRDB-166：black box pin 无物理端口导致 NanoRoute 绕不通的实例

- **分类**：报错消息与运行环境
- **标签（关键词）**：`NRDB-629` `NRDB-733` `NRDB-166` `black box` `routing` `报错排查`
- **摘要**：官方社区（Cadence Community）资料，主题为「NRDB-629 / NRDB-733 / NRDB-166：black box pin 无物理端口导致 NanoRoute 绕不通的实例」。在问答汇总中被 1 个问题引用（Q31）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://community.cadence.com/cadence_technology_forums/f/digital-implementation/35054/top-level-routing-with-nanoroute-fails-in-encounter-top-down-hierarchical-flow-using-black-boxed-partitions
- **引用问题**（引用 1 次，1 个问题）：Q31 Innovus里NoRoute违例是什么愿意，怎么修复
- **可信度**：官方

### 9. Oracle NIS 故障排查

- **分类**：报错消息与运行环境
- **标签（关键词）**：`NIS/RPC` `报错排查`
- **摘要**：技术博客/社区资料，主题为「Oracle NIS 故障排查」。原始汇总标注要点：ypbind: NIS server not responding、断网/服务器下线的判读。在问答汇总中被 1 个问题引用（Q30）。
- **关键要点**：
  - ypbind: NIS server not responding
  - 断网/服务器下线的判读
- **原文链接**：https://download.oracle.com/docs/cd/E19455-01/806-1075/6jacsnin8/index.html
- **引用问题**（引用 1 次，1 个问题）：Q30 do_ypcall: clnt_call: RPC : Unab

### 10. Oracle Solaris NIS Troubleshooting

- **分类**：报错消息与运行环境
- **标签（关键词）**：`NIS/RPC` `报错排查`
- **摘要**：技术博客/社区资料，主题为「Oracle Solaris NIS Troubleshooting」。原始汇总标注要点：绑定失败、域不匹配、无可用服务器的完整排查树。在问答汇总中被 1 个问题引用（Q30）。
- **关键要点**：
  - 绑定失败
  - 域不匹配
  - 无可用服务器的完整排查树
- **原文链接**：https://docs.oracle.com/cd/E19683-01/817-2655/6mia7mujc/index.html
- **引用问题**（引用 1 次，1 个问题）：Q30 do_ypcall: clnt_call: RPC : Unab

### 11. init_design 报错分流

- **分类**：报错消息与运行环境
- **标签（关键词）**：`IMPVL-346` `init_design` `初始化/读入` `报错排查`
- **摘要**：微信公众号资料，主题为「init_design 报错分流」。原始汇总标注要点：IMPSYC-2 / IMPVL-346 的实际处理方式，社区经验。在问答汇总中被 1 个问题引用（Q27）。
- **关键要点**：
  - IMPSYC-2 / IMPVL-346 的实际处理方式，社区经验
- **原文链接**：http://mp.weixin.qq.com/s?__biz=MzI3MTU4MDk1OQ==&mid=2247485144&idx=1&sn=d71f7391894a1fa2d2e9a282db3f249d
- **引用问题**（引用 1 次，1 个问题）：Q27 Innovus里IMPSYC-288：Cell xxx not 
- **可信度**：社区经验，非官方

### 12. layer map 的 session 级挂载与 EXTIQRC-105 自动映射

- **分类**：报错消息与运行环境
- **标签（关键词）**：`EXTIQRC-105` `layer map` `QRC` `报错排查`
- **摘要**：技术博客资料，主题为「layer map 的 session 级挂载与 EXTIQRC-105 自动映射」。在问答汇总中被 1 个问题引用（Q40）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/u011075954/article/details/124667901
- **引用问题**（引用 1 次，1 个问题）：Q40 那些命令里会用到qrctechfile

### 13. rpcinfo/telnet 端口探测的标准排障流程

- **分类**：报错消息与运行环境
- **标签（关键词）**：`NIS/RPC` `报错排查`
- **摘要**：技术博客/社区资料，主题为「rpcinfo/telnet 端口探测的标准排障流程」。在问答汇总中被 1 个问题引用（Q30）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://softpanorama.org/Net/Application_layer/NIS/troubleshooting.shtml
- **引用问题**（引用 1 次，1 个问题）：Q30 do_ypcall: clnt_call: RPC : Unab

### 14. setMultiCpuUsage / -cpu 的用法与“线程数并非越多越好”——社区经验

- **分类**：报错消息与运行环境
- **标签（关键词）**：`setMultiCpuUsage` `多线程/CPU` `报错排查`
- **摘要**：技术博客资料，主题为「setMultiCpuUsage / -cpu 的用法与“线程数并非越多越好”——社区经验」。原始汇总标注要点：部分阶段串行、过多线程反而争用。在问答汇总中被 1 个问题引用（Q28）。
- **关键要点**：
  - 部分阶段串行
  - 过多线程反而争用
- **原文链接**：https://blog.csdn.net/weixin_30703911/article/details/99808733
- **引用问题**（引用 1 次，1 个问题）：Q28 Innovus日志中cpu时间和real时间差别
- **可信度**：社区经验，非官方

### 15. skywater-pdk issue #312

- **分类**：报错消息与运行环境
- **标签（关键词）**：`IMPLF-109` `报错排查`
- **摘要**：文档镜像（第三方）资料，主题为「skywater-pdk issue #312」。原始汇总标注要点：IMPLF-109 原文。在问答汇总中被 1 个问题引用（Q86）。
- **关键要点**：
  - IMPLF-109 原文
- **原文链接**：https://gitmemories.com/google/skywater-pdk/issues/312
- **引用问题**（引用 1 次，1 个问题）：Q86 lef形状不规则的情况下，应该怎么抽取lef？或者BLOCK放在

### 16. 同类 lib 缺 cell 的 IMPSYC-2 案例

- **分类**：报错消息与运行环境
- **标签（关键词）**：`报错排查`
- **摘要**：官方社区（Cadence Community）资料，主题为「同类 lib 缺 cell 的 IMPSYC-2 案例」。在问答汇总中被 1 个问题引用（Q27）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://community.cadence.com/cadence_technology_forums/f/digital-implementation/49084/innovus-cannot-import-timing-library-files-impsyc-2
- **引用问题**（引用 1 次，1 个问题）：Q27 Innovus里IMPSYC-288：Cell xxx not 
- **可信度**：官方

### 17. 启动选项 -cpus、-nowin、-log

- **分类**：报错消息与运行环境
- **标签（关键词）**：`多线程/CPU` `日志解读` `报错排查`
- **摘要**：技术博客资料，主题为「启动选项 -cpus、-nowin、-log」。在问答汇总中被 1 个问题引用（Q28）。
- **关键要点**：
  - （原始汇总未记录文章要点；引用场景见「引用问题」）
- **原文链接**：https://blog.csdn.net/qq_44347276/article/details/132906385
- **引用问题**（引用 1 次，1 个问题）：Q28 Innovus日志中cpu时间和real时间差别

### 18. 集群里同款报错实例

- **分类**：报错消息与运行环境
- **标签（关键词）**：`NIS/RPC` `routing` `报错排查`
- **摘要**：技术博客资料，主题为「集群里同款报错实例」。原始汇总标注要点：su 时报 do_ypcall: clnt_call: RPC: Unable to receive; errno = No route to host，本质是认证/挂载通道断了。在问答汇总中被 1 个问题引用（Q30）。
- **关键要点**：
  - su 时报 do_ypcall: clnt_call: RPC: Unable to receive
  - errno = No route to host，本质是认证/挂载通道断了
- **原文链接**：https://blog.csdn.net/s_sunnyy/article/details/53759960
- **引用问题**（引用 1 次，1 个问题）：Q30 do_ypcall: clnt_call: RPC : Unab
