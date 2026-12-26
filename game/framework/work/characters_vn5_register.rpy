# VN5《召厄之宴》角色注册（staging 生成；char_id 与显示名以总表为准）
# Character 定义 + 显示名→tag 映射；本文件不保留任何旧稿名。

define pyros = Character("尼基塔斯", what_color="#FFFFFF")
define syros = Character("科斯塔斯", what_color="#FFFFFF")
define nestor = Character("尼科斯", what_color="#FFFFFF")
define orion = Character("塞奥多罗斯", what_color="#FFFFFF")
define milos = Character("米海尔", what_color="#FFFFFF")
define thrax = Character("马科斯", what_color="#FFFFFF")
define dorus = Character("帕夫洛斯", what_color="#FFFFFF")
define nereus = Character("迪米特里", what_color="#FFFFFF")

# 名→tag 映射（与作品配置 WORK_NAME_TO_TAG 同口径；供 HUD / 台词回填解析）
define VN5_NAME_TO_TAG = {
    "尼基塔斯": "pyros",
    "科斯塔斯": "syros",
    "尼科斯": "nestor",
    "塞奥多罗斯": "orion",
    "米海尔": "milos",
    "马科斯": "thrax",
    "帕夫洛斯": "dorus",
    "迪米特里": "nereus",
}
