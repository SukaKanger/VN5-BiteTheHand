# ============================================================
#  VN3 • CG 画廊
#  ------------------------------------------------------------
#  24 张 CG 位；4 页 × 每页 6 张（3 列 × 2 行）。
#  已解锁：images/cg_thumb/cgNN.png（426×240，R 角/描边已烘焙）直贴，
#          不 fit cover、不裁剪、不再缩放，避免变形。
#  未解锁：fv_card_dark 同底 + 暗色图片区 + 锁图标 + “未解锁”。
#  翻页按钮纯文字（本地样式覆盖，不挂图片底板）。
#  布局按 1920 设计带书写；宽幅画布由外壳 fv_safe 居中，不写死 2400。
# ============================================================

init offset = 1

init python:

    FV_GALLERY = [
        {"id": "cg%02d" % i}
        for i in range(1, FV_CG_TOTAL + 1)
    ]

    FV_GALLERY_PER_PAGE = 6


# ---------- 本地纯文字翻页按钮（覆盖共享样式可能带的图片底板） ----------

style fv_gallery_page_button is button:
    background None
    hover_background None
    selected_background None
    insensitive_background None
    xpadding 14
    ypadding 6

style fv_gallery_page_button_text is fv_text:
    size 18
    color FV_DIM
    hover_color FV_GOLD_SOFT
    insensitive_color FV_FAINT
    xalign 0.5
    yalign 0.5

style fv_gallery_page_label is fv_text:
    size 18
    color FV_DIM
    xalign 0.5
    yalign 0.5


screen fv_gallery_card(entry, index, delay=0.0):
    $ cid = entry["id"]
    # 旧白名单 OR 实见集合；显式 blocked/tweak 仍锁（D 集收口 2026-12-07）
    $ unlocked = (cid in (persistent.vn5_cg or set())) or (fv_cg_seen(cid) and not fv_cg_seen_blocked(cid))
    $ blocked = cid in (getattr(store, "WORK_CG_BLOCKED", set()) or set())
    $ pending = cid in (getattr(store, "WORK_CG_PENDING", set()) or set())
    $ has_static = renpy.loadable("images/cg/%s.webp" % cid)
    # 可点开：持久化解锁 且 不在 blocked / pending 且 静态资源在位。
    $ releasable = unlocked and not blocked and not pending and has_static
    $ thumb_path = "images/cg_thumb/%s.webp" % cid

    button:
        # 096「双切·沙金」高级玻璃卡：左右斜切角 + 细沙金边。
        # 画廊、存档、读档统一这一套卡面，不再用 gcard / card 的平直细框版。
        background "fv_card_dark"
        hover_background "fv_card_dark_hover"
        xsize 462
        ysize 360
        padding (0, 0)
        action If(releasable, Show("fv_cg_viewer", cg=cid), NullAction())
        at fv_row_in(delay)

        fixed:
            xsize 462
            ysize 360

            # 图片区：426×240，左上角 (18, 20)；缩略图同尺寸直贴。
            fixed:
                xpos 18
                ypos 20
                xsize 426
                ysize 240

                if releasable:
                    add thumb_path xysize (426, 240)
                else:
                    add Solid("#120F0C") xysize (426, 240)
                    add "gui/icons/lock_hover.png":
                        xysize (56, 48)
                        xalign 0.5
                        ypos 80
                        alpha 0.5

            if blocked:
                text "锁定·设定冲突":
                    style "fv_card_sub"
                    xalign 0.5
                    ypos 314
            elif pending:
                text "锁定·待修":
                    style "fv_card_sub"
                    xalign 0.5
                    ypos 314
            elif not unlocked:
                text "未解锁":
                    style "fv_card_sub"
                    xalign 0.5
                    ypos 314
            elif not has_static:
                text "缺资源":
                    style "fv_card_sub"
                    xalign 0.5
                    ypos 314


screen gallery():

    tag menu

    default gallery_page = 0
    $ pages = (len(FV_GALLERY) + FV_GALLERY_PER_PAGE - 1) // FV_GALLERY_PER_PAGE
    $ lo = gallery_page * FV_GALLERY_PER_PAGE
    $ hi = min(lo + FV_GALLERY_PER_PAGE, len(FV_GALLERY))

    use game_menu("CG 画廊", scroll="viewport"):

        vbox:
            spacing 16
            xalign 0.5
            xsize 1430

            hbox:
                spacing 10
                xalign 0.5

                textbutton "上一页":
                    style "fv_gallery_page_button"
                    text_style "fv_gallery_page_button_text"
                    sensitive gallery_page > 0
                    action SetScreenVariable("gallery_page", max(0, gallery_page - 1))

                text "第 [gallery_page + 1] / [pages] 页":
                    style "fv_gallery_page_label"
                    xalign 0.5
                    yalign 0.5

                textbutton "下一页":
                    style "fv_gallery_page_button"
                    text_style "fv_gallery_page_button_text"
                    sensitive gallery_page < pages - 1
                    action SetScreenVariable("gallery_page", min(pages - 1, gallery_page + 1))

            grid 3 2:
                xalign 0.5
                spacing 18

                for i, entry in enumerate(FV_GALLERY[lo:hi]):
                    use fv_gallery_card(entry, lo + i, delay=fv_stagger(i))


# ---------- 单张 CG 全屏查看器 ----------
# 三钮 / 焦点裁切 / 宽画幅适配 / 隐藏恢复 / 锁定兜底，统一在
# framework/modules/ui_cg_viewer.rpy 的 screen fv_cg_viewer 实现，本文件不再重复定义。
