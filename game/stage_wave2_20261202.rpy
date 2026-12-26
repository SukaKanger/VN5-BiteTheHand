# ============================================================================
#  VN5《召厄之宴》第二波 · 细节/反转预热配套演出层（stage_wave2_20261202.rpy）
#  ----------------------------------------------------------------------------
#  边界（与本轮红线一致）：
#   · 独立文件，不接主线；label 前缀 stage_；不改动任何既有 label / jump / menu /
#     结局与判定变量 / 章节骨架 / CG 挂载编号 / 已验收主体段落。
#   · 只做 B 类演出占位：可跑项仅使用已入库的背景、立绘、既有音效与框架既有
#     transform；缺图 / 缺声一律不挂假占位、不做 TTS，资源缺口在台账表里标注。
#   · 调试入口：stage_demo（手动预览，顺序跑五个占位）；
#     QA 取证入口：stage_qa_capture（截图落 STAGE_QA_DIR，结束自行退出）。
# ============================================================================

init offset = 90


# ---------- S04 关键选择后震屏（自写小 transform；只动 offset，不动布局） ----------
# 三档幅度由调用点 amp 控制：轻 3.0 / 中 6.0 / 重 9.0；往复 3 次归位。
transform stage_shake(amp=6.0, dur=0.12):
    xoffset 0.0
    yoffset 0.0
    linear dur xoffset amp
    linear dur yoffset -amp * 0.6
    linear dur xoffset -amp
    linear dur yoffset amp * 0.6
    linear dur xoffset amp * 0.7
    linear dur yoffset -amp * 0.4
    linear dur xoffset -amp * 0.7
    linear dur yoffset amp * 0.4
    linear dur xoffset amp * 0.4
    linear dur yoffset 0.0
    linear dur xoffset 0.0


# ---------- S01 反噬纹浮现：闪白节奏（独立 transform） ----------
# 纹路叠图（眼下浮现层）资源未入库：本占位只跑白场明暗节奏，不挂假纹路图；
# 待叠图入库后，在 stage_s01_flash 屏内追加 add 纹路层，定位眼下即可。
transform stage_s01_flash_atl:
    alpha 0.0
    parallel:
        easeout 0.18 alpha 0.85
    parallel:
        easein 0.30 alpha 0.0

screen stage_s01_flash():
    zorder 120
    add Solid("#FFFFFF") at stage_s01_flash_atl


# ---------- S02 契文弹字：逐条抬入 ----------
# 微缩图层（契皮小字放大层）资源未入库；本占位只跑文字层逐条抬入，
# 节奏复用框架 fv_rise_in；lines 由调用点以字符串列表传入。
screen stage_s02_text(lines):
    zorder 120
    vbox:
        xalign 0.5
        yalign 0.62
        spacing 18
        for i, ln in enumerate(lines):
            text ln size 26 color "#E8E2D2" at fv_rise_in(delay=0.12 * i, dy=24, dur=0.30)


# ============================================================================
#  占位标签（手动调试入口 stage_demo 顺序调用）
# ============================================================================

label stage_demo:

    call stage_s01
    call stage_s02
    call stage_s03
    call stage_s04
    call stage_s05

    return


# S01 反噬纹浮现（闪白可跑；纹路叠图缺，待入库）
label stage_s01:
    scene expression vn5_宅内堂屋居室 with Dissolve(0.3)
    "（S01 反噬纹浮现占位：闪白节奏可跑；眼下纹路叠图资源缺，待入库后叠于眼下。）"
    show screen stage_s01_flash
    $ renpy.pause(0.6, hard=True)
    hide screen stage_s01_flash
    return


# S02 契文弹字（文字层可跑；微缩图层缺，待入库）
label stage_s02:
    scene expression vn5_龙巢瓶架账房 with Dissolve(0.3)
    "（S02 契文弹字占位：文字逐条抬入可跑；契皮微缩图层待入库。）"
    show screen stage_s02_text([
        "契随皮走，字改皮不改。",
        "末行：召厄者亦可被召。",
    ])
    $ renpy.pause(0.9, hard=True)
    hide screen stage_s02_text
    return


# S03 钟声 / 烛火音效点（资源缺，不可跑；只留触发时点，不挂假声、不做 TTS）
label stage_s03:
    scene expression vn5_旧宴厅 with Dissolve(0.3)
    "（S03 音效点占位：钟声 / 烛火爆裂当前音频库缺；静默留触发时点，资源到位后在此 play。）"
    return


# S04 关键选择后震屏（自写 stage_shake 可跑；三档幅度，不切表情、不改站位）
label stage_s04:
    scene expression vn5_旧宴厅 with Dissolve(0.3)
    show bg vn5_旧宴厅 at stage_shake(amp=6.0, dur=0.12)
    "（S04 选择后震屏占位：中档幅度可跑；轻 / 重档改 amp 3.0 / 9.0。）"
    $ renpy.pause(0.7, hard=True)
    hide bg vn5_旧宴厅
    return


# S05 立绘弹起（复用既有立绘与 fv_lift 节奏；幅度半格，不切表情）
label stage_s05:
    scene expression vn5_旧宴厅 with Dissolve(0.3)
    $ fv_stage_reset()
    $ fv_show("syros", "neutral")
    $ fv_focus("syros", "neutral")
    "（S05 立绘弹起占位：既有立绘 + fv_lift 半格抬起可跑；不切表情。）"
    return


# ============================================================================
#  QA 取证入口（不进玩家流程；由 warp 直达或 STAGE_QA=1 时外部调用）
#  截图落 STAGE_QA_DIR（默认本波 qa 目录）；结束 renpy.quit()。
# ============================================================================

label stage_qa_capture:

    python:
        import os
        qa_dir = os.environ.get(
            "STAGE_QA_DIR",
            "L:/AI/FurryVN/qa_reports/wave2_lint_20261202/VN5/shots_stage")
        try:
            os.makedirs(qa_dir, exist_ok=True)
        except Exception:
            pass
        renpy.config.modal_blocks_pause = False
        metrics = {
            "S01": {"run": True, "resource": "闪白已有；纹路叠图缺"},
            "S02": {"run": True, "resource": "文字层可跑；微缩图层缺"},
            "S03": {"run": False, "resource": "钟声/烛火音效缺，仅留触发点"},
            "S04": {"run": True, "resource": "自写 stage_shake，可跑"},
            "S05": {"run": True, "resource": "既有立绘 + fv_lift，可跑"},
        }

    # S01 闪白帧（叠图缺，不展假纹路）
    scene expression vn5_宅内堂屋居室 with Dissolve(0.3)
    show screen stage_s01_flash
    $ renpy.pause(0.35, hard=True)
    $ renpy.exports.screenshot(os.path.join(qa_dir, "s01_flash.png"))
    hide screen stage_s01_flash
    $ renpy.pause(0.2, hard=True)

    # S02 弹字帧
    scene expression vn5_龙巢瓶架账房 with Dissolve(0.3)
    show screen stage_s02_text([
        "契随皮走，字改皮不改。",
        "末行：召厄者亦可被召。",
    ])
    $ renpy.pause(0.8, hard=True)
    $ renpy.exports.screenshot(os.path.join(qa_dir, "s02_text.png"))
    hide screen stage_s02_text
    $ renpy.pause(0.2, hard=True)

    # S03 静默触发点（无图无声，取证仅留场记帧）
    scene expression vn5_旧宴厅 with Dissolve(0.3)
    $ renpy.pause(0.4, hard=True)
    $ renpy.exports.screenshot(os.path.join(qa_dir, "s03_silent_marker.png"))
    $ renpy.pause(0.2, hard=True)

    # S04 震屏帧
    scene expression vn5_旧宴厅 with Dissolve(0.3)
    show bg vn5_旧宴厅 at stage_shake(amp=6.0, dur=0.12)
    $ renpy.pause(0.35, hard=True)
    $ renpy.exports.screenshot(os.path.join(qa_dir, "s04_shake.png"))
    hide bg vn5_旧宴厅
    $ renpy.pause(0.2, hard=True)

    # S05 立绘弹起帧
    scene expression vn5_旧宴厅 with Dissolve(0.3)
    $ fv_stage_reset()
    $ fv_show("syros", "neutral")
    $ fv_focus("syros", "neutral")
    $ renpy.pause(0.8, hard=True)
    $ renpy.exports.screenshot(os.path.join(qa_dir, "s05_portrait_lift.png"))

    python:
        import json
        with open(os.path.join(qa_dir, "stage_metrics.json"), "w", encoding="utf-8") as f:
            json.dump(metrics, f, ensure_ascii=False, indent=2)

    $ renpy.quit()
