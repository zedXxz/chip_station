# 芯站 Chip Station

面向芯片后端物理设计、EDA 技术答疑与脚本验证的 WorkBuddy Agent。数字实现以 **Cadence Innovus** 为唯一平台，覆盖 netlist → GDS 全流程；模拟与签核侧覆盖 Virtuoso、Calibre、StarRC、Tempus、PrimeTime、RedHawk 等协同问题，并提供 Tcl / Python / Shell 自动化能力。

## 项目信息

| 项目 | 当前状态 |
|---|---|
| Agent 版本 | **v2.0.4** |
| 回归资产 | **v1.4.0，43 例** |
| 最近更新 | **2026-12-01** |
| 运行载体 | WorkBuddy 专家包 |
| 开源许可 | **CC0 1.0 Universal**，见 [LICENSE](LICENSE) |

## 功能简介

- **物理实现答疑**：数据准备、floorplan、电源规划、placement、CTS、routing、时序收敛、ECO 与 GDS out。
- **签核与数模衔接**：DRC/LVS、寄生提取、IR/EM、模拟 Pin/OBS 与数字绕线接口问题。
- **多源技术核验**：本地知识库与联网并行检索；关键命令核对版本匹配的官方资料和独立来源，单源结论明确披露。
- **脚本生成与验证**：Tcl / Python / Shell 需求契约、正常/边界/失败路径测试、双文件一致性检查及三态验证结果。
- **便携 Tcl 环境**：提供 Windows x64 Tcl 8.6.18 获取、SHA-256 校验、smoke test 和统一自检入口。

## 主要更新

1. **理解层与澄清门禁**：每条新消息重新识别动作、操作对象、输入、交付物和限制；指代不唯一或目标不明时先澄清。
2. **多源交叉验证**：恢复本地知识与联网并行检索，联网查询区分官方资料和独立技术资料，记录来源独立性与交叉验证状态。
3. **代码来源覆盖**：关键 EDA 命令、对象属性和非常用 API 建立语法、版本、官方证据、独立来源与实测状态映射。
4. **便携验证环境**：新增 `bin/script_check.py`、`bin/tcl_runtime_bootstrap.py`、固定 fixtures 与运行时清单；原始工具和中文详细注释副本均可执行。
5. **注释位置安全**：注释只位于文件头或完整模块、函数/proc、配置块之前；禁止进入模块内部、连续命令序列或行尾，避免改变 Tcl/Innovus 解析。
6. **真实验证边界**：使用 `PASS_LOCAL`、`FAIL`、`BLOCKED_EDA` 区分本地通过、验证失败和 EDA 环境阻塞，禁止把 mock 或静态检查写成 Innovus 实跑通过。

## 适用说明

适合芯片数字后端、物理实现、CAD/EDA 支持，以及需要后端脚本自动化的工程师，用于日常答疑、报错排查、流程搭建和脚本验证。

- 数字实现统一使用 Innovus，不引入其他数字实现平台。
- 不覆盖前端 RTL/DV 与架构设计。
- 不包含公司内部流程、PDK 细节或未公开工艺数据，不替代最终签核决策。
- 便携运行时获取器面向 Windows x64；其他平台可使用系统 `tclsh`。
- Common UI / Legacy UI 差异仅在用户明确询问、问题以此为前提或差异直接影响结论时说明。

## 安装与使用

### 方式一：完整分发包

下载 [chip-station.zip](dist/chip-station.zip)，解压到：

```text
~/.workbuddy/plugins/marketplaces/my-experts/plugins/
```

完整分发包已包含 Windows x64 便携 Tcl 运行时。解压后顶层目录应为 `chip-station/`。重启会话或新建对话后，在 WorkBuddy 专家列表选择「芯站」。

### 方式二：开源源码

```bash
cd ~/.workbuddy/plugins/marketplaces/my-experts/plugins/
git clone https://github.com/zedXxz/chip_station.git chip-station
```

也可下载 [源码 ZIP](https://github.com/zedXxz/chip_station/archive/refs/heads/main.zip)，解压后将目录重命名为 `chip-station`，放入上述 `plugins/` 目录。源码仓库不直接保存第三方运行库；Windows x64 用户首次使用时执行：

```bash
cd chip-station
python -m pip install zstandard
python bin/tcl_runtime_bootstrap.py install
python bin/script_check.py self-test
```

下载器固定 MSYS2 Tcl/zlib 的版本、URL 与 SHA-256，不关闭 TLS 校验。第三方许可证保留在 `bin/runtime/licenses/`，运行参数见 `evaluation/runtime-manifest.json`。

## 验证状态与边界

| 验证项 | 当前结果 |
|---|---|
| 便携 Tcl 8.6.18 smoke test | `PASS_LOCAL` |
| 原始脚本验证入口 | `PASS_LOCAL`，10/10 |
| 中文详细注释副本验证入口 | `PASS_LOCAL`，10/10 |
| 完整分发包独立解压离线自检 | `PASS_LOCAL`，10/10 |
| Python 原始工具与中文副本 AST | 一致 |
| Agent 行为回归 | **未执行**，43 例已准备 |
| 真实 Innovus 命令、数据库和 warning/error | **`BLOCKED_EDA`，未实跑** |
| Python 分支覆盖率 | 尚未测量 |

本地 Tcl/Python/Shell 与 mock 测试不能证明 Innovus 命令、对象属性、数据库行为或签核结果正确。机器可读摘要见 [validation-summary.json](evaluation/validation-summary.json)。

## 开源与第三方组件

本项目自主编写的 Agent 规则、脚本、测试资产与知识整理按仓库中的 **CC0 1.0** 发布。Tcl、zlib 及其他第三方组件仍遵循各自许可证；外部参考资料的著作权归原权利人，仓库中的链接与摘要不代表对外部原文重新授权。

公开版本不包含历史备份、本机绝对路径日志、缓存、企业内部数据或访问凭据。

## 关联链接

- [完整分发包](dist/chip-station.zip)
- [分发包 SHA-256](dist/SHA256SUMS.txt)
- [源码下载](https://github.com/zedXxz/chip_station/archive/refs/heads/main.zip)
- [Agent 定义](agents/chip-station.md)
- [知识库](knowledge/)
- [脚本验证工具](bin/script_check.py)
- [回归用例](evaluation/regression-cases.json)
- [开源许可证](LICENSE)
- [作者 GitHub 主页](https://github.com/zedXxz)
