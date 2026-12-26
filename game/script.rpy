# GENERATED FROM engine_ui
# source: engine_ui/templates/script.rpy
# engine_rev: 61f0efffba  materialized: 2026-11-29T07:56:07Z
# 禁止在本工程本地编辑样式 / 点位；改动请回引擎单一真源。

# ============================================================
#  FluffVN 引擎 · 极简演示入口（非剧情正文）
#  ------------------------------------------------------------
#  · 仅用于引擎 / 皮肤自检：一段对白 + 一处选项；
#  · 剧情正文由各作品工程在接入期替换本文件；
# ============================================================

init python:
    import os
    config.keymap["self_voicing"] = []



default persistent.vn5_window_migrated_v4 = False
default fv_choice_stay = None


label before_main_menu:
    return



label splashscreen:

    $ preferences.self_voicing = False
    # 契约禁令：首启不强制写 preferences.physical_size；画布档位由适配层 init 期一次性绑定，
    # 窗口尺寸交给玩家 / 引擎，不在此处回写。窗口化偏好保留默认（非全屏）。
    if not persistent.vn5_window_migrated_v4:
        $ preferences.fullscreen = False
        $ persistent.vn5_window_migrated_v4 = True

    if not preferences.text_cps or preferences.text_cps > 80:
        $ preferences.text_cps = 28

    # S1 制作方白卡 → S2 引擎白卡 → S3 加载屏（时长沿用母版启动序列口径）
    show screen prod_card
    with None
    $ renpy.pause(0.5, hard=True)
    hide screen prod_card

    show screen fv_splash
    with Dissolve(0.6)
    $ renpy.pause(0.5, hard=True)
    hide screen fv_splash

    call fv_preload_run


    return




label start:

    # P0 三门槛：免责同意 → 取名 → 开局设置（共享组件 ui_p0_opening.rpy）。
    call fv_p0_opening

    $ fv_stage_reset()
    $ fv_unlock_chapter("ch01")

    # 正文入口：进入第一章。原 Alpha 演示占位探针完整保留于 vn5_legacy_start（未删除，备查）。
    jump vn5_ch01


label vn5_legacy_start:

    # P0 三门槛：免责同意 → 取名 → 开局设置（共享组件 ui_p0_opening.rpy）。
    call fv_p0_opening

    $ fv_stage_reset()
    scene expression WORK_BG_MENU_NIGHT with Dissolve(0.4)
    play music audio.bgm_night loop fadein 1.0

    "长桌上的银器一排排映着火光，宴厅的门在身后合上，外头的夜雨被隔成一层闷响。"
    "被召来的人站在厅口，还当自己是今晚要被迎进来的救主；灯火照不到的桌尾，席位早替他留好了。"

    $ fv_show("pyros", "neutral")
    $ fv_focus("pyros")
    pyros "贵客肯踏过这道门槛，是王庭的体面。先别急着问仪式——宴还没开，菜序总得有人先核对一遍。"

    menu:
        "留在宴厅，先迎客落座":
            $ fv_choice_stay = True
            $ fv_focus("pyros", "confident")
            pyros "爽快。那就留在厅里，客人到齐之前，你先坐主位旁边这一席。"
        "先去后厨，核对今晚的菜序":
            $ fv_choice_stay = False
            $ fv_focus("pyros", "serious")
            pyros "……也罢，后厨的路我让人带你去。记清门槛上那道缝，回来的时候别走岔了。"

    "（Alpha 演示段到此为止：两条分支均已落地，后续章节待正文接入。）"

    return
