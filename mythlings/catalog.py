"""The hand-written soul of the collection.

Every creature has a sprite slug, a palette, a voice and a few field notes.
Keeping the editorial layer separate from the sprite engine is intentional:
you can rewrite a mythling without touching a single pixel.
"""

from __future__ import annotations

from dataclasses import dataclass, field

STAT_NAMES = ("灵光", "亲和", "顽皮", "勇气")
RARITY_MAX = 4


@dataclass(frozen=True)
class Mythling:
    id: str
    number: str
    sprite: str
    base: str
    name_cn: str
    name_en: str
    title: str
    temper: str
    element: str
    rarity: int
    accent: str
    accent_deep: str
    soft: str
    quote: str
    lore: str
    ability_name: str
    ability: str
    stats: dict[str, int]
    habitat: str
    active_at: str
    size: str
    diet: str
    keeper_note: str
    dedications: tuple[str, ...] = field(default_factory=tuple)

    def as_dict(self) -> dict:
        data = dict(self.__dict__)
        data["stats_list"] = [
            {"label": name, "value": self.stats[name]} for name in STAT_NAMES
        ]
        data["stars"] = "✦" * self.rarity + "✧" * (RARITY_MAX - self.rarity)
        return data


CATALOG: tuple[Mythling, ...] = (
    Mythling(
        id="mossdrop", number="001", sprite="slime", base="slime",
        name_cn="露团·莫斯", name_en="MOSS DROP", title="晨露收藏家",
        temper="温柔派", element="苔", rarity=2,
        accent="#49B96A", accent_deep="#1F7A45", soft="#DFF3D2",
        quote="它把整个早晨，含在嘴里慢慢化开。",
        lore="苔庭里最早醒来的小东西。昨夜接住的每一滴露水，它都会按甜度排好队，再决定先喝哪一滴。走路很慢，因为舍不得踩疼路过的三叶草。",
        ability_name="露珠暂停", ability="能让一滴露水停在半空三秒，刚好够路过的蜗牛看清彩虹。",
        stats={"灵光": 62, "亲和": 91, "顽皮": 34, "勇气": 48},
        habitat="苔庭 · 雨后石阶", active_at="清晨", size="7 cm", diet="露水、薄荷糖霜",
        keeper_note="喜欢被轻轻戳一下。如果它打了个透明的嗝，别慌，那是在说谢谢。",
    ),
    Mythling(
        id="mistberry", number="002", sprite="slime_blue", base="slime_blue",
        name_cn="雾莓·波波", name_en="MISTBERRY BOB", title="雾港邮差",
        temper="淘气派", element="雾", rarity=3,
        accent="#9A6BFF", accent_deep="#5B32B8", soft="#EADFFF",
        quote="迷路的时候，跟着它的小气泡走。",
        lore="雾港码头的全职邮差，把那些没好意思说出口的话装进小气泡，贴上一朵浪花的邮票。偶尔会偷看明信片，但看完总会多送一个拥抱。",
        ability_name="延时回声", ability="能把一句好话复述三遍：第一遍给耳朵，第二遍给心，第三遍给明天。",
        stats={"灵光": 88, "亲和": 74, "顽皮": 56, "勇气": 41},
        habitat="雾港 · 生锈的旧码头", active_at="黄昏涨潮时", size="9 cm", diet="蓝莓汽水",
        keeper_note="打嗝会冒出星形泡泡。千万别在图书馆逗它笑。",
    ),
    Mythling(
        id="honeystone", number="003", sprite="slime_red", base="slime_red",
        name_cn="蜜岩·琥珀", name_en="HONEYSTONE", title="烬谷甜点师",
        temper="元气派", element="金", rarity=3,
        accent="#F2AC3D", accent_deep="#A65F0B", soft="#FFECC0",
        quote="外壳是硬的，心是流心。",
        lore="烬谷火山口年纪最小的甜点师，体温常年保持在四十二度，拥抱一次相当于烤了三秒钟的小太阳。它把冷却的岩浆搓成麦芽糖，分给每一个打喷嚏的旅人。",
        ability_name="糖心护盾", ability="受惊时会快速焦化一层脆糖壳，温度刚好能捂热一双冻僵的手。",
        stats={"灵光": 67, "亲和": 83, "顽皮": 72, "勇气": 77},
        habitat="烬谷 · 窑洞甜品铺", active_at="正午", size="11 cm", diet="烤栗子、火山盐",
        keeper_note="生气时会变成焦糖色。别担心，这次脾气只持续五秒——然后它会问你要不要添糖。",
    ),
    Mythling(
        id="yawnveil", number="004", sprite="ghost", base="ghost",
        name_cn="眠绢·哈欠", name_en="YAWN VEIL", title="旧梦图书管理员",
        temper="梦游派", element="梦", rarity=4,
        accent="#8D7CF0", accent_deep="#4D3CB5", soft="#E6E0FF",
        quote="嘘——它正在替你把噩梦叠好收起来。",
        lore="住在月台旧剧院的幕布后面，专门收集没做完的梦。晾干以后折成小纸船，放进每个失眠者的枕头底下。走路没有声音，打哈欠倒是整个街区都听得见。",
        ability_name="一页好梦", ability="轻轻翻一页空气，就能把刚才的坏梦改成去海边捡贝壳的版本。",
        stats={"灵光": 96, "亲和": 68, "顽皮": 29, "勇气": 54},
        habitat="月台 · 打烊的旧剧院", active_at="午夜", size="14 cm", diet="薰衣草茶的热气",
        keeper_note="被夸奖时会害羞地变透明，只剩两只蓝色小眼睛浮在空气里。",
        dedications=("封面担当", "睡前一页"),
    ),
    Mythling(
        id="sproutgoblin", number="005", sprite="goblin", base="goblin",
        name_cn="芽灯·古鲁", name_en="SPROUT GOBLIN", title="沼地点灯匠",
        temper="淘气派", element="芽", rarity=2,
        accent="#74C96F", accent_deep="#2C7F46", soft="#E2F4D5",
        quote="每一个不起眼的角落，都值得一盏小灯。",
        lore="头顶两撮会发光的嫩芽是它的矿灯，入夜后就在露水沼泽替晚归的甲虫照路。收费很公道：一颗浆果，或者一个新鲜的笑话。",
        ability_name="芽光引路", ability="把两片芽叶摇成小灯笼，照亮三步以内最想见到的那个人。",
        stats={"灵光": 58, "亲和": 80, "顽皮": 93, "勇气": 65},
        habitat="露水沼泽 · 萤火木栈道", active_at="入夜", size="18 cm", diet="浆果、烤蘑菇",
        keeper_note="说谎时耳尖的芽会向左歪。它现在没有说谎——它只是想了想要不要把你藏进今天的晚安故事里。",
    ),
    Mythling(
        id="sugarbone", number="006", sprite="skeleton", base="skeleton",
        name_cn="糖骨·咔哒", name_en="SUGARBONE RATTLE", title="考古系实习生",
        temper="好奇派", element="砂", rarity=3,
        accent="#DEA15A", accent_deep="#8A5520", soft="#F7E5C7",
        quote="别怕，它只是想借你的影子，研究一下古代壁画。",
        lore="从博物馆仓库里醒来的小骨架，把掉落的星尘当作恐龙化石认真编号。它有一本比身体还大的笔记本，封面上写着：《关于昨天那片落叶的十万个为什么》。",
        ability_name="化石低语", ability="把耳朵贴在石头上，就能听见三百年间所有路过这里的风说过的话。",
        stats={"灵光": 84, "亲和": 61, "顽皮": 70, "勇气": 58},
        habitat="砂海 · 自然历史博物馆", active_at="下午茶时间", size="19 cm", diet="牛奶、钙片糖",
        keeper_note="打喷嚏时右手臂会自己挥一挥，像在说“你好，我是学考古的”。牙齿很白，因为每天用月光刷牙。",
    ),
    Mythling(
        id="duskparasol", number="007", sprite="bat", base="bat",
        name_cn="夜伞·噗噗", name_en="DUSK PARASOL", title="晚霞裁缝",
        temper="元气派", element="夜", rarity=3,
        accent="#EE7FAF", accent_deep="#A53A70", soft="#FADDE9",
        quote="它把黄昏剪成两半：一半披风，一半晚霞。",
        lore="倒挂在钟楼屋檐下的小裁缝，最爱用晚霞的边角料给自己缝斗篷。两只耳朵能听见云朵换衣服的沙沙声，所以总比天气预告早半小时知道要下雨。",
        ability_name="暮色斗篷", ability="抖开斗篷就能把身后三步染成温柔的玫瑰色，适合告别，也适合重逢。",
        stats={"灵光": 79, "亲和": 66, "顽皮": 86, "勇气": 73},
        habitat="钟楼 · 第五级屋檐", active_at="晚霞落幕", size="翼展 16 cm", diet="夜花蜜、月桂糖",
        keeper_note="第一次见人会害羞地假装自己是一把伞。你可以配合地问一句：“请问，今天会下雨吗？”",
    ),
)

BY_ID = {m.id: m for m in CATALOG}
BY_NUMBER = {m.number: m for m in CATALOG}


def get(key: str) -> Mythling:
    """Look up by id or by three-digit serial number."""
    key = str(key).strip().lower()
    if key in BY_ID:
        return BY_ID[key]
    if key in BY_NUMBER:
        return BY_NUMBER[key]
    raise KeyError(f"no such mythling: {key!r}")
