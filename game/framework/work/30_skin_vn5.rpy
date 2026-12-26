# ============================================================
#  VN5《召厄之宴》· 主题皮肤覆盖层（work 层）
#  ------------------------------------------------------------
#  晚于 modules（init offset 1）加载，把 VN3 默认皮肤的面板 / 按钮 /
#  选项 / 确认框 / 存档槽 / 滑条 / 滚动条替换为本部 vn5 切片；
#  色值只引用 FV_* 令牌，不写死色板。切片边距取自 slices_table.json vn5 行。
# ============================================================

init offset = 2

define FV_SKIN = "images/ui/vn5/"

# ---------- 作品层本地语义令牌（保留既有观感色值，不进共享核心令牌层） ----------
define FV_DISABLED       = "#8D7A68"   # 禁用/不可用字色（深底/纸底按钮）
define FV_DISABLED_SOFT  = "#7A6A56"   # 设置页小按钮禁用字色


# ---------- 命名切片（面板 / 卡片 / 存档槽 / 确认框 / 对白框 / 名牌） ----------

image fv_slice_section = Frame(FV_SKIN + "panel.png", 40, 40, 40, 40)
image fv_slice_paper   = Frame(FV_SKIN + "panel.png", 40, 40, 40, 40)

image fv_card_dark        = Frame(FV_SKIN + "save_slot.png", 34, 34, 34, 34)
image fv_card_dark_hover = Frame(FV_SKIN + "save_slot_hover.png", 34, 34, 34, 34)
image fv_card_dark_select = Frame(FV_SKIN + "save_slot.png", 34, 34, 34, 34)
image fv_card_dark_locked = Frame(FV_SKIN + "save_slot_locked.png", 34, 34, 34, 34)

image fv_slice_confirm   = Frame(FV_SKIN + "confirm.png", 26, 26, 26, 26)
image fv_slice_dialogue   = Frame(FV_SKIN + "dialogue.png", 34, 34, 34, 34)
image fv_slice_nameplate  = Frame(FV_SKIN + "nameplate.png", 26, 0, 28, 0)


# ---------- 全局按钮：次级 ghost 三态 + 禁用 ----------

style button:
    background Frame(FV_SKIN + "button_ghost.png", 24, 24, 24, 24)
    hover_background Frame(FV_SKIN + "button_ghost_hover.png", 24, 24, 24, 24)
    selected_background Frame(FV_SKIN + "button_ghost_pressed.png", 24, 24, 24, 24)
    insensitive_background Frame(FV_SKIN + "button_ghost_disabled.png", 24, 24, 24, 24)

style button_text:
    font gui.text_font
    color FV_INK
    hover_color FV_GOLD_SOFT
    selected_color FV_GOLD_SOFT
    insensitive_color FV_DISABLED


# ---------- 选项按钮 ----------

style choice_button:
    background Frame(FV_SKIN + "choice.png", 20, 20, 20, 20)
    hover_background Frame(FV_SKIN + "choice_hover.png", 20, 20, 20, 20)
    selected_background Frame(FV_SKIN + "choice_selected.png", 20, 20, 20, 20)
    insensitive_background Frame(FV_SKIN + "choice_disabled.png", 20, 20, 20, 20)

style fv_choice_btn:
    background Frame(FV_SKIN + "choice.png", 20, 20, 20, 20)
    hover_background Frame(FV_SKIN + "choice_hover.png", 20, 20, 20, 20)
    selected_background Frame(FV_SKIN + "choice_selected.png", 20, 20, 20, 20)
    insensitive_background Frame(FV_SKIN + "choice_disabled.png", 20, 20, 20, 20)

style fv_choice_btn_text:
    color FV_INK
    hover_color FV_GOLD_SOFT
    selected_color FV_GOLD_SOFT
    insensitive_color FV_DISABLED


# ---------- 功能按钮：primary 实心 CTA ----------

style fv_btn:
    background Frame(FV_SKIN + "button_primary.png", 30, 30, 30, 30)
    hover_background Frame(FV_SKIN + "button_primary_hover.png", 30, 30, 30, 30)
    selected_background Frame(FV_SKIN + "button_primary_pressed.png", 30, 30, 30, 30)
    insensitive_background Frame(FV_SKIN + "button_primary_disabled.png", 30, 30, 30, 30)

style fv_btn_text:
    font gui.text_font
    color FV_INK
    hover_color FV_GOLD_SOFT
    selected_color FV_GOLD_SOFT
    insensitive_color FV_DIM


# ---------- 导航 / 返回按钮 ----------

style fv_nav_button:
    background Frame(FV_SKIN + "button_ghost.png", 24, 24, 24, 24)
    hover_background Frame(FV_SKIN + "button_ghost_hover.png", 24, 24, 24, 24)
    selected_background Frame(FV_SKIN + "tab_active.png", 16, 16, 16, 16)
    insensitive_background Frame(FV_SKIN + "button_ghost_disabled.png", 24, 24, 24, 24)

style return_button:
    background Frame(FV_SKIN + "button_ghost.png", 24, 24, 24, 24)
    hover_background Frame(FV_SKIN + "button_ghost_hover.png", 24, 24, 24, 24)
    selected_background Frame(FV_SKIN + "button_ghost.png", 24, 24, 24, 24)


# ---------- 存档槽：锁定态切到 locked 切片 ----------

style fv_card_button:
    insensitive_background "fv_card_dark_locked"


# ---------- 滑条 / 滚动条 ----------

style fv_bar:
    left_bar Frame(FV_SKIN + "ui_aux/bar_fill.png", 4, 4)
    right_bar Frame(FV_SKIN + "ui_aux/bar_track.png", 4, 4)
    thumb Frame(FV_SKIN + "ui_aux/slider_thumb.png", 5, 5)

style game_menu_vscrollbar:
    thumb Frame(FV_SKIN + "ui_aux/scroll_thumb.png", 4, 4)

style vscrollbar:
    thumb Frame(FV_SKIN + "ui_aux/scroll_thumb.png", 4, 4)


# ---------- 设置页：面板 / 分隔线 / 小按钮 / 滑条 / 纸色文字 ----------

image fv_set_frame   = Frame(FV_SKIN + "panel.png", 40, 40, 40, 40)
image fv_set_divider = Frame(FV_SKIN + "divider.png", 16, 4, 16, 4)

style fv_set_btn:
    background None
    hover_background Frame(FV_SKIN + "button_ghost_hover.png", 24, 24, 24, 24)
    selected_background None
    insensitive_background None

style fv_set_btn_text:
    color FV_INK
    hover_color FV_GOLD_SOFT
    selected_color FV_GOLD
    insensitive_color FV_DISABLED_SOFT

style fv_paper_text:
    color FV_INK

style fv_paper_small:
    color FV_DIM

style fv_set_bar:
    left_bar Frame(FV_SKIN + "ui_aux/bar_fill.png", 4, 4)
    right_bar Frame(FV_SKIN + "ui_aux/bar_track.png", 4, 4)
    thumb Frame(FV_SKIN + "ui_aux/slider_thumb.png", 5, 5)
    hover_thumb Frame(FV_SKIN + "ui_aux/slider_thumb.png", 5, 5)


# ---------- 对白正文配色：深色切片上用浅色正文 ----------

style fv_067_body:
    color FV_INK
