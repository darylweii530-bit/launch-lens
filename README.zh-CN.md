# LaunchLens

**在分享仓库之前，先知道它是否已经准备好发布。**

LaunchLens 是一个本地优先的 Python CLI，用来扫描开源仓库的发布准备度，输出彩色终端评分，并生成可分享的 `launch-report.md`。无需 API Key，不联网，不上传源码。

[English README](README.md)

```bash
python -m pip install -e .
launch-lens --path . --profile cli
```

```text
LaunchLens: repository launch readiness
Profile: cli
Score: 78/100
Status: Almost ready

Strong signals
- README.md exists
- License file found
- Test directory found

Fix next
- Add a demo GIF, screenshot, or terminal recording link
- Add release notes or CHANGELOG.md
```

## 为什么需要 LaunchLens？

很多项目不是代码不行，而是在 GitHub 首屏就流失了用户：缺少安装步骤、Demo、License、变更记录、安全说明或清晰用法示例。

LaunchLens 把发布前检查变成一个快速、本地、可解释的评分，并给出下一步修复建议。

适合在这些场景使用：

- 准备把仓库发到 GitHub、Hacker News、Reddit、X 或 Product Hunt；
- 发布 CLI、库、应用、研究项目或安全 PoC；
- 向用户、贡献者或 Star 请求反馈；
- 发布第一个 GitHub Release 前，想把首屏打磨干净。

## 功能特性

- **本地优先**：无需 API Key，无遥测，不发起网络请求。
- **快速评分**：几秒内得到仓库发布准备度快照。
- **按类型检查**：支持 `cli`、`library`、`app`、`research`、`security-poc`。
- **可执行建议**：不只是 pass/fail，而是告诉你下一步该补什么。
- **可分享报告**：生成 `launch-report.md`，适合 PR、Release 和截图传播。
- **轻量可解释**：静态检查逻辑简单，适合在任意仓库安全运行。

## 快速开始

从仓库中以 editable 模式安装：

```bash
python -m pip install -e .
```

检查当前仓库：

```bash
launch-lens --path . --profile cli
```

也可以使用 Python module 方式运行：

```bash
python -m launch_lens --path . --profile cli
```

指定报告输出路径：

```bash
launch-lens --path . --profile library --output launch-report.md
```

运行测试：

```bash
python -m pytest -q
```

## Profile 说明

| Profile | 适合项目 | 检查内容 |
| --- | --- | --- |
| `cli` | 命令行工具 | 用法、安装步骤、示例、测试、License、变更记录 |
| `library` | 包和 SDK | 包元数据、API 示例、版本信息、测试、License |
| `app` | Web/桌面/移动应用 | 截图、启动步骤、配置说明、License、安全说明 |
| `research` | 论文、模型、数据集 | 引用方式、数据/模型说明、可复现步骤、License |
| `security-poc` | 漏洞复现项目 | 法律免责声明、影响版本、复现步骤、缓解建议 |

## LaunchLens 会检查什么？

LaunchLens 会检查一些影响访问者信任和试用意愿的常见信号：

- README 是否存在以及内容是否完整
- 安装或启动说明
- 使用示例
- Demo 链接、截图、GIF 或终端录屏
- License 文件
- 测试目录或测试命令
- Changelog 或 Release Notes
- 安全说明/免责声明
- 包或项目元数据
- 不同 profile 对应的发布缺口

## 示例工作流

```bash
launch-lens --path . --profile cli --output launch-report.md
```

然后：

1. 打开 `launch-report.md`；
2. 修复最重要的缺失项；
3. 再次运行 LaunchLens；
4. 提交改进后的 README/发布材料；
5. 更有信心地分享你的仓库。

## 设计目标

LaunchLens 更偏向静态、可解释的检查，而不是黑盒评分。它应该：

- 能安全地在本地运行；
- 容易理解；
- 对公开发布前的项目有帮助；
- 足够小，方便阅读和修改；
- 服务于维护者、独立开发者、研究者和安全项目作者。

## License

MIT