# ============================================================
#  FluffVN 引擎 · 作品标题（perf_20261209 竖屏重排 + LOGO 放大）
#  ------------------------------------------------------------
#  VN5 正式 Logo 为 baked WebP（英文 / 书法字已 baked），不走遮罩流金；
#  fv_title_breathe 呼吸变换由主菜单引用，保留。
#  尺寸由 fv_logo_layout() 派生：比例目标统一来自核心层 fw_logo_target()，
#  横屏宽占比目标 0.58 / 下限 0.56 / 宽上限 0.60 / 高上限 0.52，竖屏宽 0.86、
#  高上限 0.38；按 bbox 等比缩放不拉伸。与导航列 / 进度卡的 ≥26px 安全缝只做
#  宽度封顶（撞缝才让位），不把目标占比压出 [0.56, 0.60]。
# ============================================================

image fv_title_logo = "images/branding/logo_hq_vn5.png"


# 呼吸：只动透明度，不动缩放，避免每帧重采样
transform fv_title_breathe:
    alpha 0.94
    linear 7.0 alpha 1.0
    linear 7.0 alpha 0.94
    repeat


init python:

    def fv_logo_layout():
        """LOGO 实时布局。比例目标由核心 fw_logo_target() 统一给出（与其余六部同口径），
        按 tight bbox 等比缩放，不拉伸、不重绘。

        横屏：宽占比优先，以画布宽 × 目标宽（0.58）定宽；高度受 0.52 高上限兜底，
        宽受 0.60 宽上限钳制；窄字形被高上限钳住时取允许范围内最大宽。再按与导航列 /
        进度卡 ≥26px 安全缝做宽度封顶——避让是"夹住"而非"缩小目标"，只有真撞 nav /
        进度卡才按缝让位，让位后实际宽占比由 ratio_w 报出供 QA 核对。
        竖屏：以安全宽 × 目标宽占比定宽，高度受竖屏高上限钳制。
        WORK_LOGO_CENTER_X / WORK_LOGO_TOP_MARGIN / WORK_LOGO_MAX_H 仍可作品级覆盖。
        """
        m = fw_metrics()
        target = fw_logo_target()
        anc = fw_menu_anchors()
        cw, ch = float(m["cw"]), float(m["ch"])

        bbox = tuple(getattr(store, "WORK_LOGO_BBOX", None) or (0, 0, WORK_LOGO_W, WORK_LOGO_H))
        bx, by, bw, bh = bbox
        bw = float(bw) if bw > 0 else float(WORK_LOGO_W)
        bh = float(bh) if bh > 0 else float(WORK_LOGO_H)
        aspect = (bw / bh) if bh > 0 else (float(WORK_LOGO_W) / float(WORK_LOGO_H))

        if m["portrait"]:
            # 竖屏：以安全宽 × 目标宽占比定宽，高度受竖屏高上限钳制。
            dw = m["safe_w"] * target["w_ratio"]
            dh = dw / aspect
            h_cap = ch * target["h_max"]
            if dh > h_cap:
                dh = h_cap
                dw = dh * aspect
        else:
            # 横屏：宽占比优先。
            dw = cw * target["w_target"]
            dh = dw / aspect
            h_cap = ch * target["h_max"]
            if dh > h_cap:
                dh = h_cap
                dw = dh * aspect
            w_cap = cw * target["w_max"]
            if dw > w_cap:
                dw = w_cap
                dh = dw / aspect

            # 下限兜底：被高上限钳到宽低于下限时，抬高度到刚好满足宽下限，
            # 不靠缩 LOGO 交差；宽度先托到 [w_floor, w_max] 区间。
            if dw / cw < target["w_floor"]:
                dw = cw * target["w_floor"]
                dh = dw / aspect

            # 避让夹紧（最后一道收口）：真撞 nav / 进度卡才按缝让位；
            # 让位导致的宽缺口由 ratio_w 如实报出。
            logo_gap = 26.0
            nav_rect = anc.get("nav_rect")
            card_rect = anc.get("card_rect")
            cx_raw = getattr(store, "WORK_LOGO_CENTER_X", None)
            if cx_raw is None:
                cx_px = anc["logo_center_x"]
            elif 0.0 < cx_raw <= 1.0:
                cx_px = cw * cx_raw
            else:
                cx_px = float(cx_raw)
            if nav_rect and card_rect:
                left_bound = nav_rect[2] + logo_gap
                right_bound = card_rect[0] - logo_gap
                half = min(cx_px - left_bound, right_bound - cx_px)
                if half > 0:
                    max_dw = 2.0 * half
                    if dw > max_dw:
                        dw = max_dw
                        dh = dw / aspect

        # 作品级硬限高（WORK_LOGO_MAX_H > 0 才生效，默认 0 不干预）。
        max_h = float(getattr(store, "WORK_LOGO_MAX_H", 0) or 0)
        if max_h > 0 and dh > max_h:
            dh = max_h
            dw = dh * aspect

        dw = int(round(dw))
        dh = int(round(dh))

        center_x = getattr(store, "WORK_LOGO_CENTER_X", None)
        if center_x is None:
            center_x = anc["logo_center_x"]
        elif 0.0 < center_x <= 1.0:
            center_x = cw * center_x
        else:
            center_x = float(center_x)

        top_margin = float(getattr(store, "WORK_LOGO_TOP_MARGIN", 0) or 0)
        if top_margin > 0:
            top = int(m["margin_y"] + top_margin)
        else:
            top = anc["logo_top"]

        return {
            "crop": bbox,
            "dw": dw,
            "dh": dh,
            "w": dw,
            "h": dh,
            "center_x": center_x,
            "top": top,
            "ratio_w": round(dw / cw, 4),
            "ratio_h": round(dh / ch, 4),
            "aspect": round(aspect, 4),
        }
