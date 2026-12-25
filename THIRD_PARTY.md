# 开源来源与改编说明

Mythlings（小神话夜行图鉴）不是从零开始的像素绘制器。它站在一个优秀的开源项目肩膀上：

| 项目 | 用途 | 许可 |
| :--- | :--- | :--- |
| [MozeeB/pixel-asset-gen](https://github.com/MozeeB/pixel-asset-gen) · commit `9fad12beaa0b1f5b9a52a2cc2fb9dd7efcacfde1` | 程序化像素小怪生成引擎；本项目引入其 `engine/`、`pipeline/`、`sprites/`、`generate_assets.py` 与 `requirements.txt` | MIT，原始许可见 [LICENSE](LICENSE) |

上游项目使用 **vivid** 画风生成了一套通用 RPG 敌人素材（史莱姆、幽灵、哥布林、骷髅、蝙蝠等）。Mythlings 没有改动上游引擎的绘制内核，而是把它当作自己的“铸造厂”：更换原创角色设定、裁定只生成七只基础小怪并强制 `--look vivid --gif --gif-scale 8`，然后把冷冰冰的生成结果包装成一本有叙事、有收藏感、有离线展览的图鉴。

## 我们在上游之上新增了什么

- **七只原创角色与完整世界观**：名字、称号、派别、元素、稀有度、四维属性、栖息地、食性、小小魔法、饲养员悄悄话，全部收录于 `mythlings/catalog.py`。
- **整套视觉系统**：`mythlings/render.py` 使用 Pillow 现场绘制 720×1000 圆角透明收藏卡与 1280×460 夜游横幅，包括专属配色、光环轨道、手绘星标、元素印章与自动换行排版。
- **单文件离线图鉴**：`mythlings/codex.py` + `codex_template.html` 把动画、卡片与角色资料全部内嵌进一个 HTML。支持详情弹窗、键盘翻页、随机夜游、打印级 PNG 卡面下载、稀有度盖章与本地收藏簿（localStorage）。
- **可复现的铸造流水线**：`mythlings/forge.py` 调用上游引擎重新生成七只小怪的 45 帧 vivid 动画并安装进包内；`python -m mythlings forge` 可一键重铸。
- **命令行与测试**：`python -m mythlings list / show / build / art / forge`；`tests/` 覆盖目录完整性、美术资源、卡片渲染、离线约束与铸造流程。

## 许可

上游代码与衍生代码继续采用 MIT License；Mythlings 新增的原创角色设定、故事文本、卡片版面、横幅与图鉴程序同样以 MIT 发布。原始版权许可见 [LICENSE](LICENSE)。
