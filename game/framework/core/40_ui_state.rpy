# ============================================================================
#  FluffVN shared UI · 核心状态层
#  ----------------------------------------------------------------------------
#  跨章进度、界面偏好、字号档位与存档元数据的单一真值。
#  母版 = VN3《光蚀之处》core/00_state.rpy；作品差异项全部走 00_flavor.rpy。
#  规则：
#   1) 跨章状态一律 default 声明（存档兼容）
#   2) 字号三档：小 26 / 标准 30 / 大 34，默认标准，落 persistent
#   3) 存档：自动 5 槽，手动 9 页 × 6 槽
#  防坑 #1：屏幕内临时态用 screen-local 变量；本文件只放跨屏 / 持久化真值，
#           不与 ToggleVariable / SetVariable 抢同名全局。
# ============================================================================

define fv_linmo = Character("[fv_player]", what_color="#5A3A28")

init -6 python:

    # 字号三档（小 / 标准 / 大），对白与人名字号实时读这里。
    FV_TEXT_SCALES = [
        ("小", 26),
        ("标准", 30),
        ("大", 34),
    ]

    # 占位默认值；具体计数 / 主角名在 init python 阶段按作品配置回填。
    FV_DEFAULT_VALUES = {
        "fv_chapter_id":    "ch01",
        "fv_chapter_no":   0,
        "fv_chapter_title": "",
    }


# ---------- 跨章状态（default，存档兼容） ----------

default fv_chapter_id    = "ch01"
default fv_chapter_no    = 0
default fv_chapter_title = ""
default fv_player        = fv_get("default_player")
default fv_name_input    = ""
default fv_notice_shown  = False


# ---------- 界面偏好（落 persistent；键名带内部前缀，避免各部撞车） ----------

default persistent.vn5_ambience   = "auto"      # auto / day / night
default persistent.vn5_chapters   = set()
default persistent.vn5_cg         = set()
default persistent.vn5_endings   = set()
default persistent.vn5_text_scale = 1           # 0 小 / 1 标准 / 2 大
default persistent.notice_ack     = False
default persistent.notice_hide    = False
default persistent.notice_menu_closed = False
default persistent.vn5_pending_given = ""
default persistent.vn5_last_given = ""
default persistent.reduce_motion = False

# 逐字打字音预留开关：默认关闭；本模子不实现任何播放逻辑，接引擎层后再启用。
default persistent.fv_type_sound_enabled = False


init python:

    import datetime
    import re

    # ---- 作品计数 / 命名（init 0 读取 WORK_* define，缺省回退母版口径）----
    FV_CHAPTER_TOTAL = fv_get("chapter_total")
    FV_CG_TOTAL      = fv_get("cg_total")
    FV_ENDING_TOTAL  = fv_get("ending_total")
    FV_CG_IDS        = ["cg%02d" % i for i in range(1, FV_CG_TOTAL + 1)]
    FV_NAME_PREFIX   = fv_get("name_prefix")

    # ---------- 主角命名 ----------

    def fv_valid_player_name(name):
        """留空合法（走默认名）；非空须 1–4 字且仅中文/英文/数字/下划线。"""
        name = (name or "").strip()
        if not name:
            return True
        if len(name) > 4:
            return False
        return bool(re.match(r"^[0-9A-Za-z_\u4e00-\u9fff]+$", name))

    def fv_stage_player_name(given):
        given = (given or "").strip()
        if not fv_valid_player_name(given):
            return False
        persistent.vn5_pending_given = given
        return True

    def _fv_player_surname(player):
        if not player:
            return ""
        # 纯 ASCII：整名作姓；含中文取首字作姓。
        if all(ord(c) < 128 for c in player):
            return player
        return player[0]

    def fv_build_name_pairs():
        """默认称呼 → 玩家称呼 的替换对（长串优先，避免子串先命中）。"""
        default = fv_get("default_player")
        player = store.fv_player
        surname_def = getattr(store, "WORK_PLAYER_SURNAME", "") or ""
        aliases = getattr(store, "WORK_PLAYER_ALIASES", {}) or {}
        pairs = []
        if default and player and default != player:
            pairs.append((default, player))
        ps = _fv_player_surname(player)
        if surname_def and ps and surname_def != ps:
            for _form in aliases.get("honorific", []):
                pairs.append((_form, ps + "大人"))
            for _form in aliases.get("diminutive", []):
                pairs.append((_form, "小" + ps))
        pairs.sort(key=lambda p: len(p[0]), reverse=True)
        return pairs

    def fv_text_filter(text):
        """统一文本替换层：对白 / 旁白 / 选项 / 回想 / CG 字幕走过这里。"""
        if not text:
            return text
        pairs = getattr(store, "_fv_name_pairs", None) or []
        for old, new in pairs:
            if old and old in text:
                text = text.replace(old, new)
        return text

    def fv_apply_player_name():
        pending = getattr(persistent, "vn5_pending_given", None)
        default = fv_get("default_player")
        if pending and fv_valid_player_name(pending):
            store.fv_player = pending
            persistent.vn5_last_given = pending
        else:
            store.fv_player = default
            persistent.vn5_last_given = ""
        persistent.vn5_pending_given = None
        store._fv_name_pairs = fv_build_name_pairs()
        # 统一替换层：不只改 Character 显示名，正文写死的默认名也在此替换。
        config.say_menu_text_filter = fv_text_filter

    # ---------- 进度统计 ----------

    def fv_progress():
        valid_ch = {"ch%02d" % i for i in range(1, FV_CHAPTER_TOTAL + 1)}
        ch = len((persistent.vn5_chapters or set()) & valid_ch)
        cg = len((persistent.vn5_cg or set()) & set(FV_CG_IDS))
        end = len(persistent.vn5_endings or set())
        return (min(ch, FV_CHAPTER_TOTAL),
                min(cg, FV_CG_TOTAL),
                min(end, FV_ENDING_TOTAL))

    # ---------- 章节 / 结局解锁记录（set 去重，老存档兼容） ----------

    def fv_unlock_chapter(ch_id):
        """记录已读章节，并把当前章节元数据写回 store，存档卡才能显示章号。"""
        bag = getattr(persistent, "vn4_chapters", None)
        if not isinstance(bag, set):
            bag = set()
        bag.add(ch_id)
        persistent.vn5_chapters = bag

        store.fv_chapter_id = ch_id
        digits = re.sub(r"\D", "", str(ch_id))
        store.fv_chapter_no = int(digits) if digits else 0
        store.fv_chapter_title = ""

    def fv_unlock_ending(end_id):
        """记录已达成结局。set 语义：重复达成 / 读档重进不会重复 +1。"""
        bag = getattr(persistent, "vn4_endings", None)
        if not isinstance(bag, set):
            bag = set()
        bag.add(end_id)
        persistent.vn5_endings = bag

    # ---------- 主菜单氛围（白天 / 夜晚 / 跟随时间） ----------

    def _fv_ambience_mode():
        mode = getattr(persistent, "vn4_ambience", "auto")
        if mode not in ("auto", "day", "night"):
            mode = "auto"
        return mode

    def fv_is_day():
        mode = _fv_ambience_mode()
        if mode == "day":
            return True
        if mode == "night":
            return False
        return 6 <= datetime.datetime.now().hour < 18

    def fv_day_bg_ok():
        return renpy.loadable(fv_get("bg_day"))

    def fv_cycle_ambience():
        cur = _fv_ambience_mode()
        persistent.vn5_ambience = {"auto": "day", "day": "night", "night": "auto"}[cur]
        renpy.restart_interaction()

    def fv_ambience_label():
        return {"auto": "跟随时间", "day": "白天", "night": "夜晚"}[_fv_ambience_mode()]

    # ---------- 字号 ----------

    def fv_dialogue_size():
        idx = getattr(persistent, "vn4_text_scale", None)
        if not isinstance(idx, int):
            idx = 1
        if idx < 0 or idx >= len(FV_TEXT_SCALES):
            idx = 1
        return FV_TEXT_SCALES[idx][1]

    def fv_name_size():
        return fv_dialogue_size()

    def fv_set_text_scale(index):
        persistent.vn5_text_scale = max(0, min(len(FV_TEXT_SCALES) - 1, int(index)))
        renpy.restart_interaction()

    # ---------- 减少动画 ----------

    def fv_toggle_reduce_motion():
        persistent.reduce_motion = not bool(persistent.reduce_motion)

    def fv_reduce():
        return bool(persistent.reduce_motion)

    def fv_toggle_type_sound():
        persistent.fv_type_sound_enabled = not bool(getattr(persistent, "fv_type_sound_enabled", False))
        renpy.restart_interaction()

    # ---------- 错峰工具 ----------

    def fv_stagger(i, step=0.04, cap=0.40):
        """第 i 项的入场延迟，带封顶，避免长列表末尾等太久。"""
        return min(cap, max(0, i) * step)

    # ---------- 存档配置：自动 5 槽，手动 9 页 × 6 槽 ----------

    config.autosave_slots = 5
    config.has_autosave = True
    config.autosave_on_choice = True
    # 退出时自动存档会拍到主菜单 / 启动页，覆盖章节缩略图；关掉。
    config.autosave_on_quit = False

    def fv_save_json(d):
        """存档时回填章节上下文，供存档卡显示。"""
        d["fv_chapter_no"] = int(getattr(store, "fv_chapter_no", 0) or 0)
        d["fv_chapter"] = getattr(store, "fv_chapter_title", "") or ""
        d["fv_player"] = getattr(store, "fv_player", fv_get("default_player")) or fv_get("default_player")

    if fv_save_json not in config.save_json_callbacks:
        config.save_json_callbacks.append(fv_save_json)
