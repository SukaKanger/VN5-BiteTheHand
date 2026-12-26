# ============================================================
#  FluffVN 引擎 · 主菜单 + 右下发行区
#  ------------------------------------------------------------
#  母版 ui/fv_mainmenu.rpy 整屏照搬：沙金夜校底、大字流金 logo、
#  左侧沙金磨砂玻璃菜单条、右侧半透明玻璃进度卡、右下发行区与群号。
#  版式 / 点位 / 字号 / 间距 / 动效参数一律冻结；
#  仅落款出品方文案改走可选配置 WORK_PUBLISHER（缺省保留母版落款）。
#  社交外链与群号属作品发行信息，接入新作时由作品方替换，见 CLONE_SPEC。
# ============================================================

init offset = 1

# 主菜单背景：取作品配置 WORK_BG_MENU_NIGHT，cover 适配；减少动画时同图静态。

define FV_QQ_GROUP_URL = (
    "https://qun.qq.com/universal-share/share?ac=1&authKey=5Q69Rmy6XI3lLsq47j9PWIvTMA%2BHuabx8YWqCGA0bNz6n%2FEvUFEgG7t1SNlyRhUT"
    "&busi_data=eyJncm91cENvZGUiOiIxMTM0MjQwMTIyIiwidG9rZW4iOiJSWlN3VDMvUzhUcW9wV2R5c2tibmpYcFZpR242WlU5NVplN2JERzZQdjd6TkNjTStqWjFEMDNLa0NSOTVKMzVsIiwidWluIjoiMjc5MDYyMzIxMiJ9"
    "&data=gGL0V2YnhmORcwB8pjgnguQnORuaNpEp6Oztip7PG5KluRSHMZiagasbsZRPvs90HGq6QkBTBAyDO76-D8aKwQ"
    "&svctype=4&tempid=h5_group_info")


init python:

    # 落款出品方：作品配置可覆盖；缺省保留母版落款。
    WORK_PUBLISHER = getattr(store, "WORK_PUBLISHER", "SukaKanger Produced。")

    def fv_play_menu_music():
        """主菜单 BGM 兜底：config.main_menu_music 没接管时强制播本部主菜单曲。"""
        # 用别名导入，避免裸包导入覆盖 store.renpy 导出代理（详见 ui_audio.rpy 注释）。
        from renpy.audio import music as _music
        try:
            cur = _music.get_playing("music")
            if not cur or "bgm_vn5_title" not in str(cur):
                _music.play("audio/bgm/bgm_vn5_title.mp3", channel="music",
                                 loop=True, fadein=2.0, relative_volume=0.5)
        except Exception:
            pass


screen fv_menu_row(mtxt, mact, mok=True, delay=0.0, tstyle="fv_menu_button_text"):
    textbutton mtxt:
        action mact
        sensitive mok
        style "fv_menu_button"
        text_style tstyle
        at fv_slide_left(delay), fv_nudge(12), fv_press


screen main_menu():
    tag menu

    on "show" action Function(fv_play_menu_music)

    $ day = fv_is_day() and fv_day_bg_ok()
    $ m_sub = "#F3ECE0" if day else "#DCCDBC"
    $ m_gold = FV_GOLD
    $ m_faint = "#A8886F" if day else "#9E8571"
    $ _ma = fw_menu_anchors()
    $ _sp = _ma["portrait"]
    $ _lg = fv_logo_layout()

    # 背景分层走共享场景模块 fv_menu_background（单图 / 分层渐变自动分流），
    # 配色随本部令牌；后续暗角、灯光、Logo、菜单列沿用本部已验证版式。
    use fv_menu_backdrop(day)

    # —— 主标：正式 Logo（baked WebP；尺寸由 fv_logo_layout 按实时画布派生，等比不拉伸）——
    add Transform(WORK_LOGO_SRC, crop=_lg["crop"], zoom=(float(_lg["dh"]) / float(_lg["crop"][3])), xalign=0.5, ypos=_lg["top"]) at fv_title_breathe

    # —— 左侧菜单列：雾线式全透明，无底板、无边框，只有文字 ——
    vbox:
        xpos _ma["nav_x"]
        ypos _ma["nav_y"]
        spacing _ma["btn_gap"]
        xsize _ma["nav_w"]

        use fv_menu_row("开始新游戏", Start(), True, 0.04)
        use fv_menu_row("继续游戏", Continue(), renpy.newest_slot() is not None, 0.07)
        use fv_menu_row("读取存档", ShowMenu("load"), True, 0.10)
        use fv_menu_row("章节选择", ShowMenu("fv_chapter_select"), True, 0.13)
        use fv_menu_row("CG 画廊", ShowMenu("gallery"), True, 0.16)
        use fv_menu_row("设置", ShowMenu("preferences"), True, 0.19)

        # [D18] 角色档案入口：当前版本隐藏，代码保留待重做（未删除工程文件）。
        # 一键恢复：取消下一行注释即可把入口挂回主菜单；对应 characters 屏待重做后再接通。
        # use fv_menu_row("角色档案", ShowMenu("characters"), True, 0.22)

    # 左下：关于 / 退出（锚点驱动；竖屏居中）
    hbox:
        xpos _ma["quiet_x"]
        ypos _ma["quiet_y"]
        spacing 44

        textbutton "关于":
            style "fv_quick_button"
            text_style "fv_quick_button_text"
            text_size 22
            action ShowMenu("about")

        textbutton "退出":
            style "fv_quick_button"
            text_style "fv_quick_button_text"
            text_size 22
            action Quit(confirm=True)

    # 右侧：雾线式透明进度，无卡片、无边框，仅标题与细分隔线
    $ ch_n, cg_n, end_n = fv_progress()

    vbox:
        xpos _ma["card_x"]
        ypos _ma["card_y"]
        xsize _ma["card_w"]
        spacing 16

        text "进　度":
            size 17
            color FV_GOLD
            kerning 6
            font gui.bold_text_font
            outlines [(2, "#0B0806E6", 0, 1)]

        add Solid("#C9A46C") xysize (_ma["card_w"], 1) alpha 0.72

        fixed:
            xsize _ma["card_w"]
            ysize 40
            text "正文章节":
                size 17
                color "#F0E6D6"
                font gui.text_font
                yalign 0.5
                outlines [(1, "#0B0806B3", 0, 1)]
            hbox:
                xalign 1.0
                yalign 0.5
                spacing 5
                text "[ch_n]":
                    size 29
                    color FV_GOLD_SOFT
                    font gui.bold_text_font
                    outlines [(1, "#0B0806B3", 0, 1)]
                text "/ [FV_CHAPTER_TOTAL]":
                    size 13
                    color "#B7A184"
                    yalign 0.5
                    yoffset 9

        add Solid("#C9A46C") xysize (_ma["card_w"], 1) alpha 0.45

        fixed:
            xsize _ma["card_w"]
            ysize 40
            text "CG":
                size 17
                color "#F0E6D6"
                font gui.text_font
                yalign 0.5
                outlines [(1, "#0B0806B3", 0, 1)]
            hbox:
                xalign 1.0
                yalign 0.5
                spacing 5
                text "[cg_n]":
                    size 29
                    color FV_GOLD_SOFT
                    font gui.bold_text_font
                    outlines [(1, "#0B0806B3", 0, 1)]
                text "/ [FV_CG_TOTAL]":
                    size 13
                    color "#B7A184"
                    yalign 0.5
                    yoffset 9

        add Solid("#C9A46C") xysize (_ma["card_w"], 1) alpha 0.45

        fixed:
            xsize _ma["card_w"]
            ysize 40
            text "结局":
                size 17
                color "#F0E6D6"
                font gui.text_font
                yalign 0.5
                outlines [(1, "#0B0806B3", 0, 1)]
            hbox:
                xalign 1.0
                yalign 0.5
                spacing 5
                text "[end_n]":
                    size 29
                    color FV_GOLD_SOFT
                    font gui.bold_text_font
                    outlines [(1, "#0B0806B3", 0, 1)]
                text "/ [FV_ENDING_TOTAL]":
                    size 13
                    color "#B7A184"
                    yalign 0.5
                    yoffset 9

    use promo_tab

    text "[WORK_PUBLISHER]":
        size 20
        color "#E0D0B8"
        kerning 1
        xalign 1.0
        yalign 1.0
        xoffset -58
        yoffset -58

    text "[config.version]":
        size 14
        color "#D8C8AE"
        xalign 1.0
        yalign 1.0
        xoffset -58
        yoffset -26


# ---------- 右下发行区：外链按钮（仅链接，不涉及发布动作） ----------

screen fv_bob_text(s, size=20, color=FV_GOLD, step=0.10, total=2.0):
    hbox:
        spacing 0
        for i, ch in enumerate(s):
            text ch:
                size size
                color color
                kerning 1.0
                at fv_char_hop(i * step, total)


screen promo_tab():
    zorder 5

    $ p_day = fv_is_day() and fv_day_bg_ok()
    $ p_gold = FV_GOLD
    $ p_dim = "#C9B6A3" if p_day else "#B39A85"
    $ p_itch = WORK_URL_ITCH or WORK_URL_VLINK
    $ p_yuedong = WORK_URL_YUEDONG or ""

    vbox:
        xsize 570
        xalign 1.0
        xoffset -12
        yalign 1.0
        yoffset -112
        spacing 10

        hbox:
            spacing 34
            xalign 0.5

            button:
                background None
                hover_background None
                padding (0, 0)
                action Function(renpy.open_url, p_itch)
                use fv_bob_text("下载最新版", 26, p_gold, 0.09, 1.9)

            button:
                background None
                hover_background None
                padding (0, 0)
                action Function(renpy.open_url, WORK_URL_VLINK)
                use fv_bob_text("赞助我们", 26, p_gold, 0.09, 1.9)

        vbox:
            spacing 8
            xalign 0.5

            hbox:
                spacing 24
                xalign 0.5
                textbutton "itch.io 发行页":
                    style "fv_quick_button"
                    text_style "fv_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, p_itch)
                textbutton "VLink 聚合":
                    style "fv_quick_button"
                    text_style "fv_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, WORK_URL_VLINK)

            hbox:
                spacing 20
                xalign 0.5
                textbutton "B站":
                    style "fv_quick_button"
                    text_style "fv_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, WORK_URL_BILI)
                textbutton "爱发电":
                    style "fv_quick_button"
                    text_style "fv_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, WORK_URL_AFDIAN)
                textbutton "GitHub":
                    style "fv_quick_button"
                    text_style "fv_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, WORK_URL_GITHUB)
                textbutton "抖音":
                    style "fv_quick_button"
                    text_style "fv_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, WORK_URL_DOUYIN)

            hbox:
                spacing 20
                xalign 0.5
                textbutton "悦动字体":
                    style "fv_quick_button"
                    text_style "fv_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action (Function(renpy.open_url, p_yuedong) if p_yuedong else Function(renpy.notify, "悦动字体链接待补"))

            hbox:
                xalign 0.5
                textbutton "玩家交流群　QQ 1134240122（点击加入）":
                    style "fv_quick_button"
                    text_style "fv_quick_button_text"
                    text_size 17
                    text_color p_gold
                    action Function(renpy.open_url, FV_QQ_GROUP_URL)
