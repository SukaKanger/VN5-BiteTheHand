# ============================================================
#  VN3《光蚀之处》• 音效 / BGM 槽预编译
#  使用方式：play audio.sfx_<slot> / play audio.bgm_<slot>
#  正式音频同路径覆盖即可。
# ============================================================

init offset = 1

# 当前 BGM 槽位跟随存档；读档后由 after_load 重放，避免读档进游戏后音乐通道是空的。
default fv_bgm_key = None
default fv_last_bgm_error = None

define audio.sfx_door_open = "audio/sfx/door_open.wav"
define audio.sfx_door_slam = "audio/sfx/door_slam.wav"
define audio.sfx_lock_turn = "audio/sfx/lock_turn.wav"
define audio.sfx_footsteps = "audio/sfx/footsteps.wav"
define audio.sfx_paper_rustle = "audio/sfx/paper_rustle.wav"
define audio.sfx_phone_vibrate = "audio/sfx/phone_vibrate.wav"
define audio.sfx_recording_noise = "audio/sfx/recording_noise.wav"
define audio.sfx_impact = "audio/sfx/impact.wav"
define audio.sfx_glass_crack = "audio/sfx/glass_crack.wav"
define audio.sfx_wind = "audio/sfx/wind.wav"
define audio.sfx_rain = "audio/sfx/rain.wav"
define audio.sfx_heartbeat = "audio/sfx/heartbeat.wav"
define audio.sfx_chair_scrape = "audio/sfx/chair_scrape.wav"
define audio.sfx_keys_jingle = "audio/sfx/keys_jingle.wav"
define audio.sfx_alarm = "audio/sfx/alarm.wav"
define audio.sfx_breath = "audio/sfx/breath.wav"

# BGM 槽已移交 framework/work/work_music_vn5.rpy（第三方 CC0 素材入库，2026-11-30）
# 全部 BGM 为第三方 CC0 1.0 / 公有领域曲目（素材自身许可，非项目本体许可）。
# 来源、许可原文与哈希台账见 docs/audio_license_ledger.md；项目本体许可见根目录 LICENSE（MIT）。


init python:

    # 注意：本块禁止写裸 `import renpy.audio.music`。init python 以 store 为命名空间，
    # 裸包导入会把 store.renpy（导出代理，挂 music/context/load_module/has_screen 等一级别名）
    # 覆盖成纯 renpy 包，导致 common 层 00mixers/00library/00start 报 AttributeError。
    # 需要子模块时用 `from renpy.audio import music as _music` 别名形式，不触碰 store.renpy。
    from renpy.audio import music as _music

    # 场景 → 曲目。相同场景沿用同一首；章节切换才换曲，避免整部游戏一首循环。
    # 字典值指向入库实际文件（bgm_vn5_<slot>.<ext>）；故事侧别名见 work/work_music_vn5.rpy。
    # 2026-12-11 重做：路径与 work_music_vn5.rpy 双处同名同路径，改一边必须同步另一边。
    FV_BGM = {
        "title":         "audio/bgm/bgm_vn5_title.mp3",
        "day":           "audio/bgm/bgm_vn5_day.mp3",
        "suspense":      "audio/bgm/bgm_vn5_suspense.ogg",
        "urgent":        "audio/bgm/bgm_vn5_urgent.mp3",
        "memory":        "audio/bgm/bgm_vn5_memory.mp3",
        "dread":         "audio/bgm/bgm_vn5_dread.mp3",
        "investigate":   "audio/bgm/bgm_vn5_investigate.mp3",
        "standoff":      "audio/bgm/bgm_vn5_ending_true.mp3",
        "ending_true":   "audio/bgm/bgm_vn5_ending_true.mp3",
        "ending_bad":    "audio/bgm/bgm_vn5_dread.mp3",
        "ending_hidden": "audio/bgm/bgm_vn5_memory.mp3",
        "coda":          "audio/bgm/bgm_vn5_memory.mp3",
    }

    # 淡入淡出三档（故事侧按场景情绪选用）：
    #   常规对白 / 场景切换  fade=1.5
    #   情绪转折 / 对峙 / 冲击  fade=0.6
    #   结局收束 / 回主菜单  fade=2.0
    # BGM 通道统一 volume 0.55（区间 0.5~0.6）；voice 通道不在此设置，保持不动。
    def fv_bgm(key, fade=1.5, volume=0.55):
        """切 BGM：同一首不重开；缺文件静默跳过；交叉淡入淡出；统一 BGM 音量。"""
        path = FV_BGM.get(key, key)
        if not path:
            return False
        try:
            if not renpy.loadable(path):
                alt = path[:-4] + (".mp3" if path.lower().endswith(".ogg") else ".ogg")
                if renpy.loadable(alt):
                    path = alt
                else:
                    store.fv_last_bgm_error = "missing %r" % path
                    return False
            store.fv_bgm_key = key
            store.fv_last_bgm_error = None
            cur = _music.get_playing(channel="music")
            if cur:
                norm = str(cur).replace("\\", "/")
                if norm == path or norm.endswith("/" + path) or norm.endswith(path):
                    return True
            # Ren'Py 8.5 music.play 音量参数名为 relative_volume（相对 music 通道音量）；
            # 通道本身与 voice 通道均不动。
            _music.play(path, channel="music", loop=True,
                             fadein=fade, fadeout=fade, relative_volume=volume)
            return True
        except Exception as e:
            store.fv_last_bgm_error = "%r (%r)" % (path, e)
            return False

    def fv_bgm_resume():
        """读档后恢复当前章节 BGM；没有记录（老存档 / 主菜单）则不动。"""
        key = getattr(store, "fv_bgm_key", None)
        if key:
            return fv_bgm(key, fade=0.0)
        return False

    def fv_bgm_stop(fade=1.5):
        """静默 BGM 通道：当前在播才淡出停止；无在播曲目时静默跳过。
        供结局场景尾部收尾使用，不参与同曲幂等判断。"""
        try:
            if _music.get_playing(channel="music"):
                _music.stop(channel="music", fadeout=fade)
            return True
        except Exception:
            return False


label after_load:
    # 读档时 Ren'Py 不保证 music 通道恢复到存档时的曲目；按存档里的 fv_bgm_key 重放。
    $ fv_bgm_resume()
    return
