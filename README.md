<div align="center">

![MYTHLINGS · 小神话夜行图鉴](docs/banner.png)

**七只从想象缝隙里探出头的小家伙，住进了一本会呼吸的像素图鉴。**

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
![Only Pillow](https://img.shields.io/badge/runtime-Pillow%20only-FFD43B)
![Offline](https://img.shields.io/badge/gallery-single%20file%20%C2%B7%20offline-8D7CF0)
![45 frames](https://img.shields.io/badge/animation-45%20frames-EE7FAF)
![Tests](https://img.shields.io/badge/tests-15%20passing-2EA44F)
![MIT](https://img.shields.io/badge/license-MIT-49B96A)

[✨ 今晚遇见](#-今晚遇见七只小神话) · [🌙 逛一圈](#-先逛一圈不用装任何东西) · [🃏 收藏卡](#-把像素带回桌面) · [🛠️ 动手玩](#-三行命令开始玩) · [🌱 改编故事](#-它从哪里长出来)

</div>

---

> **Mythlings** 是一个从开源像素生成器改编而来的原创小项目：上游引擎负责在代码里“画”出像素小怪，我们给它换了一套世界观，只挑选并重绘了七只小怪，再把它们做成 **45 帧循环动画 + 7 张 720×1000 收藏卡 + 1 个可离线翻阅、盖章、下载卡片的互动图鉴**。

不需要 GPU，不需要服务器，不需要联网加载字体或图片。**运行时只需要 Pillow。**

## ✨ 今晚遇见七只小神话

它们都有名字、脾气、一项不太起眼的小魔法，以及一句只想说给你听的悄悄话。点一下图片无法互动？别急，下面的图鉴里每一只都戳得开~

| No. | 值班小神话 | 名字 | 小档案 | 稀有度 |
| :---: | :---: | :--- | :--- | :---: |
| **001** | <img src="mythlings/art/mossdrop.gif" width="88" alt="露团·莫斯"> | **露团·莫斯**<br><sub>MOSS DROP</sub> | 「晨露收藏家」· 温柔派 · 苔系<br>把整个早晨含在嘴里慢慢化开 | ✦✦·· |
| **002** | <img src="mythlings/art/mistberry.gif" width="88" alt="雾莓·波波"> | **雾莓·波波**<br><sub>MISTBERRY BOB</sub> | 「雾港邮差」· 淘气派 · 雾系<br>迷路时跟着它的小气泡走 | ✦✦✦· |
| **003** | <img src="mythlings/art/honeystone.gif" width="88" alt="蜜岩·琥珀"> | **蜜岩·琥珀**<br><sub>HONEYSTONE</sub> | 「烬谷甜点师」· 元气派 · 金系<br>外壳是硬的，心是流心 | ✦✦✦· |
| **004** | <img src="mythlings/art/yawnveil.gif" width="88" alt="眠绢·哈欠"> | **眠绢·哈欠**<br><sub>YAWN VEIL</sub> | 「旧梦图书管理员」· 梦游派 · 梦系<br>替你把噩梦叠好收起来 | ✦✦✦✦ |
| **005** | <img src="mythlings/art/sproutgoblin.gif" width="88" alt="芽灯·古鲁"> | **芽灯·古鲁**<br><sub>SPROUT GOBLIN</sub> | 「沼地点灯匠」· 淘气派 · 芽系<br>给每个不起眼的角落点一盏灯 | ✦✦·· |
| **006** | <img src="mythlings/art/sugarbone.gif" width="88" alt="糖骨·咔哒"> | **糖骨·咔哒**<br><sub>SUGARBONE RATTLE</sub> | 「考古系实习生」· 好奇派 · 砂系<br>只想借你的影子研究古代壁画 | ✦✦✦· |
| **007** | <img src="mythlings/art/duskparasol.gif" width="88" alt="夜伞·噗噗"> | **夜伞·噗噗**<br><sub>DUSK PARASOL</sub> | 「晚霞裁缝」· 元气派 · 夜系<br>把黄昏剪成披风和晚霞 | ✦✦✦· |

<details>
<summary><b>🫧 饲养员悄悄话 · 点开听七个小秘密</b></summary>

- **露团·莫斯**：喜欢被轻轻戳一下，然后打一个透明的小嗝。
- **雾莓·波波**：打嗝的时候会冒出星星形状的小泡泡。
- **蜜岩·琥珀**：生气的时候会变成焦糖色，持续五秒钟。
- **眠绢·哈欠**：被夸奖时会害羞得变透明，只剩两只蓝色小眼睛浮在空中。
- **芽灯·古鲁**：说谎的时候，头顶的小芽会悄悄向左歪。
- **糖骨·咔哒**：打喷嚏时会挥动右手，露出一小截白色的骨头。
- **夜伞·噗噗**：受到惊吓时会假装自己是一把普通的伞。

</details>

## 🌙 先逛一圈，不用装任何东西

**双击打开 [`docs/index.html`](docs/index.html) 就能开始夜游。** 这是一个约 690 KB 的 HTML 单文件，动画、卡片、字体回退和全部剧情都装在里面；断网、飞行模式、离线 U 盘里都能照常翻阅。整个页面只会请求它自己一个文件。

<p align="center">
  <img src="docs/preview.png" width="100%" alt="Mythlings 夜游图鉴首屏：夜空、月亮里的眠绢·哈欠，以及七只小神话的标题">
</p>

<p align="center"><sub>▲ 首屏 · 月亮上值班的是 004 号眠绢·哈欠</sub></p>

<table>
<tr>
<td width="50%"><img src="docs/gallery.png" alt="七张粉彩像素卡片"></td>
<td width="50%"><img src="docs/profile.png" alt="眠绢·哈欠的档案弹窗"></td>
</tr>
<tr>
<td align="center"><sub>七张会呼吸的卡片 · 粉彩配色 · 各自动画</sub></td>
<td align="center"><sub>戳开任意一只 · 档案、魔法、四维、口粮全都有</sub></td>
</tr>
</table>

逛的时候可以试试这些小动作：

| 你想做的事 | 会发生什么 |
| :--- | :--- |
| 👆 **点开一张卡片** | 弹出它的完整观察档案：居所、出没时间、身长、口粮、小小魔法，还有只有饲养员知道的悄悄话 |
| ⭐ **点卡片右上角的四角星** | 盖上「已 遇 见」奇遇章，右上角的奇遇簿进度 `0 / 7` 会前进一格，刷新后依旧记得 |
| 🎲 **点「随机夜游」或「今晚遇见谁」** | 从还没遇见的伙伴里随机翻牌；七只都收齐后，每次都是惊喜返场 |
| ⌨️ **在档案里按 `←` `→`** | 按编号向前/向后翻页；`Esc` 关闭档案，焦点自动回到刚才那张卡片 |
| 💾 **点「保存卡面 PNG」** | 直接把当前伙伴的 720×1000 透明圆角收藏卡存回电脑 |

图鉴在手机上会自动变成单列竖向画廊，档案变成可滑动的整屏卡片，实测 `390 px` 宽度无横向滚动。

## 🃏 把像素带回桌面

每只小神话都有一张由 Pillow 现场绘制的 **720 × 1000 RGBA 透明圆角收藏卡**：专属配色、稀有度星标、元素印章、性格小传和一句签名台词。可以直接当桌面壁纸、直播挂件，或者打印出来做一本真正的像素博物志。

<p align="center">
  <img src="docs/cards/001_mossdrop.png" width="31%" alt="露团·莫斯收藏卡">
  &nbsp;
  <img src="docs/cards/003_honeystone.png" width="31%" alt="蜜岩·琥珀收藏卡">
  &nbsp;
  <img src="docs/cards/004_yawnveil.png" width="31%" alt="眠绢·哈欠收藏卡">
</p>

全部七张成品已放在 [`docs/cards/`](docs/cards)：`001_mossdrop.png` 到 `007_duskparasol.png`，统一 720×1000，带真正的透明圆角，可直接叠在壁纸或直播间背景上。

## 🛠️ 三行命令开始玩

需要 **Python 3.10 或更新版本**。唯一运行时依赖是 Pillow。

```bash
git clone https://github.com/passlife02/mythlings.git
cd mythlings
pip install -e ".[dev]"
```

<details>
<summary>更稳妥的虚拟环境写法（Windows / macOS / Linux）</summary>

```bash
python -m venv .venv
# Windows PowerShell:  .venv\Scripts\Activate.ps1
# macOS / Linux:        source .venv/bin/activate
pip install -e ".[dev]"
```

</details>

装好后终端里就多了一个叫 `mythlings` 的小命令：

```text
$ mythlings show 004

No.004  眠绢·哈欠  /  YAWN VEIL
「旧梦图书管理员」 · 梦游派 · 梦系 · 稀有度 4✦✦✦✦

“嘘——它正在替你把噩梦叠好收起来。”
...
小小魔法 · 一页好梦：轻轻翻一页空气，就能把刚才的坏梦改成去海边捡贝壳的版本。
灵光 96  亲和 68  顽皮 29  勇气 54
```

| 命令 | 作用 |
| :--- | :--- |
| `mythlings list` | 列出七只小神话的编号、名字、派系与稀有度 |
| `mythlings show 004` / `mythlings show yawnveil` | 在终端翻开某一只的完整档案，编号或 id 都行 |
| `mythlings art` | 用 Pillow 重画七张收藏卡和夜游横幅 |
| `mythlings build` | 重画美术并重新打包 `docs/index.html` |
| `mythlings forge --out build/raw --install` | 调用随仓库附带的像素引擎，把七只小家伙重新“铸造”成 vivid 动画 GIF；再加 `mythlings build` 就会更新整本图鉴 |
| `mythlings --version` | 查看版本，当前 `1.0.0` |

### 🧪 自己验一遍

```bash
python -m unittest discover -s tests -v
```

15 个测试覆盖：七只角色资料完整且唯一、GIF 帧数与循环信息（合计 45 帧）、卡片尺寸与透明圆角、横幅尺寸、离线 HTML 无外链无占位符、CLI 输出/错误码/自定义输出目录，以及从生成引擎重铸七只 GIF 的完整流程。当前状态：**15 / 15 通过**。

浏览器侧的交互也实际跑过：收藏盖章 → 刷新后保留；档案焦点进入对话框、关闭后回到卡片；`←` `→` `Esc` 键盘操作；从页面保存出来的 PNG 以 `89 50 4E 47` 开头；手机宽度 `390 px` 时页面宽度也是 `390 px`。

## 🌱 它从哪里长出来

这个项目的起点是开源仓库 [MozeeB/pixel-asset-gen](https://github.com/MozeeB/pixel-asset-gen)（MIT）。上游用纯 Pillow 在代码里画出了 186 个通用游戏素材，风格偏古朴的 cel-shaded 像素画。

我们没有把它换个名字就交差，而是做了一层完整的**原创改编**：

| 上游提供的能力 | Mythlings 做了什么 |
| :--- | :--- |
| 一个通用像素素材生成引擎 | 把它当作“铸造厂”，固定使用 `vivid` 画风、8 倍 GIF 导出，只生成被选中的七个基础物种 |
| 一群通用 RPG 敌人 | 重新包装成七只原创小神话：露团、雾莓、蜜岩、眠绢、芽灯、糖骨、夜伞，各有独立档案、性格、魔法、故事和配色 |
| 原始 sprite sheet 与调色板 | 新增整套 **收藏卡 OS**：720×1000 透明圆角卡、四颗手绘稀有度星、元素印章、自动换行签名台词、四维属性面板 |
| — | 新增 **离线互动图鉴**：单 HTML 内嵌全部动画与卡片，粉彩卡片 + 深夜星空两种视觉语言，支持档案弹窗、键盘导航、随机夜游、本地收藏簿、PNG 导出与移动端适配 |
| — | 新增 **Python 包与 CLI**：`list / show / art / build / forge`，一条命令即可从生成引擎重铸 GIF → 重绘卡片 → 重建图鉴 |

> 更完整的来源、上游 commit 与新增内容清单见 [`THIRD_PARTY.md`](THIRD_PARTY.md)。上游的 MIT 许可保留在 [`LICENSE`](LICENSE)，本项目的原创改编层同样以 MIT 发布。

### 🗂️ 仓库里都有什么

```text
mythlings/
├─ 📖 docs/                         ← 可以直接打开的成品都在这里
│  ├─ index.html                    ← 单文件离线图鉴（约 690 KB）
│  ├─ banner.png                    ← README 横幅 / 夜游主题图
│  ├─ preview.png · gallery.png     ← 桌面端首屏与七卡总览
│  ├─ profile.png                   ← 档案弹窗截图
│  └─ cards/001_mossdrop.png …      ← 七张 720×1000 透明收藏卡
├─ 🎨 mythlings/                    ← 原创改编层（Python 包）
│  ├─ art/                          ← 七只 vivid 动画 GIF，共 45 帧
│  ├─ catalog.py                    ← 角色圣经：全部世界观数据
│  ├─ render.py                     ← Pillow 绘制：卡片、星标、夜游横幅
│  ├─ codex.py · codex_template.html← 单文件图鉴构建器与界面模板
│  ├─ forge.py                      ← 调用上游引擎重铸七个物种
│  └─ cli.py · __main__.py          ← mythlings 命令
├─ ⚙️ engine/ · pipeline/ · sprites/ · generate_assets.py
│                                   ← 上游 pixel-asset-gen 生成引擎（MIT）
├─ 🧪 tests/                         ← 15 个 unittest 测试
├─ pyproject.toml                   ← 可安装的 Python 项目配置
├─ THIRD_PARTY.md                   ← 来源与改编说明
└─ LICENSE                           ← MIT
```

### 🎨 为什么是深空 + 粉彩？

因为“夜行图鉴”的体验应该是：**外面是安静的深夜，翻开的每一页却是暖的。** 深靛色夜空负责让人慢下来，粉绿、淡紫、流金和樱粉的七张卡片负责一只接一只亮起来。标题用厚重的衬线中文，参数和小标签用等宽字，圆角胶囊和手绘四角星把“博物学档案”的距离感收回来一点——这也是这个仓库的 README 想做的事：少一点参数墙，多一点看得见的呼吸。

## 📄 License

[MIT](LICENSE) © 2026 passlife02 and Mythlings contributors · 上游生成引擎 © 2026 The pixel-asset-gen authors.

<div align="center"><sub>MADE OF PIXELS & IMAGINATION · 夜深了，小小神话醒来。</sub></div>
