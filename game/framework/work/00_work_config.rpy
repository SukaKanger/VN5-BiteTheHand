# ============================================================================
#  VN5《召厄之宴》· 作品配置（本工程唯一允许手写的作品参数文件）
#  禁止在此改样式 / 点位 / 字号 / 圆角 / 间距；只允许下列参数。
#  本文件是本部主题、作品标识、背景钩子、隔离标识的单一真源。
# ============================================================================

# ---- 作品标识 ----
define WORK_ID = "vn5"
define WORK_SLUG = "zhaoeyan"
define WORK_TITLE_ZH = "召厄之宴"
define WORK_TITLE_EN = "BitetheHand"
# 发行 / 构建用 ASCII 名：带本部标识，与其余六部不重。
define WORK_BUILD_NAME = "BitetheHand"
# Android / 发行包名：本部独立命名空间。
define WORK_PACKAGE = "com.sukakanger.zhaoeyan"
define WORK_PUBLISHER = "SukaKanger Produced。"

# ---- P0 开局三门槛差异绑定 ----
# 自由命名：不锁姓氏（空串）。
define WORK_NAME_PREFIX = ""
# 主角默认名：待剧情 / 角色专线定名；当前留空，回落母版默认名「林默」，不得臆造中文名。
# 定名后在此一行替换即可（单点配置，勿散落他处）：
# define WORK_DEFAULT_PLAYER = "〈本部默认名〉"
# 现有取名屏名（回灌通用取名组件到位后切换为新组件屏名）。
define WORK_NAME_SCREEN = "fv_name_entry"
# 开局设置页底部主按钮文案（按本部宴席灾厄气质定制，七部不重复）。
define WORK_START_BUTTON = "赴宴，落座桌尾"

# 逐字打字音绑定（素材全部取自本部既有 audio/ui，不新生成）；留空列表 = 静音。
define WORK_TYPE_SOUND_ENABLED = False
define WORK_TYPE_TICKS = ["audio/ui/type_2.wav", "audio/ui/type_3.wav", "audio/ui/type_1.wav"]
define WORK_TYPE_TICK_VOLUME = 0.22

# ---- 版本档位（单一真值落点；外部 / 内部 / 构建版本由 core/50_ui_version.rpy 同源拼出）----
# 外部 1.28.2-5-beta ｜ 内部 120260002 ｜ 构建 1.28.2
# core 在 init -6 读取，故必须在下方 init -50 python 块里挂到 store，define 优先级太晚不生效。

# ---- Logo（路径全部走本部配置，不硬编码共用图）----
define WORK_LOGO_SRC = "images/branding/logo_hq_vn5.png"
define WORK_LOGO_W = 820
define WORK_LOGO_H = 461
define WORK_LOGO_DW = 498
define WORK_LOGO_DH = 280
define WORK_LOGO_TOP = 56
# perf_20261209：可见字形 bbox（x,y,w,h，源图像素）；按 alpha>128 离线测得
# (404,280,1646,936) → w1242 h656 aspect1.893，去除上下左右透明边距后等比缩放，不拉伸。
define WORK_LOGO_BBOX = (405, 280, 1241, 655)
define WORK_LOGO_CENTER_X = 0.5
define WORK_LOGO_TOP_MARGIN = 60
define WORK_LOGO_MAX_H = 0

# ---- 背景钩子（主菜单 / 场景 / 加载屏，全部指向本部 game/images/bg 下的 jpg）----
define WORK_BG_DAY        = "images/bg/VN5-005.jpg"
define WORK_BG_NIGHT      = "images/bg/VN5-017.jpg"
define WORK_BG_MENU_DAY   = "images/bg/VN5-005.jpg"
define WORK_BG_MENU_NIGHT = "images/bg/VN5-017.jpg"   # 旧宴厅（夜间）
define WORK_BG_LOADING    = "images/bg/VN5-001.jpg"

# ---- 本部色板（取值为本部独立配色；键名沿用引擎令牌别名，禁止在模块里写死色值）----
define WORK_PALETTE = {
    "FV_GOLD": "#c9a24a",
    "FV_GOLD_SOFT": "#D5B672",
    "FV_GOLD_DIM": "#8D7134",
    "FV_INK": "#efe5d0",
    "FV_DIM": "#a69175",
    "FV_FAINT": "#6C5E4C",
    "FV_PANEL": "#151217",
    "FV_PANEL_HI": "#1e181d",
    "FV_PAPER": "#d9c8a7",
    "FV_PAPER_HI": "#DECFB2",
    "FV_PAPER_INK": "#241b18",
}

# ---- 剧情 / 角色钩子（显示名 → 立绘 tag；与 characters_vn5_register.rpy 同口径）----
define WORK_NAME_TO_TAG = {
    "尼基塔斯": "pyros",
    "科斯塔斯": "syros",
    "尼科斯": "nestor",
    "塞奥多罗斯": "orion",
    "米海尔": "milos",
    "马科斯": "thrax",
    "帕夫洛斯": "dorus",
    "迪米特里": "nereus",
}
define WORK_BUST_CROP = {
    "dorus": (657, 180, 380, 380),
    "milos": (474, 58, 380, 380),
    "nereus": (416, 35, 620, 620),
    "nestor": (518, 56, 402, 402),
    "orion": (592, 60, 380, 380),
    "pyros": (517, 58, 380, 380),
    "syros": (458, 58, 380, 380),
    "thrax": (517, 36, 615, 615),
}

# ---- 发行 / 社交外链（七部统一版式；无独立发行页时走 VLink 兜底）----
define WORK_URL_VLINK  = "https://vlink.cc/sukakanger"
define WORK_URL_ITCH   = ""   # 独立发行页；留空则自动用 VLink 兜底
define WORK_URL_GITHUB = "https://github.com/SukaKanger/VN5-BiteTheHand"
define WORK_URL_BILI   = "https://space.bilibili.com/"
define WORK_URL_AFDIAN = "https://afdian.com/a/sukakanger"
define WORK_URL_DOUYIN = "https://www.douyin.com/"
define WORK_URL_YUEDONG = ""  # 悦动字体：既有工程/配置未检索到精确链接，先挂同风格按钮记为待补

# ---- 计数口径：必须在 core init -6 读取前生效，故用 init -50 提前赋值 ----
init -50 python:
    store.WORK_CHAPTER_TOTAL = 28
    store.WORK_CG_TOTAL      = 33
    store.WORK_ENDING_TOTAL  = 7

    # 版本档位（早于 core init -6 读取）
    store.WORK_VERSION_MAJOR    = 1
    store.WORK_VERSION_YEAR     = 2026
    store.WORK_VERSION_CHAPTERS = 28
    store.WORK_VERSION_PATCH    = 2
    store.WORK_VERSION_STAGE    = "5-beta"

    store.WORK_BUILD_NAME = "BitetheHand"

    # 完整发行名：作品前缀 + 构建名 + 版本段（由 WORK_VERSION_* 拼，不手写版本号）+ 平台后缀。
    # 七部共用同一拼合规则；build.name / executable_name / 包名 / 内层目录统一取完整发行名。
    store.WORK_RELEASE_PREFIX = "FluffVN-VN5"
    _rel_tag = "%d.%d.%d-%s" % (
        store.WORK_VERSION_MAJOR,
        store.WORK_VERSION_CHAPTERS,
        store.WORK_VERSION_PATCH,
        store.WORK_VERSION_STAGE,
    )
    store.WORK_RELEASE_BASE = "%s-%s-%s" % (
        store.WORK_RELEASE_PREFIX,
        store.WORK_BUILD_NAME,
        _rel_tag,
    )
    store.WORK_RELEASE_NAME = store.WORK_RELEASE_BASE

    # ---- CG 对齐结论（28 槽；2026-12-03 第三轮：设定/接线已对齐，28 槽全部可玩到达）----
    # 历史 blocked/pending 已解除：道具 / 名录 / 身份冲突改由正文设定与接线对齐（见 canon 出场矩阵）。
    # 残余母版瑕疵（旧导出档、cg13 底部水印、个别背景物种映射）不入运行时闸门，台账留档待母版重导。
    store.WORK_CG_BLOCKED = set()
    store.WORK_CG_PENDING = set()

    # CG 焦点表（仅 16:9 档裁切使用；20:9 全画幅不裁，21:9 走 cover 安全裁）：
    #   left / center / right 对应 2400 源图左裁 0 / 240 / 480 px；理由逐张看图登记。
    store.WORK_CG_FOCUS = {
        "cg01": ("center", "狐左跪割掌滴血、Argos 右跪捧盘，血盘居中轴，居中裁两人皆全"),
        "cg02": ("right",  "龙在右半窗现身受光、两点冷光，狐为左前景背影；右裁保龙，左巷暗部可裁"),
        "cg03": ("center", "狐左倒币、龙右抓币又撒回，钱堆案面居中"),
        "cg04": ("center", "狐左下按契皮、龙右上 traced 金纹，皮面居中"),
        "cg05": ("center", "龙左踹粮垛、狐中火把、Argos 右砸门板，三人横贯中轴"),
        "cg06": ("center", "狐近景主体居右中，金纹沿前臂走中轴，烛火在右缘"),
        "cg07": ("center", "犬左钉狗牌、狐右解绳递牌抱匣，木柱与铜牌居中"),
        "cg08": ("center", "狐远左抱匣、Orion 白狮王座居中、Zeno 主教右递火漆，王座为焦点"),
        "cg09": ("center", "狐左撑桌、狮右拇指推图，国境线铺案中段"),
        "cg10": ("right",  "龙与白布在右窗垂挂，楼下狐挥旗为远景陪体；右裁保窗龙与白布"),
        "cg11": ("center", "狐近景居中右，契纸与匣压在胸前三分"),
        "cg12": ("center", "狐左翻登记簿、龙中右抽骨灰砖、Asbolos 猫右递空瓶，架阵居中"),
        "cg13": ("center", "狐左探头、猫右持放大镜，摊册居中（母版待重导去水印）"),
        "cg14": ("center", "狐左端碗、豹中揭锅盖、龙右门探身，锅灶居中"),
        "cg15": ("left",   "断臂狼（犬型）在左半主体拄杖，狐抱匣在右侧陪衬；左裁保残臂与狼，右契架暗部可裁"),
        "cg16": ("center", "狐左落座、虎右推账册过桌，账册铺案中央"),
        "cg17": ("center", "〔blocked〕龙左压秤盘、狐右扶秤杆，金秤居中；秤盘道具与正文冲突待解锁"),
        "cg18": ("center", "狐左对镜整衣、镜影在右，铜镜中轴偏右"),
        "cg19": ("center", "犬/龙左右撕契、狐中接碎纸、猫捧池，碎纸金纹落池中轴"),
        "cg20": ("right",  "暴走龙占右三分之二撑地变大，狐在左下退避；右裁保巨影龙，左残垣暗部可裁"),
        "cg21": ("center", "长案七椅对称，狐右扣牌、名册居案中"),
        "cg22": ("center", "长宴桌阵纵深居中，递盘在近景中轴"),
        "cg23": ("center", "龙左划图、狮中后抱臂、虎狐右记按卷，地图铺案中段"),
        "cg24": ("center", "〔blocked〕持勺者左、龙右探手，名牌长案居中；物种冲突待解锁"),
        "cg25": ("center", "犬左压狗牌、狐中抽契纸、猫右落笔，契案居中"),
        "cg26": ("center", "狮左持杖、狐中按印、龙右压角，分治图居中"),
        "cg27": ("center", "八人围八角案按印，指印单居中（物种待逐人核对）"),
        "cg28": ("center", "狐前景左卷契推桌、龙中压案，犬猫两侧后景"),
    }

# 单色 LOGO 遮罩（20261214）
define WORK_LOGO_MASK = "images/branding/logo_hq_vn5.png"
