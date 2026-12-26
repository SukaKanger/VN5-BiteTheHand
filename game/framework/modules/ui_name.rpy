# ============================================================================
#  FluffVN shared UI · 主角命名（P0）
#  ----------------------------------------------------------------------------
#  · 开局先进取名页；1–4 字，中文 / 英文 / 数字 / 下划线可输；留空走本部默认名。
#  · 持久化键带 vn5 前缀，各部独立，绝不串部。
#  · 外观 / 层级 / 按钮 / 输入框与其余六部同一套皮肤，仅令牌与文案随本部。
# ============================================================================

screen fv_name_entry():
    modal True
    zorder 90

    default fv_name_input = persistent.vn5_last_given
    $ _def_name = fv_get("default_player")
    on "show" action SetScreenVariable("fv_name_input", persistent.vn5_last_given)

    add Solid("#0E0A08CC")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 820
        ysize 530
        background "fv_slice_section"
        padding (54, 44, 54, 34)

        vbox:
            spacing 14

            text "[WORK_TITLE_EN] / REGISTRATION" size 12 color FV_GOLD_SOFT kerning 5
            text "赴宴留名" size 34 color FV_PAPER kerning 4 font gui.bold_text_font
            add Solid(FV_GOLD) xsize 96 ysize 2

            null height 6

            text "给自己起一个名字。" size 19 color FV_INK line_spacing 9 font gui.text_font
            text "限 1–4 字；中文、英文、数字、下划线可输入。留空则沿用默认名「[_def_name]」。" size 15 color FV_DIM font "fonts/NotoSerifCJKsc-Light.otf" line_spacing 5

            null height 4

            hbox:
                spacing 10
                yalign 0.5

                frame:
                    xysize (566, 66)
                    background Solid("#161310")
                    padding (18, 8)
                    use fv_text_input_box("fv_name_input", length=4, size=34)

            null height 8

            hbox:
                spacing 20
                textbutton "确认，推门进去":
                    style "fv_btn"
                    text_style "fv_btn_text"
                    action If(fv_stage_player_name(fv_name_input),
                              [Hide("fv_name_entry"), Return()],
                              Notify("名字不合规矩：限 1–4 字，仅中文、英文、数字、下划线。"))
                    text_size 22
                textbutton "再想想":
                    style "fv_quick_button"
                    text_style "fv_quick_button_text"
                    action MainMenu()
                    text_size 19

    key "game_menu" action Hide("fv_name_entry")
    key "K_ESCAPE" action Hide("fv_name_entry")
