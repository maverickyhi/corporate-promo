# Corporate Promo · 企业宣传片制作

**给 Codex 一份公司介绍和一组实拍素材，从第一句旁白做到最后一帧。**

这个中文 Skill 把文案、镜头和证据放进同一张分镜表。改稿时可以直接说「把第 3 镜换成实测画面，删掉未经核实的精度数字」，其余镜头沿用原稿。

[安装](#安装) · [30 秒分镜示例](examples/factory.md) · [可选工具](#可选工具) · [制作规则](SKILL.md)

## 先试一句

> 用 $corporate-promo 给第一次见面的采购经理做一条 30 秒工厂展会片。只有切削、量测和装箱三段手机实拍。现场静音，横屏循环。先给我逐镜头脚本，标出还缺什么镜头，别编产能数字。

| 时间 | 观众看到什么 | 屏幕文字 |
| --- | --- | --- |
| 00–04 秒 | 成品边缘在侧光下转过，停在切面 | 一个零件，怎样出厂？ |
| 04–12 秒 | 从成品切回机床，刀具沿同一条边移动 | 加工 |
| 12–22 秒 | 量具接触零件，保留读数前的停顿 | 测量这条边 |
| 22–30 秒 | 零件放进内衬，合箱后接回开头 | 装箱 · 欢迎到展台看样件 |

这是虚构的剪辑示例。完整的[分镜表](examples/factory.md)还标出原片位置、替代镜头和需要遮挡的信息。

## 安装

在 Codex 中发送下面这句话即可。安装后打开新对话，输入 `$corporate-promo` 调用。

```text
请用 $skill-installer 从 https://github.com/maverickyhi/corporate-promo 安装根目录的 Skill，路径为 .，名称为 corporate-promo。只安装主技能。
```

也可以手动安装。有 Git 时选择适合自己的命令。若目标文件夹已有同名技能，先备份本地修改。

**Windows · PowerShell**

```powershell
$root = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { "$HOME/.codex" }
git clone https://github.com/maverickyhi/corporate-promo.git "$root/skills/corporate-promo"
```

**macOS / Linux**

```bash
git clone https://github.com/maverickyhi/corporate-promo.git "${CODEX_HOME:-$HOME/.codex}/skills/corporate-promo"
```

只写文案、做分镜或梳理拍摄清单时，安装主技能即可。需要制作 MP4 时，再按项目选择渲染工具。仓库没有捆绑浏览器、模型、API 密钥或第三方素材。

## 三种用法

**企业形象片**  
> 用 $corporate-promo 读项目里的公司介绍和采访稿。给潜在客户写 60 秒旁白，按镜号列出实拍素材和缺口。把需要我核实的客户名称和数字单独列出。

**软件发布片**  
> 用 $corporate-promo 将产品录屏剪成 20 秒竖版发布片。开头先展示操作结果，保留真实界面，遮住邮箱地址。先做 5 秒样片。

**已有素材直接出片**  
> 用 $corporate-promo 把现场视频、Logo 和已录好的旁白剪成 45 秒横版 MP4。沿用原声，配中文字幕，禁止上传素材。另交一份 SRT。

## 可选工具

| 目标 | 上游项目 | 接入方式 |
| --- | --- | --- |
| 实拍剪辑、字幕、品牌动画 | [HyperFrames](https://github.com/heygen-com/hyperframes) | 按上游说明安装 CLI 与技能，准备 Node.js、FFmpeg 和浏览器内核 |
| 软件宣传片、页面采集 | [AI Promo Video Maker](https://github.com/liyupi/ai-promo-video-maker) | 安装为 `promo-video-maker`，在模板副本中准备 Remotion 依赖 |
| 查镜头设计、编排动效 | [Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | 安装为 `video-shotcraft`，按场景选用镜头卡 |
| 生成缺少的过渡镜头 | [Vidu Skills](https://github.com/shengshu-ai/vidu-skills) | 安装 `vidu-skills` 和 `vidu-cli`，仅在需要时配置 `VIDU_TOKEN` |

可让 Codex 按表中的仓库地址单独安装所需工具。主技能会按需查找它们。没有视频引擎时仍可产出脚本、分镜和素材清单。第三方工具的使用条件和费用请查看各自的项目说明。

### 检查本机环境

在仓库根目录运行 `python scripts/check.py`，也可使用 `python3`。需要 Python 3.9 或更新版本。脚本只检查文件、命令位置和令牌是否存在，不联网、不安装软件、不打印令牌。它不能代替实际渲染测试。

### 素材与隐私

- 建议在单独的项目文件夹中存放原片与交付稿，避免把客户资料提交到公开仓库。
- 只有在授权范围明确时才向外部服务发送素材或使用付费额度。禁止上传时，请在需求中写明「仅本地处理」。
- 以真实资料支撑业务数据和客户案例。生成画面用于示意，不能充当真实厂房、员工或项目交付的证据。

## 反馈

欢迎通过 [Issues](https://github.com/maverickyhi/corporate-promo/issues) 提交脱敏后的需求、预期效果和实际结果。请勿附上内部文件、凭据或未授权的人像。
