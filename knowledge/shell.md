# Shell 知识卡（面向数字后端工程师）

**软件功能标注：Linux Shell / grep·sed·awk（功能：命令行环境与文本批处理——后端工程师用它筛选 EDA 工具 log、统计违例、批量改脚本与配置）**

> 整理日期：2026-10-25（2026-11-22 第 3 轮定期刷新·增量刷新：4 条来源体检，3 条可达；linuxml 旧文章 URL 因站点改版内容迁移、正文不可达，标 ⚠️ 链接失效并补 2 条同主题 R2 替代来源；正文命令无实质变更）

## grep（找行）

```bash
grep -i "error" innovus.log        # 忽略大小写搜错误
grep -nE "NR-|IMPSP-" innovus.log  # 扩展正则搜 Innovus message 号
grep -c "violation" report.rpt     # 统计违例行数
grep -C 3 "ERROR" app.log          # 匹配行前后 3 行上下文
grep -v "^#" runset                # 排除注释行
grep -oE "[0-9]+ms" app.log        # 只输出匹配文本，不输出整行
grep -r "TODO" ./scripts/          # 递归搜目录
grep -q pattern file               # 静默模式，只取退出码，用于 if 判断
grep -F 'a.b.c' file               # 固定字符串匹配（含点号等特殊字符时更快更准）
```

## sed（改文本）

```bash
sed 's/old/new/g' file             # 预览替换（不落盘）
sed -i 's/old/new/g' *.tcl         # 原地替换
sed -i 's|/usr/local|/opt|g' f     # 路径类替换换分隔符避免转义
sed '/^$/d' file                   # 删除空行
sed -n '5,20p' file                # 只打印 5-20 行
sed -n '/START/,/END/p' file       # 打印两 pattern 之间的区间
```

## awk（按列提取与统计）

```bash
awk '{print $1, $3}' file          # 打印第 1、3 列
awk -F: '{print $1}' /etc/passwd   # 指定分隔符
awk '{sum += $3} END {print sum}' data.txt                      # 列求和
awk '$2 == "ERROR" {c++} END {print c+0}' app.log               # 条件计数
awk '{count[$1]++} END {for (k in count) print count[k], k}' f  # 分组计数
awk 'NR > 1' data.csv              # 跳过表头
```

## 后端实战组合

```bash
# 统计 Innovus log 中各类 violation 数量
grep -E "violation" innovus.log | awk '{print $NF}' | sort | uniq -c | sort -nr

# 提取 timeDesign 报告里最差 slack 行
grep -i "worst" timeDesign.rpt | head

# 批量把 run 目录里的旧路径换成新路径
sed -i 's|/old/path|/new/path|g' ./scripts/*.tcl

# 从 Calibre DRC summary 提取违例总数（注意：不能只看退出码）
grep "TOTAL VIOLATIONS" top.drc.summary

# 找 100GB log 里 RedHawk 最差压降段落
grep -A9 "Worst Dynamic Voltage Drop:" redhawk.log | tail -8
```

## 工程习惯

- 批量 `-i` 替换前先不带 `-i` 预览一遍。
- 超大 log 先用 tail/head/时间范围/更精确关键字缩小范围再 grep。
- 复杂管道保存成脚本复用；ASCII 数据可用 `LC_ALL=C` 提速。
- 固定字符串搜索优先 `-F`（快且无转义问题）。

## 参考来源
- linuxml《grep、sed、awk 文本处理三剑客完全教程》: https://www.linuxml.com/articles/grep-sed-awk-mastery.html ⚠️ 链接失效(2026-11-22)（站点改版：旧 /articles/ 文章不再单篇保留，内容并入 /cmd/ 命令页与分类，旧地址跳转；本轮两次 WebFetch 均返回站点"关于 LinuxML / 地址调整"说明页而非三剑客教程正文。按不删除原则保留原条目以备回溯，替代来源见下方 2 条 R2 条目）
- learn-bash《Special Commands: sed, awk, grep, sort》: https://learn-bash.net/special-commands-sed-awk-grep-sort
- GitHub《Bash 文本处理速查》: https://github.com/shiwenxin123/PowerShell-Linux-Command-Manual/blob/main/docs/linux/BASH-TEXT-PROCESSING.md
- shshell《The Holy Trinity of Text: grep, sed, and awk》: https://shshell.com/blog/linux-module-4-lesson-4-text-processing
- 替代来源（2026-11-22 补，R2）：datarekha《grep, sed, awk: the text-processing trio worth mastering》（三剑客分工、常用 flag、正则 BRE/ERE、管道组合、GNU vs BSD `sed -i` 差异；WebFetch 复核完整正文可达）: https://datarekha.com/blog/grep-sed-awk-text-processing-trio
- 替代来源（2026-11-22 补，R2）：CSDN DevPress《Linux 基础指令详解（下篇）·文本处理三剑客章节》（grep -E/-v/-r、sed s///g 与 -i、awk -F / '{print $N}' / 分组计数、与 sort/uniq 组合；已 301 迁移至 2048 AI 社区，WebFetch 复核完整正文可达）: https://devpress.csdn.net/v1/article/detail/157263516 → https://2048ai.net/6a5e2eb0662f9a54cb91df33.html（两来源命令语法交叉验证一致，与卡内 grep/sed/awk 各节吻合）
