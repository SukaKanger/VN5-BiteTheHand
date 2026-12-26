# VN5_召厄之宴 BGM 槽定义（2026-12-11 BGM 重做 · 仅副本；正式工程本轮不改）
# 第三方 CC0 素材入库；来源 G:\UrbanBeasts_Music_CC0（CC0 1.0 免署名可商用）。
# 曲目锁定：E:\_vn_fix_20261211\BGM\02_最终分配表.md VN5 行（8 首独立物理曲）。
# 五类：title(主菜单) / day(日常) / urgent(紧张) / memory(情感孤独) / ending_*；
# suspense(悬疑地窖) / investigate(调查追踪) / dread(恐惧失控) / standoff(压境对峙) 为氛围槽。
# 曲目源路径与 SHA256(前16) 台账：E:\_vn_fix_20261211\VN5\bgm\audio_inventory.csv
init offset = 4

define audio.bgm_title = "audio/bgm/bgm_vn5_title.mp3"              # 主菜单 ← oga_enchanted tiki 86_0.mp3
define audio.bgm_day = "audio/bgm/bgm_vn5_day.mp3"                 # 日常 / 宴前准备 ← oga_BGM_Delta.mp3
define audio.bgm_suspense = "audio/bgm/bgm_vn5_suspense.ogg"       # 悬疑 / 地窖 ← oga_cave themeb4.ogg
define audio.bgm_urgent = "audio/bgm/bgm_vn5_urgent.mp3"            # 紧张 / 献祭压迫 ← oga_Alexander Ehlers - Waking the devil.mp3
define audio.bgm_memory = "audio/bgm/bgm_vn5_memory.mp3"            # 情感 / 孤独 ← oga_vampires_piano_6.mp3
define audio.bgm_dread = "audio/bgm/bgm_vn5_dread.mp3"             # 恐惧 / 失控 ← oga_Alexander Ehlers - Doomed.mp3
define audio.bgm_investigate = "audio/bgm/bgm_vn5_investigate.mp3"  # 调查 / 追踪 ← oga_BGM_Omega.mp3
define audio.bgm_ending_true = "audio/bgm/bgm_vn5_ending_true.mp3"  # 结局-真（含压境对峙 standoff 同曲）← oga_awake10_megaWall.mp3
define audio.bgm_ending_bad = "audio/bgm/bgm_vn5_dread.mp3"        # 结局-坏（复用 dread/Doomed 物理曲）
define audio.bgm_ending_hidden = "audio/bgm/bgm_vn5_memory.mp3"     # 结局-隐藏（复用 memory/piano6 物理曲）
define audio.bgm_coda = "audio/bgm/bgm_vn5_memory.mp3"             # 离城尾声（复用 memory/piano6 物理曲）
define audio.bgm_night = "audio/bgm/bgm_vn5_suspense.ogg"          # 旧符号兼容（legacy 探针引用）→ suspense 物理曲
