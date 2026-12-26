# ============================================================
#  VN5《召厄之宴》28 章接线 · 独立文件（2026-12-02）
#  ------------------------------------------------------------
#  · 本文件照 VN4 试点模板体例；不覆盖任何既有章节脚本。
#  · 命名：章节 label vn5_ch01 … vn5_ch28；收尾 label vn5_end。
#  · 章链：vn5_ch01 → … → vn5_ch28 → vn5_end（闭合，单链顺序推进）。
#  · 分支：源稿已有 menu 的章节落真 menu；选项落点写 flag_ 前缀变量。
#  · 禁止事项：不改 CG、不改角色登记表、不动 E 盘副本；既有脚本零改动。
#  · 取证：WIRE_QA=1 时逐屏截图到 CLONE_QA_DIR，跑到 Ch02 结束自动退出。
# ============================================================

# ---- 变量清单（统一 flag_ 前缀；计数器为整型，余为布尔） ----
#   flag_ask_price : bool
#   flag_backlash : bool
#   flag_ch04_A_read_full : bool
#   flag_ch04_A_全文读毕再签 : bool
#   flag_ch04_B_skip_small : bool
#   flag_ch04_B_跳过末行小字 : bool
#   flag_ch04_C_note_first : bool
#   flag_ch04_C_在第一条旁加注 : bool
#   flag_ch08_A_答应容我三日 : bool
#   flag_ch08_B_当庭拒签 : bool
#   flag_ch08_C_求教会先替狐 : bool
#   flag_ch09_A_谎报龙巢在北 : bool
#   flag_ch09_B_交出真方位 : bool
#   flag_ch09_C_起身告退 : bool
#   flag_ch10_A_亲自押阵陪他 : bool
#   flag_ch10_B_加码要他顺带 : bool
#   flag_ch10_C_绕道先收犬营 : bool
#   flag_ch12_A_提议把国库副 : bool
#   flag_ch12_B_只讨还一只瓶 : bool
#   flag_ch12_C_默记瓶架排布 : bool
#   flag_ch15_A_请他出示上代 : bool
#   flag_ch15_B_送他出城避祸 : bool
#   flag_ch15_C_只添炭不问 : bool
#   flag_ch16_delay : bool
#   flag_ch16_salt : bool
#   flag_ch16_tear : bool
#   flag_ch19_A_扑上去以身挡 : bool
#   flag_ch19_B_喝止尼基塔斯 : bool
#   flag_ch19_C_站着没动看米 : bool
#   flag_ch20_A : bool
#   flag_ch20_B : bool
#   flag_ch20_C : bool
#   flag_ch22_A_当席重申保国 : bool
#   flag_ch22_B_把空席让给债 : bool
#   flag_ch22_C_敬龙头一盏 : bool
#   flag_ch23_A_议狐国改称龙 : bool
#   flag_ch23_B_拒 : bool
#   flag_ch23_C_拖到明日再议 : bool
#   flag_ch27_A_提议重写契约 : bool
#   flag_ch27_B_让七方先饮后 : bool
#   flag_ch27_C_拒分摊独担 : bool
#   flag_ch26_hostage : bool
#   flag_dog_doubt : bool
#   flag_dog_keep : bool
#   flag_dog_saved : bool
#   flag_dog_trust : bool
#   flag_hezuo : int
#   flag_hide_truth : bool
#   flag_jufeng : bool
#   flag_longtongzhi : int
#   flag_mihail_truth : bool
#   flag_nikos_touched_spoon : bool
#   flag_trust_dragon : bool
#   flag_trust_nikos : bool

init offset = 10

init python:
    import os
    WIRE_QA = os.environ.get("WIRE_QA", "") == "1"
    WIRE_DIR = os.environ.get("CLONE_QA_DIR", "qa_wire")

    def _wire_shot(name):
        if not WIRE_QA:
            return
        try:
            os.makedirs(WIRE_DIR, exist_ok=True)
            renpy.screenshot(os.path.join(WIRE_DIR, name))
        except Exception:
            data = renpy.screenshot_to_bytes((FV_VIEW_W, FV_VIEW_H))
            if data:
                with open(os.path.join(WIRE_DIR, name), "wb") as f:
                    f.write(data)

default wire_auto = False
default flag_ask_price = False
default flag_backlash = False
default flag_ch04_A_read_full = False
default flag_ch04_A_全文读毕再签 = False
default flag_ch04_B_skip_small = False
default flag_ch04_B_跳过末行小字 = False
default flag_ch04_C_note_first = False
default flag_ch04_C_在第一条旁加注 = False
default flag_ch08_A_答应容我三日 = False
default flag_ch08_B_当庭拒签 = False
default flag_ch08_C_求教会先替狐 = False
default flag_ch09_A_谎报龙巢在北 = False
default flag_ch09_B_交出真方位 = False
default flag_ch09_C_起身告退 = False
default flag_ch10_A_亲自押阵陪他 = False
default flag_ch10_B_加码要他顺带 = False
default flag_ch10_C_绕道先收犬营 = False
default flag_ch12_A_提议把国库副 = False
default flag_ch12_B_只讨还一只瓶 = False
default flag_ch12_C_默记瓶架排布 = False
default flag_ch15_A_请他出示上代 = False
default flag_ch15_B_送他出城避祸 = False
default flag_ch15_C_只添炭不问 = False
default flag_ch16_delay = False
default flag_ch16_salt = False
default flag_ch16_tear = False
default flag_ch19_A_扑上去以身挡 = False
default flag_ch19_B_喝止尼基塔斯 = False
default flag_ch19_C_站着没动看米 = False
default flag_ch20_A = False
default flag_ch20_B = False
default flag_ch20_C = False
default flag_ch22_A_当席重申保国 = False
default flag_ch22_B_把空席让给债 = False
default flag_ch22_C_敬龙头一盏 = False
default flag_ch23_A_议狐国改称龙 = False
default flag_ch23_B_拒 = False
default flag_ch23_C_拖到明日再议 = False
default flag_ch27_A_提议重写契约 = False
default flag_ch27_B_让七方先饮后 = False
default flag_ch27_C_拒分摊独担 = False
default flag_ch26_hostage = False
default flag_dog_doubt = False
default flag_dog_keep = False
default flag_dog_saved = False
default flag_dog_trust = False
default flag_hezuo = 0
default flag_hide_truth = False
default flag_jufeng = False
default flag_longtongzhi = 0
default flag_mihail_truth = False
default flag_nikos_touched_spoon = False
default flag_trust_dragon = False
default flag_trust_nikos = False
default flag_vn5_ending = ""

# ---- 调试入口（warp 定位本标签；正式入口由工程层主菜单另接） ----
label vn5_wire_probe:
    $ fv_stage_reset()
    $ renpy.config.skipping = None
    $ preferences.skip_unseen = False
    $ renpy.config.modal_blocks_pause = False
    $ wire_auto = True
    jump vn5_ch01

# ---------- Ch01 ----------
label vn5_ch01:
    $ fv_bgm("urgent", fade=0.6)
    scene bg vn5_001
    # CG: cg_vn5_ch01_01
    "天没亮透，长街尽头的旗先动了，旗角压得很低。"
    call vn5_cg_mount_cg01  # CG 挂载: cg01
    "Argos 攥着添油木牌，先看旗，再看垛口，最后才看人。"
    "墙下堆的箭捆只剩六捆，捆绳是拿断枪杆劈开搓的。"
    "他在名册页脚按下一个墨点，指腹上还沾着昨夜的灰。"
    fv_spk_001 "册子记着四十一，能站的不到三十。"
    "远处壕外传来夯土声，一下一下，不急。"
    "围城的第三天，敌营不再敲鼓了，改夯土。"
    "西墙的火盆只剩三个还冒烟，添油的木牌他攥到掌垫发白。"
    fv_spk_001 "传下去。箭数对半，先给北口。"
    "号令只说一遍，说完他拢了拢披风，红布吸过雨，坠在肩上不走。"
    "旗又动了一下，他抬眼，旗布上裂了道口子，风从裂缝里灌过去。"
    "城下极远处，最后一道围栅合上了口，木桩撞进土里，闷响贴着地面滚来。"
    fv_spk_001 "城。围死了。"
    "他把名册卷起，塞进胸甲内侧，刀柄虎口朝下，按回腰间。"
    "夯土声还在继续，一下，又一下。"
    "他最后看了一眼垛口后面那二十九个人的影子，转身往北口走。"
    "木牌仍攥在手里，没放下。"
    # 接线层补：提前点名尼基塔斯（龙），使 ch01 结束前 Argos / 科斯塔斯 / 尼基塔斯三人可辨；未改写既有台词
    fv_spk_001 "龙那头还在黑水陂等印落，名字尼基塔斯。"
    $ fv_focus("syros", "neutral")
    "科斯塔斯把最后一张箭册压平，指腹在页脚按下一个墨点。"
    "柜台上的油灯芯结了花，他用小刀挑了一下，火苗直起来。"
    "铜镜摆在灯边，他呵了口气，抹开雾，看了一眼眼下的纹。"
    "纹比昨夜深了半分，从眼角爬到颧骨就停住。"
    "他放下镜子，把契约匣从柜下拖出来，抱进怀里。"
    "楼梯口先传来脚步，两长一短，他认得这个节奏。"
    "然后是楼下大门被推开的声音，风灌进来，灯歪了一下。"
    "Argos上了台阶，披风上的水在砖地上拖出一道深痕。"
    "他先看了一眼挂在梁下的那面小旗，再看窗格，最后才看人。"
    fv_spk_001 "算吏。人呢。"
    syros "下城还剩十一个，在吃口粮。"
    fv_spk_001 "不够。"
    "Argos把添油木牌拍在柜台上，木牌裂了道缝。"
    fv_spk_001 "西墙折了九个。北口顶住，西边接不上。"
    $ fv_focus("syros", "serious")
    syros "接不上。"
    fv_spk_001 "所以拖人。十个，跟我回西墙。"
    "科斯塔斯的手臂收紧了些，契约匣的铜角硌进胸口。"
    $ fv_focus("syros", "neutral")
    syros "十个。"
    fv_spk_001 "十个。轮换，三日后还你。"
    syros "三日后城还在不在，我算过。"
    "Argos没接这句。他从胸甲里抽出名册，放在柜台上，没翻开。"
    fv_spk_001 "册子拿来。"
    "科斯塔斯把征兵册从柜下拉出来，抽了一半，又停住。"
    "册页边角有他昨夜按的墨点，一共二十一个，一个没销。核完一笔，他就在页脚压一个，替自己留个对得上的凭据。"
    "楼下巷子里有人喊了一声，很快被掐断，只剩夯土声。"
    syros "那十一个里有三个病着，昨天汤都没喝完。"
    fv_spk_001 "能站就行。"
    syros "能站和能守是两笔账。"
    "Argos看了他一眼，断牙那侧漏风，话被哨音削薄了。"
    fv_spk_001 "账你自己认。人我带走。"
    "科斯塔斯把征兵册翻过来，反扣在案上，册脊朝外。"
    "他腾出一只手，从怀里摸出召篆，那是调人出兵的铜印，按进册子，名册才算作数。铜面在灯下发暗。"
    "他呵了口气，用袖口擦过铜面，按了下去。"
    "印泥压进木纹，边缘渗出一线红。"
    "Argos盯着那枚印看了两息，没动。"
    fv_spk_001 "你先按了。"
    syros "先按，册子才作数。"
    "他松开手，召篆立在册面上，红印朝下，扣得严实。"
    "楼下又是一声夯响，灯芯跳了跳。"
    fv_spk_001 "印归印。人还是要跟西墙。"
    syros "印下这条，名单我来点。"
    "他把名册往Argos那边推了半掌，手指还压在封皮上。"
    syros "病着的三个，换我点进来的人顶。"
    "Argos没立刻应。他抬眼看旗，旗没动。"
    fv_spk_001 "你点。点完跟我走。"
    syros "走哪边。"
    fv_spk_001 "西墙。你也补上。"
    "科斯塔斯的手停在册脊上，指节压白了。"
    "他一只手按在匣盖上，压了压声，才开口。"
    syros "我算吏。守墙不在账上。"
    fv_spk_001 "现在在了。"
    "楼梯下的门又开了，风比刚才大，灯焰压成一线蓝。"
    "科斯塔斯把契约匣换到左臂，右手指了指柜台最底下那格。"
    syros "配给簿在下面，箭册在左，征兵册现在扣着。"
    fv_spk_001 "交给谁。"
    syros "交不出去。这本册只有我核得平。"
    "他低头，翻开扣着的征兵册背面，从头数页脚的墨点。"
    "数到二十一，手停了，又数一遍，还是二十一。"
    "他从笔架上取笔，蘸墨，在第一行落下名字。"
    "写到第三个名字，笔尖在纸上洇开一团，他换了一口气，接着写。"
    "Argos站在柜台对面，没催。"
    "他的视线从旗，落到窗格，最后落在那支慢慢移动的笔上。"
    "写满一行，科斯塔斯搁笔，把册子转过来，推过柜台。"
    syros "七个。差的三个，病着的顶，抬也能抬箭。"
    fv_spk_001 "算吏呢。"
    syros "印按了，我走不开。"
    "Argos的手按上册子，指腹在那行新墨上停了停。"
    "墨还没干透，蹭了他指尖一道灰黑。"
    "他把册子卷起，塞进胸甲，和名册并在一起。"
    fv_spk_001 "那我再拖一次。"
    "他转身下台阶，披风水痕在砖地上又添一道。"
    "科斯塔斯抱紧匣子，走到柜台边，看着他的背影出楼门。"
    "楼门没关严，风里夯土声一下，又一下。"
    "他回身，先把柜下那格推死，再呵气抹了抹铜镜。"
    "纹又深了半分。他把镜子扣在案上，和征兵册并排，印面朝下。"
    $ fv_focus("syros", "neutral")
    "风从没关严的门缝里挤进来，铜镜面上又蒙了一层潮气。"
    "科斯塔斯把镜子往案里推了推，匣子换到左臂，腾出右手点数。"
    syros "征兵册一份，箭册一份，粮底两份。"
    "他数完一遍，又倒回去数了一遍。"
    "四份，没多没少。他在页脚各按了一个墨点。"
    "门外夯土声停了，雨声顶了上来。"
    "雨点打在檐瓦上，先是密的，后是斜的，窗纸上一道一道拖出痕。"
    "他走到门边，朝外看。"
    "街上没人，水顺着石缝往低处走，汇到台阶下那道槽里。"
    syros "Argos说拖一次。"
    "他把匣子抱紧了些，指节压在铜锁上。"
    "印按了，册子交了，这一趟账面上是结清的。"
    "可柜下那格他推死了；里头压着什么，是他临走前亲手摆进去的。"
    "他回身看了一眼柜台，案上镜子扣着，册子并排。"
    "他没拿灯架，只从柜下摸出一枚火折，吹亮，揣进袍襟。"
    "楼门推开半扇，雨腥气灌进来。"
    "他侧身出门，先把门带上，留了一指宽的缝。"
    "石阶湿滑，他一步一步往下踩，掌垫踩实了才换脚。"
    "尾巴垂在袍摆里，吸了水，坠着。"
    "雨打在左耳缺的那半边上，凉意顺着耳骨进来。"
    "他在第三级台阶上停了停，回头看楼上。"
    "窗纸后头没灯，柜台的影子贴着窗，没动。"
    syros "接得上。"
    "他对自己说了一句，声音压在雨里。"
    "再往下，台阶拐进屋檐底下，雨声小了半截。"
    "窖门是木的，门框钉了铁条，铁条上挂着一把旧锁。"
    "他呵了口气，抹了抹锁眼。"
    "锁眼里没锈，是今早才抹过油的。"
    "他停了一下，把火折举高。"
    "门轴转着，往里让开一条缝。"
    "窖里的凉气涌出来，带着酒糟味，还有底下更深的一层土腥。"
    "他站在门口，先看台阶，一共十二级，他数了。"
    syros "十二级。"
    "他把匣子抱到胸前，锁扣贴着左耳缺的那一侧。"
    "台阶往下，黑到第七级就断在火折的光外头。"
    "雨还在檐外下，他抬脚，踩上第一级。"
    "木阶吃了他一点分量，响了一声，又哑下去。"
    "他踩到第五级，回手把窖门拢上，留了半掌宽。"
    "底下有水声，一滴，一滴，落在什么铁器上。"
    "他数着水声往下走，刀刻的那道数法，数刀只数刀。"
    "数到第九级，他停住，火折往下探。"
    "光够到窖底了。"
    "角落里堆着空酒瓮，瓮口朝下扣着，最靠里的那只瓮底渗水，滴在一只翻倒的铁盏沿上。"
    "铁盏旁边，砖地上压着一块木牌。"
    "他认得那木牌。添油用的，柄上有个被刀削平的旧刻痕。"
    $ fv_focus("syros", "sad")
    syros "……你怎么在这儿。"
    "他往下又迈一级，火折的火苗晃了晃。"
    "第十级，他的脚掌踩空了半寸，砖面上有一层湿滑的苔。"
    "他抓住旁边的铁环，匣子抵在胸口，没松手。"
    "水声还在滴，一下，又一下。"
    "他抬眼朝最深处看过去。"
    "黑里有一段台阶他数不到；那一段底下就是召窖，外人下不去。"
    "他把火折凑近嘴边，又吹旺了些。"
    $ fv_focus("syros", "neutral")
    syros "十二级，我只数到十。"
    "他的手在铁环上停着，尾巴尖的白毛扫过湿砖。"
    "底下那一层，比酒糟味更沉的味道浮上来。"
    "不是酒。是灰。"
    "他站在第十级上，先把袍角掖好，才抬脚往第十一级踩。"
    "木阶这一级没响，他踩得很轻。"
    "窖门缝里漏进来的雨声，到这里只剩一点。"
    "他停了最后一次，呵气抹了抹怀里的铜锁，确认匣子扣死。"
    syros "我算过。"
    "他踩下第十一级，光探进黑里，照到召窖口的第一块砖。"
    "砖上刻着字，浅的，指腹抹上去能辨。"
    "他弯腰，火折举低，看清了那几个刻痕。"
    "缸里的水声停了。"
    "黑里，有人在等他开口。"
    $ fv_focus("syros", "serious")
    "火折的光往上抬了半寸，照到砖堆后立着的人。"
    "旧甲左肩那道焊疤先亮出来，然后是断牙。"
    fv_spk_001 "算吏。"
    "他把契约匣往怀里拢了拢，抿了下嘴，才敢出声。"
    $ fv_focus("syros", "neutral")
    syros "你比我先到。"
    fv_spk_001 "西墙换了岗。"
    "虎的尾巴扫过砖堆，带下一点干灰。"
    "科斯塔斯盯着那点灰落在他靴面上，没伸手去掸。"
    syros "名册带来了吗。"
    fv_spk_001 "一百四十一号，页脚都按了墨点。"
    "Argos 从披风底下抽出名册，递过去，手停在半途。"
    "科斯塔斯伸手接，指尖碰到册脊，先翻到最后一页。"
    "他数页脚的墨点，数到第七个，手指停了。"
    syros "少一个。"
    fv_spk_001 "一百四十号，昨夜没下城。"
    "他把名册合上，压进契约匣，匣扣响了两次才扣死。"
    "窖里的水声又起来了，从召窖口那块砖底下渗出来。"
    fv_spk_001 "刻痕你看了。"
    syros "三个字，浅的。"
    "Argos 走近那块砖，蹲下，刀柄虎口朝下抵在膝上。"
    "他看完，拢了一下湿披风，站起来。"
    fv_spk_001 "灰记下的旧阵，我也见过一回。"
    syros "哪一回。"
    fv_spk_001 "围城第二年，北仓。"
    "科斯塔斯没接话，把火折举低，照砖面右下角。"
    "那里有一道旧划痕，五个短刻，数得清。"
    "他数刀，只数刀，数到第五下，手指按住最后那道。"
    syros "五刀，正好。"
    fv_spk_001 "要几刀才算完。"
    syros "六刀。"
    "Argos 看他，看的时间比看砖长。"
    "雨声从窖门缝挤进来一点，又被水声盖回去。"
    "科斯塔斯放下火折，从袖口抽出一把薄刀，割掌采血、在契皮上刻痕都用它，刀身有旧磨痕。"
    "他把契约匣放在砖堆上，掀开盖，取出一页空白簿纸，铺平。"
    "簿纸边角折过两折，折痕里压着一点旧火漆碎末；他把纸角抹平，血洇开时会顺着折痕走。"
    fv_spk_001 "血要按在纸上，还是砖上。"
    syros "纸承印，砖承阵。"
    "他把左手食指在袍角上擦了一遍，指腹的墨点蹭掉一点。"
    "薄刀贴上指节第一道纹。"
    "他数着刀口。"
    "一刀，刀口开了，血珠冒出来，他没缩手。"
    "第二刀他没划，刀尖悬着，左手在抖。"
    "Argos 没伸手，只把添油木牌从腰上解下来，搁在砖堆上。"
    fv_spk_001 "西墙今晚还添两次油。"
    syros "我知道。"
    "他呵了口气，抹了抹怀里的铜锁，锁已经不在怀里了。"
    "他的手摸了个空，收回，重新按住簿纸的角。"
    "第二刀落下去，比第一刀深。"
    "血在纸角聚成一点，往下洇。"
    "他用指尖蘸了血，先在簿纸页脚按了一个墨点。"
    fv_spk_001 "你按血，也按墨点。"
    syros "页脚都要按。"
    "他翻过纸，把带血的那面朝下，对准砖面右下角第五道刻痕旁边。"
    "指腹压上去，转了半圈，把印按实。"
    "水声忽然矮了一截。"
    "砖缝里渗出的水缩回去，砖面干出一圈浅色的边。"
    "科斯塔斯收回手，指头还在滴，他随手在袍角按了一道血痕。"
    "Argos 拿起添油木牌，在掌心翻了一面，又插回腰上。"
    fv_spk_001 "成没成。"
    syros "印承了。"
    "他重新抱起契约匣，抱得比进来时紧，指缝里压着那页簿纸。"
    "火折的光矮下去，他把火折又抖了一下。"
    "砖上第五道刻痕旁边，那个血印在光里慢慢转暗。"
    "水声从砖底下重新冒头，比先前缓，一步一渗。"
    "Argos 看旗，没旗可看，就先看垛口的方向，再看人。"
    fv_spk_001 "还有几处要按。"
    "科斯塔斯翻开契约匣里压着的私册，指甲停在第三行。"
    syros "两处。"
    fv_spk_001 "都在窖里。"
    syros "一处在窖里。"
    "他没说另一处在哪，先把薄刀在袍角擦干净，收进袖口。"
    "血从指节第二道纹又渗出一线，他把手举高，等它自己停。"
    "Argos 站到召窖口那块砖旁边，鞋尖离刻痕一掌远。"
    fv_spk_001 "走的时候，名册留给我。"
    syros "页脚少一个墨点的事，我先记在私册上。"
    "Argos 朝他看，断牙那边漏了一下风。"
    fv_spk_001 "记。"
    "水声一步一渗，往窖门的方向退。"
    $ fv_focus("syros", "neutral")
    "契约匣抱在胸前，匣面铜扣比窖里的水汽更凉。"
    "他把匣子放到那块砖旁的石台上，开锁前先呵气抹了铜扣。"
    syros "封存三代的契式，页数多，你签两处就够。"
    fv_spk_001 "两处哪两处。"
    syros "首行签押，末页按墨点。"
    "匣里取出的册子纸色发灰，边角用细绳锁着，绳结上压了火漆。"
    "Argos 伸手先碰火漆，指腹在漆面上压了压，没掰。"
    fv_spk_001 "封存三代，封的是谁。"
    syros "封使用者，也封契约匣。"
    syros "我死之后，匣子归谁，谁接这条账。"
    "水声还在退，退到窖门附近，停在门槛那条石缝里。"
    "Argos 拢了一下披风，红布上的水珠落在石台上，聚成一小摊。"
    fv_spk_001 "接账的人现在在册子上吗。"
    syros "在，第三页。"
    syros "名字是我写的，墨点按过了。"
    "Argos 看旗的习惯没地方使，就先看石台的砖，再看窖壁的垛口，最后看人。"
    fv_spk_001 "条件，报数目。"
    syros "三条。"
    syros "一，事后名册留你，页脚墨点我来按。"
    syros "二，配给簿不动，箭册照旧，账面结平。"
    syros "三，三代之内，任何人开匣复用，销的是他的名。"
    "Argos 的刀还挂在腰上，虎口朝下。"
    fv_spk_001 "销名，我怎么知道销了没。"
    syros "名册上页脚会空一个点。"
    syros "页脚空了点，这一条就算销讫。"
    "Argos 停了三息，断牙那边漏了一下风。"
    fv_spk_001 "第四条呢。"
    syros "没有第四条。"
    "他解开细绳，火漆裂成两半，一半落进匣底的凹槽里，正合缝。"
    "册子翻到首行，空白处只有一行小字，他没念。"
    "他把薄刀又从袖口抽出来，在袍角擦第二遍。"
    fv_spk_001 "要血。"
    syros "要血，两处都要。"
    "Argos 伸出左手，在小指外侧划了一道，血珠比科斯塔斯的大。"
    fv_spk_001 "先给我笔。"
    "匣侧的笔槽里插着一支旧笔，杆上缠的线磨得发亮。"
    "科斯塔斯把笔递过去，递到一半收了一下，又递完。"
    "Argos 接笔，在首行落押，笔画很重，纸背透出印子。"
    "末页他按墨点，按完抬手，掌垫在册页上方停了一息才离开。"
    fv_spk_001 "轮到你。"
    "科斯塔斯割手的位置和上次一样，指节第二道纹。"
    "血比上一次出得慢，他把手指悬在首行上方等。"
    "等的时候他数窖壁上的刻刀痕，数到第七刀，手停了。"
    "数别的，手会停。"
    "他重新数刀，只数刀，数到第七刀接着往下，血落进了首行。"
    "他签押的笔画很轻，轻到首行那个押字比 Argos 的矮半截。"
    "末页按墨点，按下去之前他先在私册上记了一行，才落手。"
    fv_spk_001 "私册记的什么。"
    syros "结清二字，加今日日期。"
    fv_spk_001 "三代之内，我能看吗。"
    syros "我死之后，归你。"
    "Argos 把笔放回笔槽，放的位置和原来差半指，他看了一眼，没调。"
    fv_spk_001 "添油木牌，还差两个时辰的量。"
    syros "我知道，木牌在我袖袋里。"
    "他把袖袋里的木牌摸出来，牌面油渍已经浸到背面。"
    "Argos 接牌，攥在手里，攥的位置和昨天一样。"
    fv_spk_001 "册子锁回匣里。"
    "科斯塔斯锁册，细绳绕三道，火漆用匣底的凹槽重新烙合。"
    "烙合的时候他呵气抹了一次铜扣，又抹了一次。"
    fv_spk_001 "三代，从今日算。"
    syros "从墨点干透那刻算。"
    "两人都看着末页那个墨点，看它由亮转暗。"
    "窖门方向的水声又渗进来一步，停回石缝里。"
    "科斯塔斯把契约匣重新抱回胸前，抱的位置比来时紧了一扣。"
    "Argos 看他左耳烧缺的半边，看了两息，没开口。"
    fv_spk_001 "眼下那纹，比昨夜深。"
    syros "签完会再深一截，我算过。"
    fv_spk_001 "深到哪一截算到底。"
    syros "接不上账的那一截。"
    "Argos 把刀柄换到虎口朝上，又换回去。"
    fv_spk_001 "走之前，末页那行小字，念给我听。"
    "他的手指停在匣扣上，抿了下嘴，才出声。"
    syros "小字是旧文，念不全。"
    fv_spk_001 "念全的部分。"
    syros "召厄者，及承匣者。"
    "Argos 看他，左边犬牙的断口压着下唇。"
    fv_spk_001 "从今日起，你念我名册上的番号还是名字。"
    syros "名字还能用两年。"
    "Argos 把添油木牌收回腰侧，和刀放在同一边。"
    fv_spk_001 "水退完了，上窖。"
    "科斯塔斯最后核了一遍契匣锁扣，核完在私册页脚按下一个墨点。"
    "墨点按下去，指节第二道纹的血在纸边蹭出一道浅印。"
    "他把私册合上，塞回袍内，契约匣换到左手抱。"
    "Argos 先迈上窖梯，断牙那边在暗里又漏了一下风。"
    fv_spk_001 "梯子第九级松，扶墙。"
    if wire_auto:
        jump vn5_ch01_a
    else:
        menu:
            "血替我落名，自己不落笔":
                jump vn5_ch01_a
            "在契皮上补刻'城在契存，城亡契废'":
                jump vn5_ch01_b
            "先拿汤勺压阵，我的血随后再落":
                jump vn5_ch01_c
    jump vn5_ch02

label vn5_ch01_a:
    jump vn5_ch02

label vn5_ch01_b:
    jump vn5_ch02

label vn5_ch01_c:
    jump vn5_ch02

# ---------- Ch02 ----------
label vn5_ch02:
    $ fv_bgm("investigate")
    scene bg vn5_018
    $ fv_focus("syros", "serious")
    "门缝里透出的灯油味混着霉味，科斯塔斯的鼻端贴在木头上。"
    call vn5_cg_mount_cg02  # CG 挂载: cg02
    $ fv_focus("syros", "neutral")
    syros "翻页声停了。"
    $ fv_focus("syros", "serious")
    syros "他在看配给簿的末页。"
    if WIRE_QA:
        $ renpy.pause(1.0, hard=True)
        $ _wire_shot("ch02_head.png")
    $ fv_focus("pyros", "neutral")
    "尼基塔斯先闻了一下空气，才开口。"
    pyros "灯芯又响了一次，间隔比刚才短。"
    $ fv_focus("pyros", "serious")
    pyros "有人醒了。"
    "科斯塔斯的爪把契约匣抱得更紧，指腹压在铜扣上。"
    $ fv_focus("syros", "confident")
    syros "醒来就看末页。"
    $ fv_focus("syros", "neutral")
    syros "末页记的是欠数。"
    "石壁上有一小片剥落的灰泥，泥下露出更老的刻痕，被炭字盖了一半。"
    "尼基塔斯的尾尖扫过地面，扫开一小堆碎炭。"
    $ fv_focus("pyros", "confident")
    pyros "这窖里从前也记过账。"
    $ fv_focus("syros", "neutral")
    syros "记的是酒，不是人。"
    syros "酒喝完就销账。"
    "门后传来木凳腿蹭地的声音，很慢，一下，又一下。"
    "科斯塔斯抿了下嘴，压着声开口。"
    syros "起来了。"
    syros "起来就要问我要数。"
    "尼基塔斯侧过头，竖瞳在暗里收细。"
    $ fv_focus("pyros", "neutral")
    pyros "他要问的数，在你匣子里。"
    pyros "也在你嘴里。"
    "科斯塔斯低头呵了一口气，用袖口抹了抹匣面的铜扣，又凑近看。"
    $ fv_focus("syros", "neutral")
    syros "铜扣没花，锁还接得上。"
    "他的尾尖却绷成一条直线，贴在腿后不动。"
    "门后的脚步停在门内侧，一只手掌按上门板的闷响传出来。"
    syros "他按门了。"
    syros "按门是让我报数。"
    "尼基塔斯退半步，把门缝前的位置让出来，爪收回袍袖。"
    $ fv_focus("pyros", "neutral")
    pyros "那么报什么，你定。"
    pyros "我听。"
    "科斯塔斯把匣子从胸前转到臂弯里，掀开一道缝，只露出配给簿的页脚。"
    "页脚有一个墨点，是他自己按的。"
    $ fv_focus("syros", "neutral")
    syros "国库的数我今晨核过。"
    syros "核过就藏不住太久。"
    "门板又被按了一下，比上一次重。"
    "科斯塔斯抿了下嘴，比上回更短。"
    syros "问我什么，我先想好。"
    syros "想好了再开口。"
    "尼基塔斯看着他，金眼里的光落在那个墨点上。"
    $ fv_focus("pyros", "neutral")
    pyros "墨点是好习惯。"
    pyros "墨点在，页就是核完收过的，没添私笔。"
    "科斯塔斯的左耳动了动，缺了半边的耳廓在暗里只剩一线轮廓。"
    $ fv_focus("syros", "neutral")
    syros "私笔我也记。"
    syros "记在另一本，那一本我不给你看。"
    $ fv_focus("pyros", "neutral")
    pyros "我不问那一本。"
    pyros "我问现在门后这个人要听的那一本。"
    "门后的人隔着门板敲了两下，一下轻，一下重。"
    "科斯塔斯的爪停在匣盖上，指腹压着锁扣边缘，压出一道白印。"
    $ fv_focus("syros", "neutral")
    syros "一下轻，一下重。"
    syros "这是催账的敲法。"
    "他把匣子重新抱回胸前，转向门板。"
    syros "报数之前，我最后核一遍。"
    "尼基塔斯的尾在地上收拢，盘住自己的足爪。"
    $ fv_focus("pyros", "neutral")
    pyros "核吧。"
    pyros "我等。"
    "科斯塔斯翻开匣盖，指头点着页脚的墨点，一页一页往后翻。"
    "翻到末页，他的指头停住了。"
    $ fv_focus("syros", "neutral")
    syros "末页这行数，报出去就收不回来。"
    syros "报多报少，门都在那边。"
    "尼基塔斯凑近，鼻端对着那页纸闻了一下。"
    $ fv_focus("pyros", "neutral")
    pyros "墨是今晨的，没掺水。"
    pyros "纸页没折角，没誊过副本。"
    "科斯塔斯合上末页，抬起头。"
    $ fv_focus("syros", "neutral")
    syros "那就报。"
    "门板后的手掌又按上来，这次按着不动了。"
    if wire_auto:
        $ flag_trust_dragon = True
    else:
        menu:
            "如实报国库存亡之数":
                $ flag_trust_dragon = True
                jump vn5_ch02_a
            "报喜藏忧":
                $ flag_hide_truth = True
                jump vn5_ch02_b
            "只问代价不报家底":
                $ flag_ask_price = True
                jump vn5_ch02_c
    if WIRE_QA:
        $ renpy.pause(0.8, hard=True)
        $ _wire_shot("ch02_tail.png")
        $ renpy.quit()
    jump vn5_ch03

label vn5_ch02_a:
    $ flag_trust_dragon = True
    jump vn5_ch03

label vn5_ch02_b:
    $ flag_hide_truth = True
    jump vn5_ch03

label vn5_ch02_c:
    $ flag_ask_price = True
    jump vn5_ch03

# ---------- Ch03 ----------
label vn5_ch03:
    $ fv_bgm("suspense")
    scene bg vn5_009
    # CG: cg_vn5_ch03_01
    $ fv_focus("syros", "neutral")
    "故纸房里只剩一盏油灯，灯芯结了花，科斯塔斯用指甲掐了一下。"
    call vn5_cg_mount_cg03  # CG 挂载: cg03
    "契据匣抱在胸前，匣面的铜扣贴着他下颌的毛。"
    "地上的阵是他昨夜刻的，第七道弧还差半指，刀口在木地板上排成一行，他昨夜数过一遍，记不清了。"
    "他把最后一刀补上，搁了刀，停手。"
    syros "刀补完了。"
    "他用袖口擦掉刀柄上的木屑，退到桌边，翻开配给簿的尾页。"
    "账先记上，召唤前也记，第九年了都这样。"
    "墨迹还没干透，页脚按了一枚墨点，圆的。"
    "灯焰晃了一下，没风。"
    "他呵了口气，抹过袖中那面小铜镜，镜里的自己眼下纹路又深了一截。"
    "他把镜子扣回袖里，抱紧匣子。"
    "地板中央的阵先是从弧线里渗出灰，灰变成暗红，红得发黑。"
    "他后退半步，膝盖抵住桌沿。"
    "纸页里升起焦味，他伸手把最近的账册挪开，压上那方湿布。"
    "红光里先出来的是一条尾，鳞片黑，拖过阵界，木地板上留下一道浅浅的划痕。"
    "然后是肩，是背，是覆到腕口的黑金袍，赤足踩在阵心，爪尖没有碰那道刻线。"
    $ fv_focus("pyros", "neutral")
    "龙站直了，比房梁矮，比人高得多。"
    "他先没看科斯塔斯，先仰起下颌，鼻端朝灯焰的方向动了动。"
    pyros "灯油掺了松脂，账房的人手紧，紧到舍不得买纯油。"
    "竖瞳扫过屋子，落在桌上那摞账册，又落在墙角堆着的箭册。"
    $ fv_focus("pyros", "serious")
    pyros "先闻，再看，我教的规矩，你还留着。"
    $ fv_focus("syros", "serious")
    syros "尼基塔斯。"
    "他嗓子干了，第二个字几乎是气声。"
    $ fv_focus("syros", "neutral")
    syros "契约匣在，押金在，我算过，本金加九年的滞纳，接得上。"
    "龙的视线终于落到他脸上，先停在那半边烧缺的左耳，再落到眼下。"
    $ fv_focus("pyros", "confident")
    pyros "纹比上回深了两分，你拿命垫的账，比我垫的多。"
    "科斯塔斯抿了下嘴，才敢把后一句说出口。"
    $ fv_focus("syros", "neutral")
    syros "城要破了，粮册、箭册、丁册，我都带来了，你要先看哪一本，我念给你听。"
    $ fv_focus("pyros", "neutral")
    pyros "不急。"
    "他缓步绕开阵界，长尾在身后扫过地面，鳞片上旧裂纹一道一道，灯下泛暗金。"
    "他在桌前停下，爪从袍袖里探出，翻开最上面那本册子。"
    pyros "验账先翻最容易造假的，你的丁册做得太干净，干净得想叫人信。"
    "爪尖停在某一页，指甲点了一下，没往下翻。"
    pyros "我记你册上承下来的账，科斯塔斯，旧册第一人欠我一舱盐，上代人欠我半座桥，你欠得最少。"
    "科斯塔斯把匣子抱得更紧，铜扣硌进胸口的毛里。"
    $ fv_focus("syros", "neutral")
    syros "你来结账，还是来收账，你挑一样，别两样一起挑。"
    "龙合上册子，竖瞳缩了缩，再一点点放开。"
    $ fv_focus("pyros", "neutral")
    pyros "你把我召来拯救世界。"
    $ fv_focus("pyros", "neutral")
    $ fv_focus("syros", "serious")
    "灯芯结了一朵灯花，科斯塔斯伸手掐了，屋里暗了一半。"
    $ fv_focus("syros", "neutral")
    syros "配给簿在这儿，箭册在这儿，你先看哪个。"
    $ fv_focus("pyros", "neutral")
    pyros "先看你会藏哪个。"
    "爪把三本册子排成一列，最薄那本抽出来，翻开页脚。"
    pyros "墨点按得很齐，齐到我数得出你按了几夜。"
    $ fv_focus("syros", "neutral")
    syros "九夜，围城头九夜，之后我改在白天按。"
    $ fv_focus("pyros", "neutral")
    pyros "为什么。"
    $ fv_focus("syros", "neutral")
    syros "夜里灯油要省给伤兵的棚子。"
    "龙没接话，翻页的爪慢下来，鳞甲搭在纸面上，磨出一点沙沙的响。"
    "科斯塔斯把契约匣往怀里挪，铜扣又硌了一下胸口。"
    syros "看完了就报数，我这里等着销账。"
    $ fv_focus("pyros", "neutral")
    pyros "急什么，账跑不掉，你跑不掉。"
    "科斯塔斯的尾巴扫过凳腿，停住，尾尖的白毛压在地板上。"
    $ fv_focus("pyros", "neutral")
    "龙直起身，鼻端朝门缝的方向动了动，先闻，再开口。"
    pyros "灶上炖着东西，你倒是先给自己留了一口。"
    $ fv_focus("syros", "neutral")
    syros "那是明早的汤，给人喝的，不是给你闻的。"
    $ fv_focus("pyros", "neutral")
    pyros "给我闻过了，就算你请过我。"
    "爪从袍袖里探出来，朝桌角那只旧木勺伸过去。"
    "科斯塔斯的手比话快，先把勺子按住，又缩回去半寸。"
    $ fv_focus("syros", "serious")
    "龙还是把勺子提了起来，凑到鼻端，竖瞳对着勺柄上那道旧裂纹看了很久。"
    "然后放回原位，勺柄朝向摆得和原来差了半指。"
    $ fv_focus("syros", "neutral")
    syros "放下。"
    $ fv_focus("syros", "sad")
    syros "……那是旧人莱奥斯从前用的。"
    "龙把勺柄拨回原来的角度，爪收回袖中。"
    $ fv_focus("pyros", "neutral")
    pyros "我没有动它，我只是闻了闻，你的账上没这一项。"
    "科斯塔斯伸手把勺子抢回怀里，抱在契约匣外面，抿了下嘴才敢出声。"
    $ fv_focus("syros", "neutral")
    syros "你连勺子都要记账，你这笔开得太脏了。"
    $ fv_focus("pyros", "neutral")
    pyros "开给谁的账都脏，开给你的最干净，你该谢我。"
    "科斯塔斯低头，用袖口擦了擦勺柄，擦得很慢，一下一下。"
    $ fv_focus("syros", "neutral")
    syros "汤勺放回去，账册留下，你可以走了。"
    $ fv_focus("pyros", "neutral")
    pyros "我还没看完。"
    $ fv_focus("syros", "neutral")
    syros "你看完了，我数着你翻页，一共十一页。"
    "龙的金眼转过来，竖瞳在暗下来的屋里拉成两条细线。"
    $ fv_focus("pyros", "neutral")
    pyros "十一页，你连这个都算。"
    $ fv_focus("syros", "neutral")
    syros "我算过。"
    "爪停在册子上，没有再翻，指腹把页角压平。"
    $ fv_focus("pyros", "neutral")
    pyros "那你算算，我闻你那勺汤，该折多少盐。"
    $ fv_focus("syros", "neutral")
    syros "不折，那勺汤不是我的。"
    $ fv_focus("pyros", "neutral")
    pyros "是谁的。"
    "科斯塔斯把勺子塞回桌角，手压在上面没拿开。"
    $ fv_focus("syros", "neutral")
    syros "是一个人的，人不在了，账就销了。"
    "龙坐下，长尾从桌腿间拖过去，鳞片蹭着地板响了一声。"
    $ fv_focus("pyros", "neutral")
    pyros "销了的账我也能重开，我做这一行的。"
    $ fv_focus("syros", "neutral")
    syros "你不做这一行了，你是我召来的。"
    "屋里静了一会儿，灯花又结了一朵，这回没人去掐。"
    $ fv_focus("pyros", "neutral")
    pyros "把汤端来。"
    $ fv_focus("syros", "neutral")
    syros "为什么。"
    $ fv_focus("pyros", "neutral")
    pyros "你请了我，我总得把这一口吃完，才算把账接上。"
    $ fv_focus("syros", "serious")
    "科斯塔斯去灶上端汤，木勺插在碗沿，汤面晃出一圈油光。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯伸手把桌角的账册拖到自己面前，爪尖挑开封皮。"
    pyros "第一页就是涂改过的，墨色深了一截，笔画却顺着原来的格子走。"
    $ fv_focus("syros", "neutral")
    syros "涂改是誊抄的人手抖，数目没错。"
    $ fv_focus("pyros", "neutral")
    pyros "数目没错的账，用不着把纸都补一层浆。"
    "龙用爪尖刮下一点纸屑，凑到灯下看了看，又放在桌面上推远。"
    pyros "城仓的算吏，用这种浆糊，倒像外柜的作坊货。"
    $ fv_focus("syros", "neutral")
    syros "浆糊是我自己打的，麦粉，灶上打的。"
    "科斯塔斯把汤碗放下，先把木勺抽出来，插回桌角的陶罐里。"
    $ fv_focus("pyros", "neutral")
    pyros "先别收，我还没闻完。"
    "尼基塔斯翻过一页，指腹压着页脚的墨点，一个一个数过去。"
    pyros "每一页页脚都按一个墨点，按得很规矩，这是你的手。"
    $ fv_focus("syros", "neutral")
    syros "核完数目按一个，我自己定的记号。"
    $ fv_focus("pyros", "neutral")
    pyros "那么涂改过的三页，墨点也按了，你核过，却没换纸。"
    "科斯塔斯的手停在汤碗边，指节屈了一下，又伸直。"
    $ fv_focus("syros", "neutral")
    syros "粮册不能换纸，换纸要报，报就要过柜台。"
    $ fv_focus("pyros", "neutral")
    pyros "所以要过柜台的东西，都留在原纸上改。"
    "龙把账册合上，又从桌下抽出另一本，封皮是征兵册，边角磨得发白。"
    pyros "这本最厚，也最旧，我倒想先看这本。"
    "他翻开的动作很慢，一页只停一眼，竖瞳在名字上扫过去。"
    pyros "同一姓连着三页，征了三代，最后一栏全是同一个字的批注。"
    $ fv_focus("syros", "neutral")
    syros "那个字是殁。"
    $ fv_focus("pyros", "neutral")
    pyros "殁字写得比名字小一半，墨也省，省墨的账我没见过。"
    "科斯塔斯把契约匣往怀里收了收，胳膊压住匣盖。"
    $ fv_focus("syros", "neutral")
    syros "征兵册是抄送件，原本在城防司，我这里只留底。"
    $ fv_focus("pyros", "neutral")
    pyros "留底也留出三代，你的墨够省。"
    "龙的爪尖停在最后一页，那页后半是空白，空白处按了一个墨点。"
    pyros "空页按墨点，你核的是空页。"
    $ fv_focus("syros", "neutral")
    syros "空页也是页，数目是零，零也核。"
    $ fv_focus("pyros", "neutral")
    pyros "我做了那么多年债，头一回见人给零按记号。"
    "科斯塔斯不接话，转身去灶边添了一勺汤进碗，蒸汽上来，糊了灯焰一下。"
    "尼基塔斯的视线从册页上抬起来，落在桌角陶罐里那截木勺柄上。"
    pyros "把那把勺子给我看看。"
    $ fv_focus("syros", "neutral")
    syros "勺子是舀汤的，不是账。"
    $ fv_focus("pyros", "neutral")
    pyros "我看东西不分是不是账。"
    "科斯塔斯站在灶边没动，尾巴垂着，尾尖的白毛扫了一下腿。"
    pyros "你要护着它，就说明它入了账。入了账的东西，我有权验。"
    "科斯塔斯走回来，把木勺从陶罐里抽出来，掌心托着，先没有递。"
    $ fv_focus("syros", "neutral")
    syros "木柄，家里传下来的，柄上有磨出来的凹。"
    $ fv_focus("pyros", "neutral")
    pyros "凹是手磨的，我知道，我要闻。"
    "科斯塔斯把勺子放在龙摊开的掌上，收手时指尖在勺柄上多停了一瞬。"
    "尼基塔斯把木勺举到鼻端，闭眼，长尾在地上摆了半下。"
    pyros "油烟，麦粉，还有一点盐卤味，这是灶上的气味，很普通。"
    "他又闻了一次，这次停得更久，爪尖在勺柄的凹处轻轻按住。"
    "勺柄被长年握得发亮，凹处留着指腹的旧压痕；爪尖在柄上停了半息，拨到格中又回了半颗。"
    pyros "凹里存着一层旧味，比油烟深，是常年同一只手握出来的，握的人指节细。"
    $ fv_focus("syros", "neutral")
    syros "握勺的掌垫磨薄，一把勺握了几十年。"
    $ fv_focus("pyros", "neutral")
    pyros "几十年只握一把勺，这个人过日子省。"
    "科斯塔斯笑了半声，笑完才开口。"
    $ fv_focus("syros", "neutral")
    syros "他过日子不省，他只是只有这一把。"
    $ fv_focus("pyros", "neutral")
    pyros "只有一把还留给汤用，不留着自己看。"
    "龙把木勺放回桌面，推出半尺，停在被灯照到的地方。"
    pyros "柄尾有磨痕，磨痕之下还有刻痕，浅的，被磨快平了。"
    "科斯塔斯伸手把勺子抢回怀里，两只手拢住，掌垫压着刻痕的位置。"
    $ fv_focus("syros", "neutral")
    syros "刻的是记号，记日子用的，不用验。"
    $ fv_focus("pyros", "neutral")
    pyros "记日子的刻痕，不该刻在喂人吃饭的勺上。"
    $ fv_focus("syros", "neutral")
    syros "他没别的地方刻。"
    "灯花又结了一朵，这次科斯塔斯伸手掐了，指上沾了点灯芯灰。"
    $ fv_focus("pyros", "neutral")
    pyros "汤要凉了，你请我吃这一口，凉了就接不上账。"
    $ fv_focus("syros", "neutral")
    syros "我算过，还接得上。"
    "科斯塔斯把勺子重新插回陶罐，插得很深，只剩柄尾露在外面。"
    "尼基塔斯端起汤碗，先闻了一下，再喝，竖瞳始终落在陶罐那截柄尾上。"
    "喝完一口，他把碗放下，碗底磕在桌面上，转了半圈才停。"
    $ fv_focus("pyros", "neutral")
    pyros "吃人一口，欠人一句，从这勺起，我们逐件估价。"
    "契约匣往怀里收了收，他肘部压住匣盖。"
    $ fv_focus("syros", "neutral")
    syros "先说好，匣子里的东西不动。"
    $ fv_focus("pyros", "neutral")
    pyros "我估价，不动手，这话我说过。"
    "尼基塔斯伸出爪尖，勾住桌角那摞册子的最上一本，拖到自己面前。"
    "是最薄的一本，封皮起了毛边，书脊用麻线补过两道。"
    pyros "验账先验这个，最薄的册子最容易造假。"
    "他翻开第一页，指腹在纸面压过去，压到页脚停住。"
    pyros "墨色不一，前三页是陈墨，第四页换了新研的。"
    $ fv_focus("syros", "neutral")
    syros "第四页补记的，围城第七天墨锭断了，新锭后来才领。"
    $ fv_focus("pyros", "neutral")
    pyros "你连断墨锭的日子都记着。"
    "尼基塔斯一页页翻下去，翻得不快，竖瞳在每行数目上过一遍。"
    "翻到中段，他停了，爪尖点在一处涂改上。"
    pyros "这里改过，原数被刮掉，刮痕上有指印。"
    $ fv_focus("syros", "neutral")
    syros "原数多记了两个人的口粮，那两个人没活到月底。"
    "科斯塔斯说完，伸手把册子拉回去一点，指尖悬在刮痕上方，没落下去。"
    syros "刮掉，按新数重来，页脚我按了墨点。"
    "尼基塔斯低头看页脚，三个墨点，深浅不一。"
    $ fv_focus("pyros", "neutral")
    pyros "墨点是你的印。"
    $ fv_focus("syros", "neutral")
    syros "核完一笔按一个，谁也不许替我按。"
    "尼基塔斯把册子合上，推回去，又拖出第二本。"
    "这本厚些，封皮是硬纸裱布，角上有水渍。"
    $ fv_focus("pyros", "neutral")
    pyros "箭册。"
    $ fv_focus("syros", "neutral")
    syros "城墙上回收的箭，能用的、折的、没羽的，分三栏。"
    "尼基塔斯翻到中间某页，忽然凑近，鼻端离纸半寸，闻了一下。"
    $ fv_focus("pyros", "neutral")
    pyros "这一页沾过血，血渍被裁掉了一角。"
    $ fv_focus("syros", "neutral")
    syros "登记那天箭上有血，我裁了，血迹影响计数。"
    $ fv_focus("pyros", "neutral")
    pyros "影响的是你的眼睛，不是计数。"
    "科斯塔斯没接话，把汤罐往自己那边挪了半寸。"
    "尼基塔斯继续翻，翻完合上，爪尖在封皮水渍上敲了两下。"
    pyros "三栏的分法是你定的，前一本册子是四栏。"
    $ fv_focus("syros", "neutral")
    syros "第四栏是回收的箭杆，后来箭杆不够，栏废了。"
    $ fv_focus("pyros", "neutral")
    pyros "废栏你没划掉，留着空行到册尾。"
    $ fv_focus("syros", "neutral")
    syros "空着，万一接得上呢。"
    "尼基塔斯看着他，竖瞳慢慢收细，又慢慢放回来。"
    $ fv_focus("pyros", "neutral")
    pyros "跟守着空灶不肯撤火一个样。"
    "他把箭册推回去，爪子收进袍袖，尾尖在地面拖了一下，扫过桌腿。"
    pyros "第三件，不是册子，我要看你的手。"
    "科斯塔斯愣了半拍，先把契约匣抱得更紧。"
    $ fv_focus("syros", "neutral")
    syros "手上有墨，脏。"
    $ fv_focus("pyros", "neutral")
    pyros "我估价的东西，不怕脏。"
    "科斯塔斯抿了下嘴，才把右手从匣子上挪开，摊在灯下。"
    "指节上有一道旧裂口，掌心靠虎口处磨出了茧，指甲缝里嵌着洗不净的墨。"
    "尼基塔斯俯身，鼻端凑近那道裂口，闻了闻，没有碰。"
    pyros "裂口是刻阵的刀滑的，茧是拨算珠磨的。"
    $ fv_focus("syros", "neutral")
    syros "……嗯。"
    $ fv_focus("pyros", "neutral")
    pyros "这只手核过箭，裁过血页，刻阵数刀的时候没数过口粮。"
    $ fv_focus("syros", "neutral")
    syros "数刀的时候手会停，所以口粮是别的时候算的。"
    "尼基塔斯直起身，金色的竖瞳在灯下缩成一线，再一点点放大。"
    $ fv_focus("pyros", "neutral")
    pyros "册两件，手一件，勺子算你请客，账我记下了。"
    "他从袍袖里抽出一小片黑鳞，放在桌上，鳞面朝上，压住两本册子的页脚。"
    pyros "定金，明日验匣。"
    "科斯塔斯盯着那片鳞看了一会儿，伸手把它拿起来，对着灯照。"
    "鳞的边缘有旧裂纹，裂纹里透出一点暗红。"
    "他把鳞片收进契约匣最里层，扣上搭扣，页脚的三个墨点露在外面。"
    "灯芯又结了一朵花，他没掐，任它亮着。"
    $ fv_focus("pyros", "neutral")
    "灯油烧过半盏，账房里的木架在墙上投出细长的影。"
    $ fv_focus("syros", "serious")
    "科斯塔斯把契约匣抱回怀里，搭扣贴着下颌。"
    "尼基塔斯从册堆最底下抽出那本欠饷册，封皮是深青的布，边角磨得发白。"
    "他先用爪背拂过封皮，又凑到鼻端闻了一下。"
    $ fv_focus("pyros", "neutral")
    pyros "浆糊是三年前的，纸是两年前的，字迹倒像是最新的。"
    "他把册子摊开，长尾在地板上拖出一道极慢的弧线。"
    "第一页记的是守城第一月的欠饷，人名一列一列往下排。"
    pyros "第一遍，我看数目。"
    "他的爪指压着行往下滑，滑到页脚停住，那里有一个墨点。"
    $ fv_focus("syros", "neutral")
    syros "墨点是我按的，核完一遍按一个。"
    $ fv_focus("pyros", "neutral")
    pyros "页脚的墨点比页内的字还整齐，你核数目的手比记账的手稳。"
    "他翻过第一页，纸声很轻。"
    pyros "第二遍，我看名字。"
    "金瞳贴得更近了些，竖瞳在灯下细细地开合。"
    "有几行名字旁边画着小圈，圈里补了数目，墨色比正文浅。"
    $ fv_focus("syros", "neutral")
    syros "圈里的是补发的，补过一次，账不能销两回。"
    $ fv_focus("pyros", "neutral")
    pyros "补发的批文呢。"
    $ fv_focus("syros", "neutral")
    syros "在故纸房，第三架，最下面一层压着。"
    $ fv_focus("pyros", "neutral")
    pyros "压着，好一个说法。"
    "他继续往下翻，翻到中段，指腹在某一页停了停。"
    "那一页的名字列得密，欠饷的数目却都是小数。"
    pyros "这一页的人发饷发得勤。"
    $ fv_focus("syros", "neutral")
    syros "他们是倒夜香和守水门的，按日结，按日结就欠得少。"
    $ fv_focus("pyros", "neutral")
    pyros "按日结的人最容易被账册吃掉，你把他们排得这么密，是怕丢。"
    "科斯塔斯没接话，把匣子抱得更紧，尾尖在腿边卷了一下。"
    "尼基塔斯翻回第一页，从头再来。"
    "第三遍他翻得最慢，爪指每过十行便屈一次，在数行数。"
    "数到页脚，他屈指的节奏停了半拍。"
    pyros "第三遍，我看页脚。"
    $ fv_focus("syros", "neutral")
    syros "页脚有什么可看的。"
    $ fv_focus("pyros", "neutral")
    pyros "墨点一共有四十一个，册子一共四十一页，可第十一页的墨点淡。"
    "他把册子举到灯前，转了一个角度。"
    "第十一页页脚的墨点边缘发虚，浸开的范围比别处宽。"
    $ fv_focus("syros", "neutral")
    syros "那一页纸潮过一次，墨落上去就散了。"
    $ fv_focus("pyros", "neutral")
    pyros "潮过，纸却没皱，是墨先按的，纸后潮的。"
    "他把册子平放回桌上，掌垫压住封皮，没有再合上。"
    $ fv_focus("syros", "neutral")
    syros "你翻了三遍了。"
    $ fv_focus("pyros", "neutral")
    pyros "三遍，一遍数目，一遍名字，一遍墨点。"
    "他抬眼看科斯塔斯，金瞳里映着灯芯那朵没掐的花。"
    pyros "数目对得上，名字补得齐，墨点里有一页是描上去的。"
    "科斯塔斯抿了下嘴，才开口。"
    $ fv_focus("syros", "neutral")
    syros "描的那页，人已经死了，饷没处发，账不能空着。"
    $ fv_focus("pyros", "neutral")
    pyros "所以你补了一笔，让死人还能领到饷。"
    $ fv_focus("syros", "neutral")
    syros "我算过，空页比假页更难看。"
    "尼基塔斯把爪从封皮上收回来，缩进袍袖。"
    "长尾绕过桌腿，尾尖轻轻搭在自己脚边。"
    $ fv_focus("pyros", "neutral")
    pyros "这一笔我不揭，记在你名下，利息也记在你名下。"
    "他把欠饷册往科斯塔斯那边推了半寸，只推了半寸。"
    $ fv_focus("syros", "neutral")
    syros "你不收走。"
    $ fv_focus("pyros", "neutral")
    pyros "收走的是债，留下的是抵押，册子留在你手边，账才接得上。"
    "科斯塔斯伸手接住册子的边，指腹在深青的封皮上停着。"
    "灯芯的花终于烧尽，落进灯油里，光矮了一截。"
    "他呵了一口气，凑近册页又看了一遍页脚，然后按下一个新的墨点。"
    "墨点落在第十一页，压在那圈虚边旁边，边缘很齐。"
    if wire_auto:
        jump vn5_ch03_a
    else:
        menu:
            "三册全抱出来，任他翻":
                jump vn5_ch03_a
            "欠饷册留下，其余两册验":
                jump vn5_ch03_b
            "顶回去：契皮是我的名，不是你的印":
                jump vn5_ch03_c
    jump vn5_ch04

label vn5_ch03_a:
    jump vn5_ch04

label vn5_ch03_b:
    jump vn5_ch04

label vn5_ch03_c:
    jump vn5_ch04

# ---------- Ch04 ----------
label vn5_ch04:
    $ fv_bgm("dread")
    scene bg vn5_009
    # CG: cg_vn5_ch04_01
    $ fv_focus("syros", "neutral")
    "召窖里点着一盏豆油灯，火苗贴着灯芯不敢长。"
    call vn5_cg_mount_cg04  # CG 挂载: cg04
    "石壁上昨夜的召篆烧剩半圈，焦痕一直延到地面的刻阵槽。"
    "刻阵槽旁边留着一行爪痕，深浅不齐，写的是验资四个字。"
    "验资底下还有两个小字，暂用。"
    "科斯塔斯蹲在案前，把黄铜契约匣从怀里放到案心。"
    "匣面七道环刻得深，铜色发乌，锁扣缺一枚铆钉。"
    "那枚铆钉缺了快十年，缺口的边沿磨圆了，不割手。"
    "开匣要错半分角度，他把匣盖抬起一指宽，往左推，再掀。"
    "匣底的骨刀和半锭墨露出来，刀身上还沾着昨夜的血垢。"
    "骨刀旁压着一页拟稿，纸角折过两回，折痕都发白了。"
    "他把骨刀取出来，在袖口内侧蹭了两下，刀刃对准自己左手的指腹。"
    "割下去之前他绷住脸，才下刀。"
    "血珠冒出来，他用骨刀背接住，刮进半锭墨里。"
    "血进墨要搅三十圈，这是旧法，搅少了字落不住皮。"
    "他一边搅一边数，数到第三十圈，墨色发暗，稠得挂得住刀背。"
    "缠指腹的布条是从旧衣上撕的，撕口参差，他缠了两道打了个死结。"
    "案上摊着一张契皮，皮面暗黄，四角压着四块河石。"
    "皮子是前日从旧市换来的，卖皮的说货是海国来的存货，边沿带着盐渍。"
    "盐渍没有刮净，他拿指甲剔了两下，剔不掉就算了。"
    "他用一根烧过的炭条在皮面弹了线，行距照着城仓账簿的规制，一指宽。"
    "炭线弹了七道，弹到第七道，他退后半步看了一遍，行与行平行。"
    "弹完线他把炭条搁进碟沿，指腹上的黑灰蹭在裤缝上擦了两下。"
    "窖顶的排水口滴下一滴水，落在石槽里，隔了七息又是一滴。"
    "石槽里的水面浮着一层灰，每一滴落下去，灰就散开一次再聚回来。"
    "他从怀里摸出私册，翻开昨夜那页，把爪痕一行誊在页尾。"
    "誊完合上，私册塞回怀里，贴着那把木汤勺。"
    "汤勺柄磨得发亮，勺柄隔着布顶在肋下，他没掏出来看。"
    $ fv_focus("pyros", "neutral")
    "台阶上传来脚步，很慢，一级一级，不带尘土的声响。"
    "尼基塔斯下来，黑袍扫过最后一级台阶，长尾在身后拖出一道浅印。"
    "他在阶脚站定，先闻空气，鼻端朝着灯的方向。"
    pyros "血的味道，隔着五级台阶就到了，搅得很匀。"
    $ fv_focus("syros", "neutral")
    syros "匀才有用，血墨不匀，契皮吃字，字一吃就变。"
    $ fv_focus("pyros", "serious")
    pyros "字变了契也变，你倒是谨慎。"
    "他绕过案角，鼻端在契皮上方悬了一息，又移到墨碟上。"
    "爪尖在碟沿碰了一下，收回去时指腹上带起一点墨，他把它抿进指缝。"
    $ fv_focus("pyros", "confident")
    pyros "血是今晨的，墨是旧的，你把新旧配在一起，配比心里有数。"
    $ fv_focus("syros", "confident")
    syros "血三墨七，旧例是这么写的，写在我抄的那一页上。"
    $ fv_focus("pyros", "neutral")
    pyros "旧例是前代召唤者的，你抄他的方子，走他的路。"
    "科斯塔斯把墨碟往自己这边挪了半寸，指腹的刀口用布条缠上。"
    $ fv_focus("syros", "neutral")
    syros "方子是方子，路是我自己的，账分开记。"
    $ fv_focus("pyros", "neutral")
    pyros "分得开吗，你的血已经在墨里了。"
    "尼基塔斯在案对面坐下，赤足的爪搭上桌沿，尾梢垂到地面。"
    "灯焰照到他的鳞，肩背的黑鳞上一道旧裂纹横着，裂纹里没有新光。"
    "裂纹走向从肩胛斜到腰侧，中间断了一指宽，断口的鳞色比两头浅。"
    "科斯塔斯的视线在那道裂纹上停了两息，又落回契皮。"
    $ fv_focus("syros", "neutral")
    syros "今日落契，第一条先落。"
    $ fv_focus("pyros", "neutral")
    pyros "落之前，把昨夜没谈拢的那一行摆到案上来。"
    $ fv_focus("syros", "neutral")
    syros "摆的是纸，不是话，话昨夜说尽了。"
    $ fv_focus("pyros", "neutral")
    pyros "纸上有话，落一行就是一句话，说尽的还得再落一遍。"
    "科斯塔斯提笔，笔尖在墨碟边刮掉多余的墨。"
    "笔落在契皮首行，血墨洇进皮纹，他一笔一笔写，写得比城仓的账还慢。"
    "一行落完，他搁笔，等墨干。"
    "干透要一炷香，他就坐着数灯焰跳动的次数。"
    "数到六十，他用指腹试了试字面，字面发涩，干透了。"
    "干透的字边起一层薄粉，指腹压过去，粉被压进皮纹里，字面又沉了一分。"
    "再落第二行，再等，再试。"
    "等到第二行的空当，他起身去气窗底下站了一息，光落在他的左耳上。"
    "耳缺的断面遇光发红，他抬爪挡了一下，退回案前。"
    "写到第九行，案上排着一列字，墨色一律，行距一律。"
    pyros "一行干一行，你不嫌慢。"
    $ fv_focus("syros", "neutral")
    syros "嫌。可是湿墨叠湿墨，皮子吃字不匀，前代有张契就是这么废的。"
    $ fv_focus("pyros", "neutral")
    pyros "前代的废契你也见过。"
    $ fv_focus("syros", "neutral")
    syros "见过拓片，废契上涂改了七处，七处全在尾款那一页。"
    "尼基塔斯的竖瞳收窄了一线，又松开。"
    $ fv_focus("pyros", "neutral")
    pyros "所以你最恨涂改。"
    $ fv_focus("syros", "neutral")
    syros "涂改过的账我核过三本，三本全对不上总数。"
    "他蘸墨，落到关键那一行，笔尖顿住。"
    "那一行写的是价目，愿望的价目，他先前拟的稿里写的是物。"
    "物字起笔是横，他横起了笔，收笔却停在一半。"
    syros "这里要议。"
    $ fv_focus("pyros", "neutral")
    pyros "议什么，字都起头了。"
    $ fv_focus("syros", "neutral")
    syros "价目按物计。粮、布、铁、药，城仓里有的是目，折价清楚。"
    "他把笔放下，从匣里抽出一页拟稿，推到案心。"
    "拟稿上列着七栏，粮、布、铁、药、薪、盐、油，每栏都有折价小字。"
    "折价小字用的是冬月的价，旁边用更小的字注了腊月的预估，两行价差得很开。"
    syros "按物计，一笔一笔结得清，结清就是结清，尾款归零。"
    $ fv_focus("pyros", "neutral")
    pyros "归零。"
    "尼基塔斯伸出爪，把那页拟稿拈起来，凑到灯下看。"
    "爪尖点着最后一栏的数目，停了三息。"
    pyros "一百一十文。"
    $ fv_focus("syros", "neutral")
    syros "是。按市易所冬月的价，折完剩这个数。"
    $ fv_focus("pyros", "neutral")
    pyros "你把我的价折成一百一十文。"
    $ fv_focus("syros", "neutral")
    syros "折的是物，不是你。"
    $ fv_focus("pyros", "neutral")
    pyros "你折的不是东西，是我。"
    "他把拟稿放回案上，掌腹压住纸角，压得纸面起了一道折。"
    pyros "围城十一年，城头那面旗没倒过，你答应用一段一段的关系来付。"
    $ fv_focus("syros", "neutral")
    syros "我没答应过关系，我答应的是愿。"
    $ fv_focus("pyros", "neutral")
    pyros "愿要付价。人命不许抵，这是规矩里写死的。"
    $ fv_focus("syros", "neutral")
    syros "那就写物。"
    $ fv_focus("pyros", "neutral")
    pyros "不写物。"
    $ fv_focus("syros", "neutral")
    syros "不写物，写什么，总不能写空。"
    $ fv_focus("pyros", "neutral")
    pyros "空栏比错栏好改，这一行我不让它空着，也不让它错着。"
    "科斯塔斯重新提笔，笔尖落向契皮上那半个物字。"
    "他想把那一横描完，再添上后面三笔。"
    "尼基塔斯的爪伸过来，指腹压在他的笔杆上。"
    "笔停住，笔尖的墨坠下去一滴，落在契皮上，正好落在物字旁边。"
    "爪没有用力，只是压着，压得笔杆抬不起来。"
    pyros "这一行不许改。"
    $ fv_focus("syros", "neutral")
    syros "契皮还没落定，现在改，一笔的事。"
    $ fv_focus("pyros", "neutral")
    pyros "一笔的事也是改。"
    "指腹从笔杆移到那半个物字上，盖住它。"
    "指腹压下去，契皮上留下一圈浅印。"
    $ fv_focus("syros", "neutral")
    syros "你压着的是我的字。"
    $ fv_focus("pyros", "neutral")
    pyros "压着的是你要毁掉的行。"
    "灯焰矮了半分，窖里两道影子在石壁上叠在一处。"
    "科斯塔斯的手没松，指甲抠进笔杆的漆缝里。"
    $ fv_focus("syros", "neutral")
    syros "这行我不认。"
    $ fv_focus("pyros", "neutral")
    pyros "认不认不由笔说了算，由账说了算。"
    $ fv_focus("syros", "neutral")
    syros "账在契上，契在我手里落笔。"
    $ fv_focus("pyros", "neutral")
    pyros "你的笔是骨刀削的，墨是你自己的血，落到皮上就归契管，不归你管。"
    "爪抬起来，物字旁边那滴坠墨已经干了一半。"
    "尼基塔斯蘸了血墨，在那半行上补字，补得比科斯塔斯写还慢。"
    "关系两个字落定，笔画收尾带出细钩，钩尖挑向下一行。"
    pyros "价不作金银计，不作粮铁计，作关系计。"
    pyros "每个愿望，一段关系，一段一段付。"
    $ fv_focus("syros", "neutral")
    syros "关系怎么折价，折给谁看。"
    $ fv_focus("pyros", "neutral")
    pyros "折给我看。"
    "他把笔搁回笔山，笔山是陶的，缺一个齿。"
    pyros "人命太便宜，我要收你舍不得的。"
    "窖里静下来，只剩排水口的水滴，隔七息一滴。"
    "科斯塔斯抿了下嘴，才开口。"
    $ fv_focus("syros", "neutral")
    syros "城里舍不得的东西，十一年围下来，剩得不多了。"
    $ fv_focus("pyros", "neutral")
    pyros "剩得不多的才贵。"
    $ fv_focus("syros", "neutral")
    syros "粮贵，药贵，盐贵，这些都入得了账。"
    $ fv_focus("pyros", "neutral")
    pyros "我不要粮。"
    $ fv_focus("syros", "neutral")
    syros "那你要什么。"
    $ fv_focus("pyros", "neutral")
    pyros "你数你的栏，我收我的目，目跟你那些栏不重。"
    "他站起来，绕到科斯塔斯身侧，长尾从案腿边绕过去。"
    "尾梢扫过地面那道旧拖痕，拖痕是昨夜抬柴留下的，尾梢没有沾灰。"
    pyros "你昨夜让我翻的册子里，有一页你自己都没翻。"
    "科斯塔斯把契约匣往怀里收，抱住，指节压在匣盖上。"
    $ fv_focus("syros", "neutral")
    syros "私册只记数目，不记别的。"
    $ fv_focus("pyros", "neutral")
    pyros "私册第一页第一个字，就不是一个数目。"
    "水滴落进石槽，这一滴隔了九息。"
    $ fv_focus("syros", "neutral")
    syros "第一条按物。"
    $ fv_focus("pyros", "neutral")
    pyros "第一条按关系。"
    pyros "我问一句，你与城头那位将军之间，算不算一段关系。"
    $ fv_focus("syros", "serious")
    syros "将军与我之间是军令和粮册，算数目。"
    $ fv_focus("pyros", "neutral")
    pyros "数目轮不到我收，我收的不在册上。"
    $ fv_focus("syros", "neutral")
    syros "不在册上的，你从哪儿验。"
    $ fv_focus("pyros", "neutral")
    pyros "昨夜城头换防，你算的十二支折箭，箭册送上去之前你去了西墙。"
    $ fv_focus("syros", "neutral")
    syros "去西墙是核数，箭垛的数对不上，得亲眼数。"
    $ fv_focus("pyros", "neutral")
    pyros "数箭用不着在墙下站一炷香。"
    $ fv_focus("syros", "neutral")
    syros "站的是账房的习惯，数目要盯到落册才算数。"
    $ fv_focus("pyros", "neutral")
    pyros "习惯也算一段，不入册，入我的目。"
    "尼基塔斯俯身，鼻端凑近契皮，闻那两个新字的墨。"
    pyros "血墨里你的血占三成，这两个字里有你，你已经付过一成了。"
    $ fv_focus("syros", "neutral")
    syros "那是墨钱。"
    $ fv_focus("pyros", "neutral")
    pyros "在你这儿是墨钱，在契上就是头款。"
    "科斯塔斯的尾收到椅子腿边，尾尖的白毛压进石缝。"
    "他盯着那两个字看了很久，久到灯焰跳了三次。"
    "然后他抽出一张草稿纸，在上面把关系两个字抄了一遍。"
    "抄完，他在字上画了一道横，横得很直。"
    $ fv_focus("syros", "neutral")
    syros "先记在草账上，正账等我想通再誊。"
    $ fv_focus("pyros", "neutral")
    pyros "想不通呢。"
    $ fv_focus("syros", "neutral")
    syros "想不通也要誊，契不等我。"
    $ fv_focus("pyros", "neutral")
    pyros "十一年围城都不曾催你，一张皮子倒催起你来了。"
    $ fv_focus("syros", "neutral")
    syros "围城催的是城，契催的是我，两头不一样。"
    "尼基塔斯直起身，回到案对面坐下。"
    $ fv_focus("pyros", "neutral")
    pyros "那你先把契上剩下的行念完，念完再决定誊不誊。"
    "科斯塔斯把契皮摆正，四块河石重新压过四角。"
    "血墨的碟子挪到右手边，笔搁在碟沿上备用。"
    "他清了清喉咙，声音压得比灯焰还低。"
    $ fv_focus("syros", "neutral")
    syros "第一行，召厄者一名，以在册之名开阵，应召者循阵即至。"
    $ fv_focus("pyros", "neutral")
    pyros "此条昨夜已验，落一字。"
    "科斯塔斯提笔，在第一行尾补一个讫字，补完等墨干。"
    "等的空当里，他从怀中摸出那把木汤勺，勺柄在指间转了半圈。"
    "勺柄磨得发亮，亮圈正好在虎口压的位置。"
    "勺头的木色深，柄浅，深浅交界处有一道旧裂纹，裂纹没断透。"
    "他把勺子又塞回怀里，动作比取出来快。"
    pyros "勺子不参战，我知道。"
    $ fv_focus("syros", "neutral")
    syros "勺子不在账上，不劳你验。"
    $ fv_focus("pyros", "neutral")
    pyros "不在账上的东西，最经不起验。"
    "墨干了，他念第二行。"
    $ fv_focus("syros", "neutral")
    syros "第二行，愿由许者出，果由许者受，不转旁人。"
    $ fv_focus("pyros", "neutral")
    pyros "落讫。"
    "落讫，等干，第三行。"
    $ fv_focus("syros", "neutral")
    syros "第三行，许愿者偿付名、寿、血三者之一，已付寿数九年。"
    $ fv_focus("pyros", "neutral")
    pyros "寿数的味道我在你腕上闻到过，真付过，落讫。"
    "科斯塔斯的手腕在袖子里转了一下，契约环昨夜已经取下，腕骨上留着一圈浅红。"
    "浅红压着旧茧，茧是核账翻册磨出来的，红圈正好套在茧上。"
    "他落讫，第四行。"
    $ fv_focus("syros", "neutral")
    syros "第四行，愿不得以旁人性命抵偿，不论亲疏，不论数目。"
    $ fv_focus("pyros", "neutral")
    pyros "这一行你昨夜问过两遍。"
    $ fv_focus("syros", "neutral")
    syros "问过两遍，今天念一遍就够了。"
    $ fv_focus("pyros", "neutral")
    pyros "念完有什么想头。"
    $ fv_focus("syros", "neutral")
    syros "想头是，人命不能抵，物就该能抵。"
    $ fv_focus("pyros", "neutral")
    pyros "绕回来了。"
    $ fv_focus("syros", "neutral")
    syros "绕回来了。"
    "尼基塔斯笑的时候只动眼，眼角的纹路压着灯影。"
    $ fv_focus("pyros", "neutral")
    pyros "那我把第四行和价目那行连起来念给你听。"
    pyros "命不许抵，钱粮不许抵，剩下的，只有你舍不得的。"
    $ fv_focus("syros", "neutral")
    syros "舍不得的也分贵贱。"
    $ fv_focus("pyros", "neutral")
    pyros "分。我收贵的。"
    $ fv_focus("syros", "neutral")
    syros "贵贱谁定。"
    $ fv_focus("pyros", "neutral")
    pyros "舍不得的人定。你舍不得什么，你不报账，你袖着。"
    "第五行，第六行，一行一行念下去。"
    "念到愿期、念到核账、念到违约的息口，每行落讫，每行等干。"
    "念到息口那一行，尼基塔斯多看了一眼，爪尖在行尾点了一下。"
    pyros "息口按月计，写得狠。"
    $ fv_focus("syros", "neutral")
    syros "狠才收得住欠账，城仓的老规矩。"
    $ fv_focus("pyros", "neutral")
    pyros "你的老规矩围了你十一年。"
    $ fv_focus("syros", "neutral")
    syros "围得住城，也围得住账。"
    "等干的空当他也不闲，把拟稿的七栏逐栏重折过一遍，折进袖底。"
    "窗外的光从气窗斜进来一线，落到案角，又移开。"
    "光移开的时候，案角那块河石上的水汽干了，石面留下一圈浅白的印。"
    "午后过了大半，契皮上排满了字，只剩末行空着。"
    "末行挤在骑缝下面，字位比别行小一半。"
    "留白那一片皮色比旁边深半分，边角压着一道浅折，折痕里积着旧灰。"
    "科斯塔斯把契皮举近灯，侧过一个角度。"
    "那个角度只能看清前半行，后半行沉在皮纹的阴影里。"
    syros "末行是小字。"
    $ fv_focus("pyros", "neutral")
    pyros "是小字。"
    $ fv_focus("syros", "neutral")
    syros "小字也要念。"
    $ fv_focus("pyros", "neutral")
    pyros "念不念，读不读，你自己定。"
    "他放下契皮，看向末行的空位。"
    "末行还没落字，要落的是他自己的押。"
    "押落在末行，末行的小字先于押，这是行序。"
    "科斯塔斯把契皮放平，指腹从第一行捋到末行，停在小字上方。"
    pyros "我昨夜说过，核是数目的事，读是字面的事。"
    $ fv_focus("syros", "neutral")
    syros "数目我核过三遍。"
    $ fv_focus("pyros", "neutral")
    pyros "字面呢。"
    "灯芯结了花，火苗矮下去，窖里暗了一半。"
    "科斯塔斯拿剪子剪了灯芯，火苗重新立起来。"
    "灯油下去小半盏，他往碟里又续了一勺，油线顺着碟沿流进去。"
    "他盯着那行小字，小字在阴影里，要看清得把皮子再侧过去。"
    if wire_auto:
        $ flag_ch04_A_read_full = True
    else:
        menu:
            "全文读毕再签":
                $ flag_ch04_A_read_full = True
                jump vn5_ch04_a
            "跳过末行小字签押":
                $ flag_ch04_B_skip_small = True
                jump vn5_ch04_b
            "在第一条旁加注":
                $ flag_ch04_C_note_first = True
                $ flag_ch04_A_全文读毕再签 = True
                $ flag_ch04_B_跳过末行小字 = True
                $ flag_ch04_C_在第一条旁加注 = True
                jump vn5_ch04_c
    jump vn5_ch05

label vn5_ch04_a:
    # ROUND3 vn5_ch04_a
    $ flag_ch04_A_read_full = True
    "科斯塔斯把皮子侧过来，就着灯把末行小字一行一行读完，连批注的墨点也数了。"
    "他提笔在签押位落名，名与条目对齐，指腹压过纸角确认没漏行。"
    "末行那道约束他逐字核过，落笔前又对着灯念了一遍。"
    "尼基塔斯在旁看着，金眼停在他握笔的爪上，没催。"
    "灯油续过一勺，他把簿子合上又翻开，复核末行才正式签押。"
    "配给簿摊回柜面，页脚第三十七个墨点旁边，他补了一道细痕。"
    jump vn5_ch05
label vn5_ch04_b:
    # ROUND3 vn5_ch04_b
    $ flag_ch04_B_skip_small = True
    "科斯塔斯目光从末行小字上滑过去，直接落到具签的位置，落笔很快。"
    "那行约束他没读全，只记得页脚排到第三十七个墨点。"
    "他在签押位落名，没回头复核末行，纸角压得潦草。"
    "尼基塔斯瞥了一眼他跳过的那一行，尾尖在案腿上收了一下。"
    "灯芯结了花，火苗矮下去，他没剪，只把簿子往柜面推了推。"
    "那道约束他跳过没读，签完也对不上字。"
    jump vn5_ch05
label vn5_ch04_c:
    $ flag_ch04_C_note_first = True
    $ flag_ch04_A_全文读毕再签 = True
    $ flag_ch04_B_跳过末行小字 = True
    $ flag_ch04_C_在第一条旁加注 = True
    jump vn5_ch05

# ---------- Ch05 ----------
label vn5_ch05:
    $ fv_bgm("day")
    scene bg vn5_003
    # ROUND3 next-vn5_ch05
    if flag_ch04_A_read_full:
        "案头配给簿末行有他复核过的细痕，科斯塔斯开口前先把那行扫了一遍。"
    elif flag_ch04_B_skip_small:
        "配给簿末行仍是空的，那行写了什么他想不起来，眼里只剩第三十七个墨点。"
    # CG: cg_vn5_ch05_01
    $ fv_focus("syros", "neutral")
    "配给簿摊在柜面上，页脚的墨点排到第三十七个。"
    call vn5_cg_mount_cg05  # CG 挂载: cg05
    "科斯塔斯按下最后一个墨点，把契约匣往怀里挪了半寸。"
    fv_spk_001 "西墙油还够两夜。"
    syros "两夜，接得上。"
    fv_spk_001 "箭册呢。"
    $ fv_focus("syros", "serious")
    syros "三百二十七支，按垛口分好了。"
    "Argos翻到名册末页，指腹在页脚按了一下，没按出墨。"
    fv_spk_001 "一百四十一号，昨夜没了。"
    "科斯塔斯抿了下嘴，才接话。"
    $ fv_focus("syros", "confident")
    syros "我记下了，粮份今晚销。"
    $ fv_focus("pyros", "neutral")
    "柜面的灯芯矮下去一截，门缝先进来一股气味，凉的，带旧铜味。"
    "尼基塔斯赤足踏过门槛，长尾在门槛上拖了一下。"
    "他先凑近空气闻了闻，才看那本摊开的配给簿。"
    pyros "第七册，最容易被造假的那本。"
    "爪尖从袍袖里探出，停在簿页上方，没落下去。"
    $ fv_focus("pyros", "serious")
    pyros "科斯塔斯，你昨夜没睡。"
    $ fv_focus("syros", "neutral")
    syros "我算过，睡不睡不影响数目。"
    $ fv_focus("pyros", "confident")
    pyros "影响字。你的字在抖。"
    $ fv_focus("pyros", "neutral")
    "Argos把名册合上，刀柄转向虎口朝下。"
    fv_spk_001 "账没核完，龙别碰簿子。"
    pyros "我在看，不是碰。"
    "尼基塔斯收回爪，竖瞳扫过柜角那只旧木勺。"
    "他俯身，鼻端凑到勺柄上闻了一下。"
    pyros "粟米，掺了三成麸。两个月前你炖的汤还用整米。"
    $ fv_focus("syros", "neutral")
    syros "配给改了。"
    $ fv_focus("pyros", "neutral")
    pyros "改了三成。这座城在吃自己的余粮。"
    "科斯塔斯把契约匣抱得更紧，指节压在匣盖的锁扣上。"
    $ fv_focus("syros", "neutral")
    syros "账接得上接得上，不用你评。"
    $ fv_focus("pyros", "neutral")
    pyros "接得上，吃到第四十日。"
    "灯芯爆了个小花，Argos先看了一眼门外的旗，再看回柜面。"
    fv_spk_001 "第四十日之后呢。"
    pyros "之后是你们的事。"
    "尼基塔斯直起身，长尾绕过柜腿，尾尖点在地上。"
    pyros "不过，科斯塔斯，你怀里那只匣子，契约上还剩一愿。"
    "科斯塔斯的爪指在锁扣上停住，左耳缺口的边缘压低下去。"
    $ fv_focus("syros", "neutral")
    syros "我记着数。"
    $ fv_focus("pyros", "neutral")
    pyros "记着数就好。"
    "Argos跨前半步，披风扫过柜角，把那只木勺碰歪了。"
    "科斯塔斯的手先一步抢过去，把勺子捞回怀里，和契约匣并排压住。"
    fv_spk_001 "剩下的愿，不许用在城外。"
    pyros "将军，愿是记在他的账上的。"
    fv_spk_001 "人记在册上。"
    "尼基塔斯笑了，眼角动了一下，没有露齿。"
    pyros "那这本账，今晚正好对齐。"
    "科斯塔斯呵了口气，抹了抹匣盖上的铜锁，又看了一遍。"
    $ fv_focus("syros", "neutral")
    syros "尼基塔斯。"
    $ fv_focus("pyros", "neutral")
    pyros "说。"
    $ fv_focus("syros", "neutral")
    syros "我要把剩下的愿用掉。"
    "柜面的灯芯又矮了一截，三个影子在墙上叠到一起。"
    "尼基塔斯的长尾从柜腿上收回来，尾尖朝门的方向摆了一下。"
    $ fv_focus("pyros", "neutral")
    pyros "讲条件吧。"
    "科斯塔斯把契约匣平放到柜面上，锁扣朝外，手却没离开匣盖。"
    $ fv_focus("syros", "neutral")
    syros "围城的兵，退。"
    $ fv_focus("pyros", "neutral")
    "Argos的手按在刀柄上，虎口朝下，没有拔。"
    fv_spk_001 "算吏。"
    $ fv_focus("syros", "neutral")
    syros "我算过，第四十日之前，这是唯一接得上的数。"
    "尼基塔斯俯下身，鼻端几乎贴到匣盖的铜锁。"
    $ fv_focus("pyros", "neutral")
    pyros "一个愿，换一座城。你这买卖做得太便宜了。"
    $ fv_focus("syros", "neutral")
    syros "我不做买卖，我销账。"
    "门外壕沿那边传来换哨的木牌声，一下，又一下。"
    $ fv_focus("pyros", "neutral")
    pyros "可以。"
    "科斯塔斯的手指松开匣盖，又收回来，压住匣角。"
    $ fv_focus("syros", "neutral")
    syros "先说完条件。"
    $ fv_focus("pyros", "neutral")
    pyros "退兵不退债。围解之日，你的账重新起一页。"
    fv_spk_001 "起在哪一页。"
    pyros "记在他的名字底下，和他这一族的三代底下。"
    "Argos回头看科斯塔斯，看的顺序没变，先旗，再垛口，最后是人。"
    $ fv_focus("syros", "neutral")
    syros "三代。"
    $ fv_focus("pyros", "neutral")
    pyros "账目式记全，一个不漏。"
    "科斯塔斯在配给簿页脚又按了一个墨点，按得很慢。"
    $ fv_focus("syros", "neutral")
    syros "我按。"
    "Argos把添油木牌搁在柜面上，牌面朝上。"
    fv_spk_001 "油还够两夜。退兵要在两夜之内开始。"
    $ fv_focus("pyros", "neutral")
    pyros "今夜。"
    $ fv_focus("pyros", "serious")
    "夜风从后院卷进来，吹得堆在墙根的干草斜倒了一片。"
    "尼基塔斯站在草垛旁，先抬鼻端闻了闻风，才开口。"
    $ fv_focus("pyros", "neutral")
    pyros "北风，三更转紧，油泼下去会自己跑。"
    $ fv_focus("syros", "neutral")
    syros "跑向哪里。"
    $ fv_focus("pyros", "neutral")
    pyros "向他们的营帐，向他们的粮车。"
    $ fv_focus("syros", "serious")
    "契约匣抱到胸前，指节压在匣盖的铜扣上。"
    $ fv_focus("syros", "neutral")
    syros "只退兵，还是连粮一起烧。"
    $ fv_focus("pyros", "neutral")
    pyros "你说呢，科斯塔斯。"
    $ fv_focus("syros", "neutral")
    syros "粮烧了，城里冬天接不上。"
    syros "我算过，存粮七折发，也只够到开春。"
    $ fv_focus("pyros", "neutral")
    pyros "那就要城。"
    "科斯塔斯的尾巴垂着，尾尖白毛扫过地面，停了一下。"
    $ fv_focus("syros", "neutral")
    syros "城不在我手里。"
    $ fv_focus("pyros", "neutral")
    pyros "那粮就留在营里，兵退了，账另议。"
    "科斯塔斯抿了下嘴，才敢出声。"
    $ fv_focus("syros", "neutral")
    syros "你压着火，是想让他们自己把城端上来。"
    $ fv_focus("pyros", "neutral")
    pyros "我只是在等一锅肉自己烂。"
    "尼基塔斯伸出爪，从袍袖里拨出一支火折，晃了晃没点。"
    pyros "泼油的手是你的城丁，火折在我手里。"
    pyros "火线停在壕沟外一丈，多一寸都不许过。"
    $ fv_focus("syros", "neutral")
    syros "谁来量这一丈。"
    $ fv_focus("pyros", "neutral")
    pyros "我量。"
    "科斯塔斯在配给簿页脚按了一个墨点，按完把簿子塞回匣里。"
    $ fv_focus("syros", "neutral")
    syros "我派人上墙传话。"
    $ fv_focus("pyros", "neutral")
    pyros "传得快些，风不等人。"
    "尼基塔斯把火折收进袖中，尾在地上一寸一寸拖过草屑。"
    "Argos在城头，先看旗，旗杆上的布条绷向东北。"
    "他再看垛口，最后看人，老卒们伏在垛后，油罐排成一列。"
    fv_spk_001 "番号甲七，油罐递上来。"
    "老卒把油罐举过垛口，木牌在Argos掌心里转了半圈。"
    "牌面被手汗浸出一块深色，他攥紧，没换手。"
    fv_spk_001 "火线贴壕沿，谁的手抖，我接他的罐。"
    "城下壕沟外一丈，草堆被人拖成一条线，油味顺着风爬上墙。"
    "Argos 攥着添油木牌，牌角硌进掌垫，汗浸出来。"
    "黑影在草线尽头蹲下去，袖口里滑出一点金红。"
    "尼基塔斯肩线一沉，踹翻最靠前那座粮垛，袋口裂开，干柴滚出一片。"
    "Argos 从侧后压上去，断剑砸向同行的门板，木屑溅进暗里。"
    "科斯塔斯举着火把，压着手臂，不往那两座刮来的粮垛方向去。"
    "火折亮了半息，草线从最西头烧起来。"
    "火贴着地面跑，不跳，不散，压着那一条线走。"
    "火停在壕沟外一丈：营帐这边烧穿了，粮车那头没过线。"
    "Argos探身看，左边犬牙的缺口漏了风，话音带哨。"
    fv_spk_001 "半座营。"
    "火光照上城头，木牌上的汗渍被烤出一圈白边。"
    "Argos把木牌递给身旁老卒，掌心朝下摊开晾了晾。"
    fv_spk_001 "油收回垛后，两夜之内，看他们往哪边退。"
    "名册从怀里抽出来，他在页脚按了个墨点，按完合上。"
    "城下火线那一丈黑地，隔着壕沟，横在烧塌的营帐和立着的粮车中间。"
    $ fv_focus("syros", "serious")
    "科斯塔斯从墙梯下来，契约匣抱在胸前，匣角磕在垛口上响了一声。"
    $ fv_focus("syros", "neutral")
    syros "没过粮车。"
    "他站在火线映亮的那段墙根，先把匣子翻开，抽出最上面那册。"
    "页脚的墨点对着夜风，他的爪指在纸上按了按，才收进怀里。"
    "Argos拢了拢披风，红布吸了烟味，坠在左肩焊疤那侧。"
    fv_spk_001 "油见了底。"
    syros "账上还剩三桶。"
    fv_spk_001 "三桶烧不出那一丈。"
    "科斯塔斯抿了下嘴，才出声。"
    syros "我算过，两夜，接得上。"
    fv_spk_001 "接不上就去搬。"
    "远处营帐的余烬塌下去，火光矮了半截。"
    $ fv_focus("pyros", "neutral")
    "黑金袍角从梯口上来，赤足踩在石阶上没有声音。"
    "尼基塔斯先停住，鼻端朝风里嗅了嗅，才走近垛口。"
    pyros "烧过的营地，闻着是一锅收不住火的糖味。"
    "他的金眼竖瞳映着残火，慢慢扫过那丈黑地。"
    pyros "他们没退。"
    fv_spk_001 "你怎么看出来的。"
    pyros "粮车立得太整齐，烧掉的偏偏是空帐。"
    "Argos的刀柄转了半圈，虎口朝下握住。"
    fv_spk_001 "空帐也烧，是烧给我们看的。"
    pyros "是烧给城里的某人看的。"
    "科斯塔斯把匣子抱得更紧，指节压在匣盖的铜扣上。"
    $ fv_focus("syros", "neutral")
    syros "城里谁。"
    $ fv_focus("pyros", "neutral")
    pyros "账上最怕火的那一笔。"
    "风从壕沟那头过来，带着焦木和没烧透的草料味。"
    "科斯塔斯低头呵了口气，抹了抹匣面的铜扣，又看了一眼。"
    $ fv_focus("syros", "neutral")
    syros "配给簿我收在账房，箭册在城楼。"
    fv_spk_001 "今晚都搬到一处。"
    syros "搬到哪儿。"
    fv_spk_001 "搬到我能看着的地方。"
    "尼基塔斯的爪收进袍袖，尾巴在石面上拖过一段，停住。"
    $ fv_focus("pyros", "neutral")
    pyros "别都搬，留一本在原处。"
    $ fv_focus("syros", "neutral")
    syros "哪一本。"
    $ fv_focus("pyros", "neutral")
    pyros "最容易造假的。"
    "科斯塔斯翻册子的爪停了，先抬头看他，再看Argos。"
    $ fv_focus("syros", "neutral")
    syros "私册不能动。"
    $ fv_focus("pyros", "neutral")
    pyros "所以留它。"
    "火线那一丈黑地起了点火星，又被夜风压下去。"
    "Argos朝垛后抬手，老卒把添油木牌收了。"
    fv_spk_001 "私册谁写的。"
    $ fv_focus("syros", "neutral")
    syros "我。"
    fv_spk_001 "我看过，数目干净。"
    $ fv_focus("pyros", "neutral")
    pyros "干净才值得烧。"
    "科斯塔斯的尾尖在腿后扫了一下，又停住。"
    $ fv_focus("syros", "neutral")
    syros "真烧了，城仓对不上。"
    $ fv_focus("pyros", "neutral")
    pyros "对不上才有人开口。"
    "Argos的名册抽出来，翻到页脚有墨点那一页，没有再按新的。"
    fv_spk_001 "两夜之内。"
    $ fv_focus("syros", "neutral")
    syros "两夜之内我把数目誊一份。"
    $ fv_focus("pyros", "neutral")
    pyros "誊本留在原处，正本贴身。"
    "科斯塔斯先把最厚那册抽出来，按在胸前，其余的码回匣里。"
    $ fv_focus("syros", "neutral")
    syros "页脚墨点我按过五十七处。"
    "尼基塔斯凑近，鼻端在他抱着的册脊上停了一瞬。"
    $ fv_focus("pyros", "neutral")
    pyros "墨是新的，纸是旧的，做得不错。"
    $ fv_focus("syros", "neutral")
    syros "我没有做假。"
    $ fv_focus("pyros", "neutral")
    pyros "我夸的是你誊本的功夫。"
    "火光又矮了一截，照见垛口内侧摆着的半桶底油。"
    "Argos攥了一下木牌的边，木牌上汗渍的白边裂开一道。"
    fv_spk_001 "留一本，搬两本，其余的明早再议。"
    $ fv_focus("syros", "neutral")
    syros "私册我抱走。"
    $ fv_focus("pyros", "neutral")
    pyros "抱走可以，今夜别离手。"
    "科斯塔斯点头，把匣盖合上，铜扣压进扣眼里发出一声轻响。"
    "余烬那边最后一块帐布塌进壕沟，火星溅了一线，随即黑了。"
    "名册合上，Argos把它塞回怀里，刀柄虎口朝上，搭在披风下面。"
    fv_spk_001 "回去搬。"
    "科斯塔斯转身，契约匣贴在胸前，先走下梯口。"
    "尼基塔斯留在垛口边，竖瞳盯着那丈黑地，尾梢在地上敲了一下，又一下。"
    $ fv_focus("syros", "neutral")
    "下城的石阶湿滑，科斯塔斯一手扶墙，一手把契约匣抵在肋下。"
    "尼基塔斯跟在半步之后，爪尖收进袍袖，落地没有声音。"
    syros "账房在粮仓西侧，走夹道快些。"
    $ fv_focus("pyros", "neutral")
    pyros "夹道里有三个死角，我先进。"
    "夹道尽头点着一盏油灯，灯芯烧短了，火苗贴着灯碗打转。"
    "科斯塔斯推门，门轴响了一声，他停住，回头听了两息，才把门推开半扇。"
    $ fv_focus("syros", "serious")
    "账房里摞着六只木箱，箱盖都压着青砖。"
    "他先掀最靠门的那只，抽出最上面一册，翻到中间一页。"
    $ fv_focus("syros", "neutral")
    syros "配给簿从第九年十月起，页脚我都按了墨点。"
    "尼基塔斯凑近，鼻端几乎碰到纸面，停在一页的边角。"
    $ fv_focus("pyros", "neutral")
    pyros "这一页的纸色比前页浅，换过纸。"
    $ fv_focus("syros", "neutral")
    syros "换过。围城第二个月，前半册被水泡了，我重抄的。"
    $ fv_focus("pyros", "neutral")
    pyros "重抄的册子最容易夹私账，我要一页一页对。"
    "科斯塔斯抿了下嘴，随即把册子按回箱里。"
    $ fv_focus("syros", "neutral")
    syros "对。今晚搬完，你随便对。"
    "他把三册账捆进一块旧帐布，布角打结，又把私册单独塞进怀里。"
    "契约匣抱回胸前，比来时抱得更紧，铜扣硌进袍子。"
    "城头方向传来一声号角，短，两息就断。"
    "Argos推门进来，红披风下摆吸了露水，坠在腿侧。"
    fv_spk_001 "壕沿摸黑没有敌情，添油班在第七垛口等着。"
    syros "搬两本，剩下的明早装车。"
    fv_spk_001 "车轴昨夜换过，走西巷，别过旧仓外柜。"
    "尼基塔斯提起捆好的帐布包，掂了一下。"
    $ fv_focus("pyros", "neutral")
    pyros "两册加一张箭册，三十斤不到，我提。"
    "科斯塔斯的手抬到一半，停在包带旁边。"
    $ fv_focus("syros", "neutral")
    syros "箭册是Argos的，账册我抱。"
    $ fv_focus("pyros", "neutral")
    pyros "好，我提箭册。"
    "三人出账房，科斯塔斯锁门，钥匙转两圈，又拽了一下门环。"
    "西巷堆着拆下来的旧垛木，靠墙立成一排，木料上的焦痕没有刨平。"
    "Argos走在最前，每过十步回一次头，视线先扫巷口，再落到科斯塔斯怀里的匣上。"
    fv_spk_001 "第七垛口的油只剩半桶底。"
    $ fv_focus("syros", "neutral")
    syros "半桶底接不上，我今天算过，添油班只能撑到子时三刻。"
    fv_spk_001 "子时三刻之前，火线不许贴壕沿。"
    "科斯塔斯在青石上绊了一下，怀里的匣没松，人先站稳，才继续走。"
    "巷口能看见西墙的轮廓，墙头一点火光，比先前又矮了。"
    "旗杆立在火光左侧，杆顶垂着狐国那面灰底旗。"
    "风从壕沟方向过来，旗面鼓起一角，又落下去。"
    syros "旗还立着。"
    fv_spk_001 "杆子换过三根。"
    syros "换三根，旗没倒过。"
    "Argos拢了一下披风，没接话，抬手指了指墙根的梯口。"
    "尼基塔斯提着箭册，仰头看了一会儿旗杆的旧绳结。"
    $ fv_focus("pyros", "neutral")
    pyros "绳结打的年纪比这场围城老，像仓底压了九年的陈粮。"
    $ fv_focus("syros", "neutral")
    syros "打结的是前任司旗，走的那年我还在仓里数麻袋。"
    $ fv_focus("pyros", "neutral")
    pyros "数麻袋的人现在守着配给簿。"
    $ fv_focus("syros", "neutral")
    syros "簿在人在。"
    "梯口到垛口之间铺着新垫的木板，板缝里塞着碎麻。"
    "Argos先上，回头看了一眼，等科斯塔斯的爪踩稳第二块板，才转身。"
    "垛口内侧，添油班的老卒靠着墙坐成一排，添油木牌传到Argos手里。"
    "他攥了一下木牌，木牌上的白边又裂开一线。"
    fv_spk_001 "火线压回第三垛口，油省一半，天亮前不许再降。"
    "老卒应了一声，起身去传令，脚步声顺着墙道往西去。"
    "科斯塔斯把契约匣放在垛口内侧的石台上，掀开盖，取出第二册。"
    "尼基塔斯把箭册递还给Argos，随后低头看那册摊开的账页。"
    $ fv_focus("pyros", "neutral")
    pyros "九月那一页，米减了三十石，账面记损耗。"
    $ fv_focus("syros", "neutral")
    syros "损耗记的是围城第一夜的火，烧了西仓两个囤。"
    $ fv_focus("pyros", "neutral")
    pyros "火我闻过灰，两个囤的量对得上。"
    "科斯塔斯核完数目，在页脚按下一个墨点，指腹在墨点上停了停。"
    "旗杆顶上，风又把旗面鼓起一角，这一次鼓得久，灰布绷出猎猎的响。"
    "Argos抬头看了一眼，先把旗看完，再看垛口，最后看向石台上的账册。"
    fv_spk_001 "算吏，账对完一本，报我一声。"
    $ fv_focus("syros", "neutral")
    syros "对完一本，墨点按给你看。"
    "油灯的火苗稳住了，照见账页页脚三个墨点，一列排开。"
    "科斯塔斯把私册从怀里抽出来一角，又按了回去。"
    "尼基塔斯翻到下一页，爪尖压住纸边，没有出声。"
    "墙道西头传来添油班倒油的声音，一下，又一下，数得出节奏。"
    "Argos把添油木牌塞进腰侧，刀柄虎口朝下，站回垛口。"
    fv_spk_001 "我念番号，你核数。"
    syros "念。"
    "名册翻开，Argos从第一号念起，断牙漏风，灰字带着哨音。"
    "科斯塔斯应一个数，按一个墨点，页脚的墨点排到第四个。"
    "垛口外的风把火线压低了一截，壕沿的黑烟斜着往西飘。"
    fv_spk_001 "三十七号。"
    syros "在册，西墙第二班，箭册对得上。"
    "科斯塔斯的爪指在页脚按下一个墨点，墨还没干，他吹了一下。"
    fv_spk_001 "三十八号。"
    syros "三十八号，上旬折了，名册接不上。"
    "Argos停下，看了一眼旗，再看垛口，最后看科斯塔斯。"
    fv_spk_001 "折了几时。"
    syros "围城第七日，配给簿上有销账记录。"
    "Argos 把名册往前翻两页，指腹压住那行空缺。"
    fv_spk_001 "接得上接不上。"
    syros "接得上，我从候补册里补过一号，三十八号后头挂着乙字补员。"
    "Argos翻过去，找到那一行，断牙咬了一下，灰字漏出哨音。"
    fv_spk_001 "乙字补员，人在哪。"
    syros "西墙第三班，今夜添油班抽了他半个时辰。"
    "墙道西头倒油的声音停了，添油班换了人，节奏乱了两下才匀回来。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯一直没有出声，长尾在墙砖上拖过，鳞片刮出很轻的一声响。"
    "黑鳞旧裂纹沿肩胛压下来，他腕上契约环贴着皮肉，环内刻着第一愿。"
    "他把名册从Argos手里接过去，先翻的不是头一页，是页脚带补员批注的那几张。"
    pyros "造假的册子，最肯下功夫的地方，总在补员。"
    "Argos的手停在刀柄上，虎口朝下，没有握紧。"
    fv_spk_001 "名册是我掌的。"
    pyros "我知道，所以我在看你按的墨点。"
    "名册页脚的墨点一个个排过去，到乙字补员那行，墨点比别处的略大。"
    "尼基塔斯凑近鼻端，闻了闻那一页的纸边，又放下了。"
    pyros "墨是新研的，纸没动过，这一笔干净。"
    "他把契约匣往胸前拢了拢，抿了下嘴，才开口。"
    $ fv_focus("syros", "neutral")
    syros "补员那一号是我补的，墨点也是我按的，我算过，数目接得上。"
    $ fv_focus("pyros", "neutral")
    pyros "接得上，和该不该补，是两本账。"
    "火线在壕沿矮下去，Argos攥出添油木牌，塞回腰侧。"
    fv_spk_001 "折了一号，墙上的位置不能空。"
    pyros "这话是说给我听的，还是说给你自己听的。"
    "Argos没有答，拢了一下披风，披风上吸的水汽还没干，压在肩上。"
    fv_spk_001 "四十一号。"
    "科斯塔斯应了一个数，这一声比前几声短。"
    "尼基塔斯把名册递回去，爪收进袍袖，竖瞳在灯火里缩了一线。"
    pyros "接着念，我在听数。"
    "Argos从四十二号念下去，断牙漏风，一个号一个号压过墙外的风。"
    "科斯塔斯应数，按墨点，页脚的墨点排到第七个，第八个按下去的时候手停了一下。"
    $ fv_focus("syros", "neutral")
    syros "四十九号，我算过两次，两次差一支箭。"
    fv_spk_001 "差在哪。"
    syros "箭册记发了一束十二支，领用簿只落了十一支的手印。"
    "Argos看旗，看垛口，最后看人，这一遍看得比先前慢。"
    fv_spk_001 "领用簿谁掌。"
    syros "西墙第二班班长，四十一号，刚念过。"
    "墙道西头的倒油声又停了，这次停得久，添油班在换桶。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯先闻了闻风里过来的油烟味，才慢慢开口。"
    pyros "一支箭，账上掉了一粒盐，不大，可是咸。"
    "科斯塔斯核完四十九号，没有按墨点，那一页页脚空着。"
    "Argos把名册合到那一页，压上一块垛口的碎砖。"
    fv_spk_001 "念完再回来，五十号起。"
    "科斯塔斯应了一声，翻页的手指在纸边多停了一息。"
    "壕沿的火线重新爬高，照见名册摊开的那页，空着的页脚正对着灯火。"
    fv_spk_001 "五十号。"
    $ fv_focus("syros", "neutral")
    syros "在册，今夜告假，假条在配给簿附页。"
    fv_spk_001 "告假，几时递的。"
    syros "昨夜掌灯以后，假条上按过他的手印。"
    "Argos没有再问，刀柄转了半圈，虎口朝上，又转了回去。"
    fv_spk_001 "五十一号，接着念。"
    "墙道西头换桶的动静结束了，倒油声重新起来，一下，又一下。"
    "科斯塔斯应数，按墨点，第八个墨点落在五十一号页脚，比别处的都重。"
    # 回读：ch02 报数口径在此影响龙对他的态度（如实报数 / 报喜藏忧两路径可见不同一句）
    if flag_trust_dragon:
        "尼基塔斯在旁听着，尾尖在砖上点了一下，没再追问数目。"
    elif flag_hide_truth:
        "尼基塔斯的金眼在他脸上停了一息，没挪开。"
    if wire_auto:
        jump vn5_ch05_a
    else:
        menu:
            "只退兵，粮一石不动":
                jump vn5_ch05_a
            "烧账册空契木牌，粮袋抢回城":
                jump vn5_ch05_b
            "让龙决断，我报全名认账":
                jump vn5_ch05_c
    jump vn5_ch06

label vn5_ch05_a:
    jump vn5_ch06

label vn5_ch05_b:
    jump vn5_ch06

label vn5_ch05_c:
    jump vn5_ch06

# ---------- Ch06 ----------
label vn5_ch06:
    $ fv_bgm("memory")
    scene bg vn5_110
    # CG: cg_vn5_ch06_01
    $ fv_focus("syros", "neutral")
    "故纸房的窗纸破了一角，晨光斜切进来，落在配给簿的页脚上。"
    call vn5_cg_mount_cg06  # CG 挂载: cg06
    "科斯塔斯把契约匣抱在胸前，另一只手蘸墨，核完最后一栏。"
    "他在页脚按下一个墨点，指腹压平，才把笔搁回笔山。"
    "仓里的粟米够吃，箭册翻到底，数目接得上。"
    "他呵了一口气，从匣底摸出那面铜镜，用袖口抹了抹镜面。"
    "镜里先映出他自己，眼下反噬纹比昨日深了半分，左耳烧缺的地方抵着镜缘。"
    "他把镜子斜过来，让窗光落在镜面上。"
    "镜角刻着一圈旧阵纹，是他旧人莱奥斯留下的，刀口已经磨浅了。"
    "他顺着阵纹的刀痕一道一道数过去，到第九道，手指停住。"
    "本该数到十一刀。"
    "他又数了一遍，还是九。"
    "阵纹没变，是他记的刀数错了，还是镜面磨掉了一层。"
    "他凑近，鼻尖几乎贴上铜面，铜腥味混着故纸房的霉味涌上来。"
    "镜里那张脸在光里晃，他忽然想不起另一张脸的眉眼。"
    "莱奥斯的脸。"
    "他说话时先笑，笑完才出声；这个习惯，还有他掌垫的温度，都还在手上。"
    "可眉眼是空的。"
    "他把镜子翻过去，扣在膝上，抱匣的手臂收紧了一分。"
    "门外传来脚步，不急，尾音拖着地。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯站在门框里，先闻了闻空气，金眼扫过桌上摊开的册子。"
    "他指尖还留着召窖捻过的阵灰，灰粉蹭过袍角。"
    pyros "故纸房的味道，是搁了九年的腌肉，起了一层白霜。"
    "科斯塔斯把铜镜塞进匣底，合盖，扣闩，动作比平日快了半拍。"
    $ fv_focus("syros", "neutral")
    syros "账还没请你过目。"
    $ fv_focus("pyros", "serious")
    pyros "不急。"
    "尼基塔斯踱进来，爪尖搭上桌沿，先翻的不是配给簿，是最底下那本边角卷起的私册。"
    $ fv_focus("pyros", "confident")
    pyros "这一本，倒比官账干净。"
    $ fv_focus("syros", "serious")
    syros "那是草稿。"
    $ fv_focus("pyros", "neutral")
    pyros "草稿最诚实。"
    "爪尖停在某一页，没有往下翻，只是隔着纸按了按。"
    pyros "你方才在照镜子。"
    "科斯塔斯把匣子又抱紧了些，抿了下嘴，才开口。"
    $ fv_focus("syros", "neutral")
    syros "核阵纹。"
    $ fv_focus("pyros", "neutral")
    pyros "核出多少刀。"
    $ fv_focus("syros", "neutral")
    syros "九刀。"
    "屋里静了一瞬，窗纸破角处的光往桌面上又挪了一指宽。"
    $ fv_focus("pyros", "neutral")
    pyros "原来应是十一。"
    $ fv_focus("syros", "neutral")
    syros "我记岔了。"
    $ fv_focus("pyros", "neutral")
    pyros "镜子不会记岔。"
    "尼基塔斯收回爪，退后半步，尾尖在地板上扫了一道。"
    "他抬臂把袍袖往上撸了半寸，上臂一道旧伤，鳞片翻起又长合，鳞色比周围暗一层，早已长合，不渗血。"
    pyros "我算过，被召者拿走的东西，第一样总是脸。"
    "科斯塔斯没有接话，伸手把私册从桌底抽回来，压进契约匣最下层。"
    "墨点还留在配给簿页脚，干透了，边缘翘起。"
    "他用手掌把它按平。"
    $ fv_focus("syros", "neutral")
    "私册压进匣底之后，屋里只剩灶间的味道从门缝里渗进来。"
    "科斯塔斯起身，把契约匣先放上桌角，才走向后屋的小灶。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯没有跟进来，长尾收拢在门框外，鳞片蹭着门板，响了一下。"
    "科斯塔斯往锅里添水，米先下，骨头后来。"
    "汤是他做惯的，先熬骨头，再下米，米要后放，汤才清。"
    "火太大，他数刀刻阵的习惯挪到了添柴上，数到第九根，锅底已经结了一层焦。"
    "他把整锅倒掉，用爪垫试了试锅壁的温度，重新洗锅。"
    $ fv_focus("syros", "neutral")
    syros "第二遍，水多一成，火小一成。"
    "骨头下锅，油星浮上来，他的左耳缺角抽了一下。"
    "门框外的呼吸声很轻，但爪没有收走的意思。"
    "汤面刚滚，他转身去够盐，就这一转身的工夫，锅底又糊了。"
    $ fv_focus("syros", "sad")
    syros "……结清不了，重来。"
    "他刮锅，刮到手腕发酸，指缝里全是焦味。"
    "第二遍倒出去的时候，他看了一眼门框。"
    $ fv_focus("syros", "neutral")
    syros "不看你，看锅。"
    "尼基塔斯立在原地，金瞳缩着，鼻端朝锅的方向偏了半寸。"
    $ fv_focus("pyros", "neutral")
    pyros "糊了两次的汤，像要破产的账，越急越亏。"
    "科斯塔斯没接话，第三遍点火，柴只添了三根。"
    "这回他不数柴，只盯着水面，米后放，勺贴着锅壁慢慢推。"
    "旧木勺是他从私匣里拿出来的，柄上有磨出来的凹槽。"
    "汤清了，米粒沉底，骨头的油花浮成细圈。"
    "他从柜里取碗，取了一只，停了停，又取了一只。"
    "两只碗并排摆上桌，一只在原位，一只对着门口的空位。"
    "他把勺放进自己那只，另一只的位子上只摆了筷。"
    "尼基塔斯还是没收手，爪尖在袍袖里，尾尖垂在门槛外。"
    "科斯塔斯吹了吹汤，先喝了半口，烫得他吻部缩了一下。"
    $ fv_focus("syros", "neutral")
    syros "咸淡我算不准，你闻得出。"
    $ fv_focus("pyros", "neutral")
    pyros "我不喝死人的方子熬出来的东西。"
    $ fv_focus("syros", "neutral")
    syros "方子是他的，锅是我的。"
    "他说完又低头喝了一口，勺被自己攥得很紧。"
    "门口那只碗冒着热气，热气飘到门框，尼基塔斯的竖瞳慢慢转开。"
    "他没进屋，也没走，黑金袍角压在门槛上，压出一条直线。"
    "科斯塔斯把契约匣从桌角挪到自己手边，喝汤的间隙按了一下匣盖。"
    syros "这碗的账，先记在你名下。"
    "灶膛里最后一块柴塌下去，火星溅在灰里，灭了。"
    "他放下勺，在汤锅下的灰堆边上，用指头划了一道横，算是今日第三遍的记号。"
    $ fv_focus("syros", "neutral")
    "灰堆上那道横还没干透，他靠在灶边坐了很久。"
    "锅底剩的汤凉出一层膜，他把锅端起来，倒进泔水桶，动作放得很慢。"
    "洗锅的时候水凉，他没去灶上引火，就用凉水冲，冲一遍，再冲一遍。"
    "铜勺的柄上有一道旧凹痕，是他的牙咬出来的，他用拇指按着那道痕，按到指节发白。"
    "他把勺放进木匣，匣盖合上，又打开，又合上。"
    "第三遍的时候他的手停在盖沿上，没再动。"
    "屋外黑水陂的水声隔着墙传进来，一下一下，跟数拍子一样。"
    "他数到二十七，喉咙里先漏出一声很轻的气音。"
    "然后他笑了，笑得很短，肩膀抖了两下。"
    "笑完他才敢出声，声音压在喉咙底，压得很低。"
    "他蹲下去，背抵着灶台，契约匣抱在胸前，抱得比平日紧。"
    "眼眶热得发涨，他用袖子按了按眼角，按了，又热上来。"
    $ fv_focus("syros", "serious")
    "压到后半夜，他抬手去抹眼角，指腹碰到眼下一点粗糙。"
    "他停住，把指头挪开，凑到灶膛仅剩的一点暗红光前看。"
    "看不清，他呵了口气，用袖口抹了那块皮肤，再看。"
    "眼下三指的地方有一道细纹，灰黑色，墨线嵌在皮里。"
    "纹路边缘干得发暗，是搁了一夜的旧墨点，颜色比刚落时沉。"
    "他伸指甲去刮，刮不动，皮肤是活的，纹是死的。"
    "他用凉水泼脸，泼了三把，纹还在。"
    "他从袖袋里摸出半面碎镜，就着灶光斜过来看。"
    "纹从眼角往颧骨走了半寸，末端分了个小杈。"
    "他认得这笔账，账上写的是，契约亏损，自债主处折算。"
    $ fv_focus("syros", "neutral")
    syros "第一笔，今日结。"
    "他说得很平，说完又蹲回去，把脸埋进膝盖。"
    "契约匣硌在胸口，他没松手。"
    "水缸沿上结了一层薄冰碴，他敲了敲，没敲开，也不再敲。"
    "气音停过一次，又起一次，第二次比第一次短。"
    "第三次只剩压在喉咙底的呼吸，一下，一下，跟外头的水声对上了。"
    "他把匣盖掀开一条缝，里面旧木勺的柄露出来。"
    "他用鼻端碰了碰木柄，木头上有陈年的油脂味，没散。"
    syros "接得上。"
    "他说完这句，把自己从地上撑起来，膝盖响了一声。"
    "他去碗架上拿了干布，把泔水桶边上溅的水渍擦掉。"
    "擦完水渍，又把碗架上的三只碗重新码了一遍，缺口的那只挪到最里。"
    $ fv_focus("syros", "neutral")
    "灶灰上那道横旁边，他添了一个点。"
    "点完他退开半步，看了看，又在点旁边划了第二道横。"
    "他从柜子里翻出私册，册页翻到空角，蘸了点锅底的黑灰当墨。"
    "他写下今日的日期，写下纹的位置，眼角下三指，走半寸，分杈。"
    "页脚他按了一个墨点，按得很实。"
    "合上册子，他把册子塞回柜底最深处，柜门关上，又拉开，确认了一遍，再关。"
    "窗纸发灰了，天要亮没亮。"
    "他坐在灶前的矮凳上，匣抱在怀里，眼皮沉下去，又抬起来。"
    "他抬手碰了碰眼下那道纹，指腹停在上头，没刮，也没按。"
    "灶膛里他重新架了两根细柴，引着了，火苗矮矮地立着。"
    "他把铜勺从匣里取出来，摆在灶台最顺手的位置。"
    "摆好，他看着勺柄上那道旧凹痕，看了很久。"
    "水开了，他往锅里下了一把干菜，没下米。"
    "泔水桶满了，他拎起来，往 后门那边走了两步，又折回来，先把围裙解了。"
    "解完围裙，他重新拎起桶，推开后门的门闩。"
    "门缝里灌进来一阵冷风，火苗歪了一下，又立直。"
    "他站在门口，桶吊在手里，回头看了灶眼一眼。"
    "灶眼上锅盖严严地扣着，扣得很正。"
    "他这才跨出门槛，把桶拎向黑水陂的方向。"
    "眼下那道纹在晨光里淡得几乎看不见，他没再抬手去碰。"
    $ fv_focus("syros", "neutral")
    "后门外的石阶结了层薄霜，他踩下去，掌垫压出的印子很快又合上。"
    "黑水陂的水面比昨日低了一指，露出一圈发黑的泥线。"
    "他把桶里的泔水倒进陂边那块凹石里，倒得很慢，怕溅上鞋。"
    "倒完，他拎着空桶站了一会儿。"
    "水面上浮着几片干菜叶子，打着旋，往下游去了。"
    "他数了数，五片。"
    "数完五片，他又从头数了一遍，还是五片。"
    "陂对岸有人挑水过来，是仓上派来的伙计。"
    "伙计朝他抬了抬下巴，把木桶浸进水里。"
    fv_spk_004 "算吏大人，今早的账房开门吗。"
    $ fv_focus("syros", "serious")
    "他张了张嘴，喉咙里先滚出一声短笑，笑完才接上话。"
    $ fv_focus("syros", "neutral")
    syros "开。"
    syros "卯时三刻。"
    "伙计汲满水，挑着担子走了，扁担在肩上吱呀了两声。"
    "他低头看手里的空桶，桶底还沾着一点菜叶。"
    "他用指甲把那片菜叶抠下来，弹进水里。"
    "菜叶贴着泥线，没有漂走。"
    "他蹲下去，伸指头把菜叶拨了一下。"
    "菜叶漂起来了，跟上前头那五片。"
    "他蹲在陂边，看着六片叶子一起往下游去。"
    "下游拐弯的地方有一丛枯苇，叶子会卡在那里。"
    "叶子会卡在那里，他还是看着。"
    "看到最后一片也拐过弯，他才站起来。"
    "膝盖蹲久了，站起来的时候响了一声。"
    "他拎着桶往回走，石阶上自己来时的脚印还在。"
    "脚印旁边多了一道很宽的拖痕，从坡上下来，停在陂边。"
    $ fv_focus("syros", "serious")
    "他停住，先把桶换到左手，右手空出来。"
    "拖痕的边缘带着细碎的鳞屑，一片一片，闪着暗光。"
    "他顺着拖痕往坡上看。"
    $ fv_focus("pyros", "neutral")
    "坡上站着一个人形，黑鳞覆着肩背，长尾拖在霜地上。"
    "金眼竖瞳，隔着一片陂水看他。"
    "那东西先动了动鼻端，然后才开口。"
    pyros "泔水的味道很淡，干菜多，米少。"
    pyros "像一座粮仓快要见底的城。"
    $ fv_focus("syros", "serious")
    "他把空桶抱到胸前，抱得很紧。"
    $ fv_focus("syros", "neutral")
    syros "我算过。"
    syros "存粮接得上，接四十日。"
    syros "配给簿上有数。"
    $ fv_focus("pyros", "neutral")
    pyros "四十日。"
    "长尾在霜地上慢慢扫了一下，扫平了半截拖痕。"
    pyros "四十三日之前，你数过陂里的水吗。"
    $ fv_focus("syros", "neutral")
    syros "水不在账上。"
    $ fv_focus("pyros", "neutral")
    pyros "水在。"
    pyros "昨日低一指，今日又低一指，你数叶子的时候，泥线又退了半寸。"
    "他低头看陂边那圈泥线。"
    "泥线上确实又多了一道新的湿痕，湿痕上面是霜，霜下面是干土。"
    "他昨夜没有算过这一笔。"
    $ fv_focus("syros", "neutral")
    syros "水……"
    syros "水的事，我今夜补进册子。"
    $ fv_focus("pyros", "neutral")
    pyros "补进去，它也不会涨。"
    "那东西赤着爪，踩过霜面，霜面没有留下脚印。"
    "它走到陂边，弯腰，凑近水面闻了闻。"
    pyros "上游有人截水。"
    pyros "腌透的账算得再平，也架不住有人在源头动刀。"
    $ fv_focus("syros", "serious")
    "他把契约匣从怀里挪出来，横在桶前面。"
    $ fv_focus("syros", "neutral")
    syros "截水的人，截的是城的命。"
    syros "命不在我的簿子上。"
    $ fv_focus("pyros", "neutral")
    pyros "你的簿子上缺的，都是要命的。"
    "金眼竖瞳缩了一下，又松开。"
    pyros "箭册，配给簿，水册。"
    pyros "你还缺几册，召厄者。"
    "他抱着匣子，指头在匣面上扣了两下。"
    $ fv_focus("syros", "neutral")
    syros "我不是……"
    syros "我是城仓算吏。"
    $ fv_focus("pyros", "neutral")
    pyros "第九年了。"
    pyros "第九年的算吏，抱着别人的契约。"
    "他笑了一声，笑得很短，笑完没有出声。"
    "陂水又退了一点，泥线上那道湿痕干成了白色。"
    $ fv_focus("syros", "neutral")
    syros "你截水的判断，凭鼻子。"
    $ fv_focus("pyros", "neutral")
    pyros "凭鼻子，也凭你数叶子。"
    pyros "数了两遍，都是五片。"
    pyros "数得这么认真的人，不该只管干菜。"
    "他松开一只手，又立刻抱回去。"
    $ fv_focus("syros", "neutral")
    syros "我的差事是配给。"
    syros "配给结清了，就销账。"
    $ fv_focus("pyros", "neutral")
    pyros "结清了吗。"
    "他没接话。"
    "上游的方向传来一声木头响，是闸板落下。"
    "陂水晃了一下，又平了。"
    "平下来的水面映出两个人影，一个抱着匣子，一个拖着尾巴。"
    "他看着水里自己的脸，眼下那道纹比晨光里深了些。"
    "他呵了一口气，抬手在水面抹了一下。"
    "水纹散开，人影碎了。"
    "碎掉的人影重新聚拢的时候，他的眼眶热了一下。"
    "一滴水从下巴上掉进陂里，砸出一圈很小的纹。"
    "他抬手摸了摸脸，指头上是湿的。"
    "天上没有云，霜面反着光，没有东西落下来。"
    "他又摸了一次，还是湿的。"
    "桶还抱在怀里，匣子横在桶上，他的手不敢全腾出来。"
    "第二滴水掉下去的时候，他自己听见了声音。"
    "眼眶热得发涨，他偏过脸去。"
    "他按了第三次，指头上还是湿的。"
    pyros "科斯塔斯，水要凉了。"
    "他缩了一下手，把桶往怀里又拢了半寸。"
    $ fv_focus("syros", "neutral")
    syros "我没有。"
    $ fv_focus("pyros", "neutral")
    pyros "有。三次，我都替你记上了。"
    "尼基塔斯蹲下来，爪尖搭在桶沿上，没伸进去。"
    pyros "账目式的问法，这算谁的账。"
    $ fv_focus("syros", "neutral")
    syros "不算账。"
    $ fv_focus("pyros", "neutral")
    pyros "不算账的东西，也要落在簿子上。"
    "科斯塔斯低头看桶里的水，水面上又有一个人影。"
    "他伸手把水搅浑了。"
    $ fv_focus("syros", "neutral")
    syros "你要看箭册还是配给簿。"
    $ fv_focus("pyros", "neutral")
    pyros "先看配给簿。"
    $ fv_focus("syros", "neutral")
    syros "配给簿昨夜核到丙字三十七户。"
    $ fv_focus("pyros", "neutral")
    pyros "那从三十八户起。"
    "科斯塔斯把桶放在霜地上，匣子换到左臂，右手按住匣扣。"
    pyros "匣子里是什么。"
    $ fv_focus("syros", "neutral")
    syros "笔。"
    $ fv_focus("pyros", "neutral")
    pyros "三支笔，两个墨锭，一张没烧完的契底。"
    "科斯塔斯的手停在匣扣上，指节泛白。"
    $ fv_focus("syros", "neutral")
    syros "契底早该烧了。"
    $ fv_focus("pyros", "neutral")
    pyros "那你为什么留着。"
    "他没答，抿了下嘴，才开口。"
    $ fv_focus("syros", "neutral")
    syros "回吧，风大。"
    "尼基塔斯站起来，尾巴在地上拖出一条痕，霜面上那道痕比别处深。"
    "两人沿着陂边往回走，科斯塔斯落后半步。"
    $ fv_focus("pyros", "neutral")
    pyros "你在城仓九年，簿子换过几任。"
    $ fv_focus("syros", "neutral")
    syros "四任。"
    $ fv_focus("pyros", "neutral")
    pyros "四任簿子，一任契底。"
    $ fv_focus("syros", "neutral")
    syros "契底不算簿子。"
    $ fv_focus("pyros", "neutral")
    pyros "在我这里算。"
    "科斯塔斯把匣子抱得更紧，胸口的奶油色毛压在匣角上。"
    "走进后门的时候，院里的杂役停了手里的活，退到墙根。"
    "尼基塔斯路过，先闻了闻晾在绳上的旧布，没看人。"
    "杂役的耳朵贴着头骨，尾巴夹在腿间。"
    "进了账房，科斯塔斯把匣子放在案上，开了扣。"
    "三支笔，两个墨锭，一张焦边的纸。"
    "尼基塔斯的爪收在袍袖里，只用鼻端凑近那张纸。"
    pyros "第九年的纸，火烤过的边，墨是陈墨。"
    $ fv_focus("syros", "neutral")
    syros "陈墨省。"
    $ fv_focus("pyros", "neutral")
    pyros "省墨的人，留一张废契。"
    "科斯塔斯翻开配给簿，从丙字三十八户起，一行一行用指腹压过去。"
    "压到第四十一户，指腹停了。"
    $ fv_focus("syros", "neutral")
    syros "这户报的人数，比冬册多一口。"
    $ fv_focus("pyros", "neutral")
    pyros "多一口，粮少一分。你查，还是我查。"
    $ fv_focus("syros", "neutral")
    syros "我查。"
    "他把那一页折了个小角，没折死。"
    syros "明日午前给你回话。"
    $ fv_focus("pyros", "neutral")
    pyros "午前。你昨夜也是这么说的。"
    $ fv_focus("syros", "neutral")
    syros "昨夜的账结清了。"
    $ fv_focus("pyros", "neutral")
    pyros "结清，好词。"
    "尼基塔斯直起身，袍角扫过案边，碰到了汤勺。"
    "科斯塔斯的手先到，把勺抢回怀里。"
    "抢完他自己停了一下。"
    $ fv_focus("syros", "neutral")
    syros "……抱歉。"
    $ fv_focus("pyros", "neutral")
    pyros "不用。"
    "尼基塔斯退开半步，金眼看了一眼他怀里的勺。"
    pyros "旧木。柴烟味。第九年的火候。"
    "科斯塔斯把勺塞进匣子最底下，合上扣。"
    "墨点。他在核完的页脚按了一个小小的圆。"
    pyros "墨点是记号。"
    $ fv_focus("syros", "neutral")
    syros "核完的记号。"
    $ fv_focus("pyros", "neutral")
    pyros "谁教你的。"
    "他数了三个墨锭，数完才答。"
    $ fv_focus("syros", "neutral")
    syros "第一任簿师。"
    $ fv_focus("pyros", "neutral")
    pyros "第一任，第九年前的事。"
    "科斯塔斯的手在匣扣上停着，没松开。"
    "窗纸外的天暗了一层，霜地上的那条尾痕还没化。"
    pyros "明日午前。"
    $ fv_focus("syros", "neutral")
    syros "午前。"
    "尼基塔斯出门，尾巴拖过门槛，在石阶上留下半道湿痕。"
    "科斯塔斯把匣子重新抱回胸前，坐下来。"
    "他翻开折角的那页，指尖在第四十一户那一行又压了一遍。"
    "压完，他在页边另按了一个墨点，比页脚那个更小。"
    "勺在匣子里硌着他的胸口，他把匣子往左挪了半寸。"
    "账房里只剩灯芯的一点响。"
    "他伸手把灯芯拨短了半分。"
    if wire_auto:
        jump vn5_ch06_a
    else:
        menu:
            "照原字重写菜谱，旧字条留回去":
                jump vn5_ch06_a
            "捏着勺子，追问他失去的那一页":
                jump vn5_ch06_b
            "手一沉，勺子磕在灶沿崩了缺":
                jump vn5_ch06_c
    jump vn5_ch07

label vn5_ch06_a:
    jump vn5_ch07

label vn5_ch06_b:
    $ flag_nikos_touched_spoon = True
    jump vn5_ch07

label vn5_ch06_c:
    jump vn5_ch07

# ---------- Ch07 ----------
label vn5_ch07:
    $ fv_bgm("dread")
    scene bg vn5_012
    "黄昏把长街铺成土色，城门口的旗绳还在晃。"
    call vn5_cg_mount_cg07  # CG 挂载: cg07
    $ fv_focus("nestor", "neutral")
    "尼科斯从门洞里走出来，左肩的甲带松着，先卸了一半。"
    "蓝围巾褪成灰白，球结蹭在胸甲的凹痕上。"
    "眉骨那道痂刚脱，露出一线新粉的疤。"
    "他把背包袱往肩上正了正，脚步不快，一步步落得很稳。"
    "尼科斯的耳朵立了一下，又塌回去。"
    "他抬手摸了摸颈侧的狗牌，牌面磨得发亮。"
    "长街上摊贩在收棚，木棍磕地的声音一路响过去。"
    "有个挑柴的让不开，尼科斯侧身，先把柴担护了一下才过去。"
    "走到巷口那面旧墙，他停了。"
    "墙上的旧告示撕掉半张，剩下角上一个小印。"
    "他盯着那个印看了一会儿，转身走向后巷。"
    "后门的灯亮着，门缝里漏出算盘珠的响声。"
    $ fv_focus("nestor", "neutral")
    "尼科斯在门外站定，抬爪，敲了两下。"
    "算盘声停了。"
    "门开了半扇，先露出一截白尾尖。"
    $ fv_focus("syros", "serious")
    "科斯塔斯把契约匣抱在胸前，左耳缺的那半边对着门缝。"
    $ fv_focus("syros", "neutral")
    syros "数目。"
    $ fv_focus("nestor", "neutral")
    nestor "人先回来七个。"
    $ fv_focus("syros", "serious")
    syros "七个。"
    $ fv_focus("syros", "neutral")
    syros "原册上写的是十一。"
    $ fv_focus("nestor", "serious")
    nestor "四个留在外围。换了防。"
    "科斯塔斯抿了下嘴，才出声。"
    $ fv_focus("syros", "neutral")
    syros "换了防。我算过。我算过接得上。"
    "他侧身让开门，抱匣的手没松。"
    syros "进来。汤在灶上。"
    "尼科斯跨进门槛，先解左肩的甲带。"
    "甲片卸下来靠在墙根，铁扣磕出一声闷响。"
    "科斯塔斯看了一眼那排凹痕，没问。"
    syros "围巾洗了再挂。"
    $ fv_focus("nestor", "confident")
    nestor "嗯。"
    "尼科斯把围巾解下来，叠成方块，搭在自己腕上。"
    "胸口那道旧伤在灯下露出一截，三指宽。"
    "科斯塔斯把汤勺从锅里提出来，盛了一碗，推到桌角。"
    "尼科斯伸手去接，勺柄先被人碰了一下。"
    "科斯塔斯把勺抢回怀里，又慢慢放回碗里。"
    $ fv_focus("syros", "neutral")
    syros "坐。"
    "尼科斯坐下，喝了一口，把碗放正。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯。箭册还接得上吗。"
    $ fv_focus("syros", "neutral")
    syros "结清了。前日结清的。"
    syros "页脚我按了墨点。"
    "尼科斯点头，耳朵立起来，这一次没有塌。"
    "灶里的柴裂了一声，火星跳到砖缝里灭了。"
    "科斯塔斯呵了口气，抹了一下袖口的铜镜，又看了一眼尼科斯。"
    syros "龙问过你。"
    $ fv_focus("nestor", "neutral")
    nestor "龙？"
    $ fv_focus("syros", "neutral")
    syros "前夜来的。留了话。"
    "尼科斯放下碗，摸了摸狗牌。"
    $ fv_focus("nestor", "neutral")
    nestor "留了什么。"
    $ fv_focus("syros", "neutral")
    syros "说是等数目对上再说。"
    syros "现在对上了。"
    "尼科斯的尾巴在凳边动了一下，很轻。"
    $ fv_focus("nestor", "neutral")
    nestor "那就见。"
    $ fv_focus("syros", "neutral")
    syros "先喝完。"
    "科斯塔斯转身翻灶上的小锅，背影把灯挡了一半。"
    "尼科斯又喝了一口，碗沿磕在桌面上。"
    "账房的算盘重新响起来，一珠一珠，很慢。"
    "他把手里的围巾方块压在碗底下，开始解右肩的甲带。"
    nestor "马拴后巷了。"
    nestor "喂过草。"
    syros "路上走了几天。"
    nestor "六天。"
    syros "路上吃了几顿。"
    nestor "数不清，地方倒记得，七个。"
    syros "坐。"
    nestor "这伤，"
    syros "旧账。"
    syros "我算过。"
    nestor "科斯塔斯，科斯塔斯，我先说正事。"
    nestor "龙留的话，你复一遍。"
    syros "等数目对上再说。"
    syros "字面就这样。"
    syros "没提地方，没提人手。"
    nestor "眉骨怎么来的。"
    nestor "关外，石头，记不清第几回。"
    syros "痂都脱了。"
    nestor "路上脱的。"
    syros "先吃饭，饭完再说见不见。"
    nestor "我算过，你两天没正经吃。"
    syros "数目对上了，我验。"
    syros "你报。"
    nestor "我听。"
    nestor "三笔。"
    syros "头一笔是出关那晚的粮折。"
    nestor "你算。"
    syros "我认。"
    nestor "第二笔。"
    syros "围城后第十四日的箭册。"
    nestor "少了四十七支，销在谁名下。"
    syros "销在我名下。"
    syros "我签的字。"
    nestor "第三笔留到龙来了再算。"
    nestor "你先说，马驮回来的包袱里是什么。"
    syros "甲片，两块。"
    nestor "还有呢。"
    syros "一块布。"
    nestor "谁的布。"
    syros "到了再拆。"
    nestor "行，先吃饭。"
    syros "粥凉了我再热。"
    $ fv_focus("nestor", "neutral")
    $ fv_focus("syros", "neutral")
    "第三碗粥热过一遍，碗底见了天。"
    "科斯塔斯把契约匣从怀里挪到桌上，翻开第三页。"
    syros "这页空着。"
    syros "留给你。"
    $ fv_focus("nestor", "neutral")
    nestor "留什么。"
    $ fv_focus("syros", "neutral")
    syros "第三笔。"
    syros "龙来了再记，字先留个位置。"
    "尼科斯喝粥的手停了，勺子搭在碗沿上。"
    "他没看那页空页，看的是科斯塔斯的左耳。"
    "烧缺的半边在灯下泛一点灰。"
    $ fv_focus("nestor", "neutral")
    nestor "龙会来。"
    $ fv_focus("syros", "neutral")
    syros "我算过。"
    syros "算过两回，第二回的数目比第一回少。"
    $ fv_focus("nestor", "neutral")
    nestor "少多少。"
    $ fv_focus("syros", "neutral")
    syros "少到你不用问。"
    "科斯塔斯说完把页脚翻过去，指腹压平了纸角。"
    "他的眼下纹路比傍晚深了一层，呵了口气，拿袖口抹了一下桌角的铜灯座。"
    "抹完他看了一眼灯座里自己的影子，又把契约匣抱回胸前。"
    $ fv_focus("nestor", "neutral")
    nestor "把匣子放桌上。"
    $ fv_focus("syros", "neutral")
    syros "为什么。"
    $ fv_focus("nestor", "neutral")
    nestor "我拿东西。"
    "科斯塔斯没放，抱得更紧了一点。"
    "尼科斯也不催，把勺子搁进空碗，两只手在膝上放平。"
    "他的耳朵立着，尾尖在凳子边上扫了一下，停住。"
    "灯芯响了一声，火苗矮了半截。"
    "科斯塔斯笑了，很短，笑完才出声。"
    $ fv_focus("syros", "neutral")
    syros "你要拿什么。"
    $ fv_focus("nestor", "neutral")
    nestor "牌子。"
    "科斯塔斯抱着匣子的手臂松了半寸。"
    $ fv_focus("syros", "neutral")
    syros "军牌。"
    syros "你自己的那块。"
    $ fv_focus("nestor", "neutral")
    nestor "第三笔，先押一块牌子。"
    "契约匣放回桌上，翻开第三页，空页朝上。"
    "他没拿笔，先把砚台往桌心推了推。"
    $ fv_focus("syros", "neutral")
    syros "押金不走牌子。"
    syros "走字。"
    $ fv_focus("nestor", "neutral")
    nestor "字我签过了。"
    nestor "两笔的字。"
    nestor "第三笔押牌子，龙来了赎。"
    "科斯塔斯的爪尖在匣子皮面上按了按，压出一道浅痕。"
    "他抬眼看尼科斯，看的是眉骨上那道痂刚脱的新疤。"
    $ fv_focus("syros", "neutral")
    syros "牌子我见过。"
    syros "营里发的，边上有磨口。"
    syros "磨口是你的手磨的。"
    $ fv_focus("nestor", "neutral")
    nestor "挂绳断过一回。"
    nestor "我自己锉的孔。"
    "尼科斯解开领口的结，围巾方块滑下去半截，搭在旧伤上沿。"
    "他从贴胸那一层里摸出一块牌子，绳子打的还是军中结。"
    "牌子在灯下泛着旧铜色，边上的磨口斜着，一个角最亮。"
    # CG: cg_vn5_ch07_01
    "他把牌子握在掌心里过了一遍，掌垫压住刻字那一面。"
    "然后他伸手，越过空碗和砚台，把牌子放进科斯塔斯的手里。"
    "牌子带着体温，落进那只抱着匣子抱了半夜的手上。"
    "科斯塔斯的爪尖先缩了一下，又张开，把牌子拢住。"
    "他低头看刻字，看了很久。"
    $ fv_focus("syros", "neutral")
    syros "字磨浅了。"
    $ fv_focus("nestor", "neutral")
    nestor "摸的。"
    nestor "夜里睡不着就摸。"
    "科斯塔斯没接话。"
    "他把牌子放到第三页的空页当中，位置放得很正。"
    "绳子垂在页边，垂出一小段。"
    "然后他才去拿笔，笔尖在砚里饱了墨。"
    "页脚落下去一个墨点，很圆。"
    $ fv_focus("syros", "neutral")
    syros "记了。"
    syros "押物一件，铜牌一块。"
    syros "赎期，龙到之日。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯，科斯塔斯。"
    $ fv_focus("syros", "neutral")
    syros "说什么。"
    $ fv_focus("nestor", "neutral")
    nestor "牌子别收进匣子。"
    nestor "夹在这页里，摊着。"
    "科斯塔斯拿笔的手停在半空。"
    $ fv_focus("syros", "neutral")
    syros "摊着会落灰。"
    $ fv_focus("nestor", "neutral")
    nestor "落灰我擦。"
    "科斯塔斯放下笔，把页脚又按了一遍，按实了。"
    "他把契约匣留在桌上，没抱回怀里，推到桌子那一头，朝着灯。"
    "灯座里映出匣子的皮面，也映出那截垂着的绳头。"
    $ fv_focus("nestor", "neutral")
    "灯芯偏了一点，尼科斯伸手拨正。"
    "绳头在匣子外垂着，随他袖口带起的风晃了一下。"
    nestor "灯油还剩半盏。"
    nestor "我后半夜再来添。"
    "科斯塔斯把账册往灯下挪了半寸，没抬头。"
    $ fv_focus("syros", "neutral")
    syros "不用。"
    syros "我夜里不睡的，你不知道。"
    "尼科斯在桌边站了一会儿，凳子就在腿边，他没坐。"
    $ fv_focus("nestor", "neutral")
    nestor "知道。"
    nestor "守夜的人添灯，天经地义。"
    "科斯塔斯的笔尖悬在页脚上方，墨在尖上聚成一滴。"
    "滴下去，晕开一个小点。"
    "他拿袖角去按，按花了半个字。"
    $ fv_focus("syros", "neutral")
    syros "重写一页。"
    syros "算了，就这么记。"
    "尼科斯把自己的凳子拖过来，隔着桌角坐下。"
    "胸甲卸了，搁在脚边，左肩的搭扣朝上。"
    "科斯塔斯翻过一页，眼睛在数目上走，耳朵却朝这边偏。"
    "偏了很久，又慢慢摆回去。"
    syros "明日谷仓要盘三垛。"
    syros "你来得早些，帮我把垛顶的苫布掀了。"
    $ fv_focus("nestor", "neutral")
    nestor "早些是多早。"
    $ fv_focus("syros", "neutral")
    syros "天没亮。"
    $ fv_focus("nestor", "neutral")
    nestor "我睡这儿。"
    "科斯塔斯的笔停了。"
    "他抬头，抿了下嘴，才出声。"
    $ fv_focus("syros", "neutral")
    syros "账房没有铺。"
    $ fv_focus("nestor", "neutral")
    nestor "墙根就行。"
    nestor "我睡过城墙根，比这个硬。"
    "科斯塔斯低下头去核数目，核完一笔，在页脚按了个墨点。"
    "再核一笔，再按一个。"
    "按到第三笔，他的手停在那个墨点上，没有抬。"
    $ fv_focus("syros", "neutral")
    syros "牌子。"
    syros "你那块牌子，登记册上有底。"
    syros "编号我对过了，接得上。"
    "尼科斯摸了摸脖子，牌子在外衣底下，绳结硬硬的一小块。"
    $ fv_focus("nestor", "neutral")
    nestor "接得上就好。"
    $ fv_focus("syros", "neutral")
    syros "接不上就销账。"
    "这句话说完，屋里静了一截。"
    "灯座里的火苗矮下去，又立起来。"
    "尼科斯把蓝围巾从脖子上解下来，搭在膝上，捏掉一粒线球。"
    "他叫第二声的时候，科斯塔斯的尾巴在凳子后面僵住了。"
    "笔尖抵在纸上，纸面凹出一个亮点。"
    $ fv_focus("nestor", "neutral")
    nestor "苫布我掀。"
    nestor "垛我盘。"
    nestor "数目你核。"
    "科斯塔斯的下巴动了动。"
    "他张开嘴，喉咙里先滚出一声很轻的气音。"
    "耳背那半边缺口朝着灯，火烧过的边缘在光里发白。"
    "他张了第二次嘴。"
    "这回连气音也没有。"
    "眼下那几道反噬纹，比傍晚又深了一层，爬到颧骨边上。"
    "他把契约匣从桌子那头抱回来，抱在胸前，抱得很紧。"
    "尼科斯看着他的嘴，又看那截绳头被压进匣盖的缝里。"
    "尼科斯站起来，绕过桌角，蹲下去，把匣子从他怀里往外挪了半寸。"
    "绳头又露出来，垂着。"
    nestor "不急。"
    nestor "名字先记在这页上，回头再叫。"
    "科斯塔斯低下头，额头几乎碰到匣盖。"
    "他的手在匣盖上按了一下，跟按页脚墨点一个样。"
    "尼科斯退回自己的墙根，坐下，把围巾重新围上。"
    "他没躺，背贴着墙，耳朵朝桌面那边。"
    "灯油面上的火苗稳住了。"
    "科斯塔斯翻开了下一页。"
    "翻页声压得低，落笔声更低。"
    "尼科斯数着灯芯偶尔爆的那一点响，数到第七下，桌上那支笔停了。"
    "停了很长一段，又落下去。"
    "落下去的第一笔，写的是个名字。"
    "写到一半，笔尖顿住，墨在纸上洇开。"
    "科斯塔斯把那半页翻过去，扣在桌上。"
    "他重新翻开一页干净的，先按了页脚的墨点，再从头写。"
    "尼科斯在墙根把腿伸直，脚边的胸甲被碰了一下，倒了。"
    "他扶起来，摆正，没出声。"
    "桌面那头，笔又走起来。"
    "走到页脚，一个墨点。"
    "又一页，又一个墨点。"
    "第三个墨点按下去之后，科斯塔斯把笔搁在笔山上，两只手压着契约匣。"
    $ fv_focus("syros", "neutral")
    syros "三页。"
    syros "三页都结清了。"
    "尼科斯应了一声，很短，从鼻子里出来的。"
    "灯油面上浮起一圈细纹，火苗晃了晃。"
    "科斯塔斯呵了一口气，抹了抹手边的铜镜，凑近看了一眼。"
    "看完，把镜子扣回桌上。"
    "他把那半页扣着的纸抽出来，捏在指头里。"
    "纸上那个洇开的名字，被墨吃掉了一半。"
    "他捏着纸角，往灯口送了半寸，又收回来。"
    "收回来，对折，再对折，压进登记册的那一页底下。"
    "牌子摊在册页上，绳头垂在桌沿。"
    "尼科斯盯着那个绳头看了很久。"
    "他伸手过去，把绳头拨正，让牌子正面朝上。"
    "科斯塔斯没有拦。"
    "他只是把登记册往牌子那边推了推，推到两个东西挨在一起。"
    "然后他坐直了，翻开下一本账。"
    "翻页之前，他的嘴又动了一次。"
    "这回气音出来了半个字。"
    "半个字之后，又是没有。"
    "他把笔重新蘸了墨，笔尖在砚台边上刮了两下。"
    syros "明日天没亮。"
    syros "苫布。"
    $ fv_focus("nestor", "neutral")
    nestor "我记着。"
    "尼科斯把围巾在脖子上绕紧了一圈。"
    "墙根的阴影里，他的尾巴贴着地面，扫过去，又收回来。"
    "桌上，笔尖落在纸上，头一笔还是那个名字。"
    "写到第二个字，笔停了。"
    "科斯塔斯把笔放平，两只手按住册页的边。"
    "他按了很久，按得指头的肉垫都白了。"
    "灯座里的油面又浮起一圈细纹。"
    "尼科斯看着他的耳朵。"
    "那只缺了半边的耳朵，慢慢地塌了下去。"
    "塌到底，贴着头骨，贴了很长一会儿。"
    "科斯塔斯重新拿起笔。"
    "这一次，他没有写名字。"
    "他写的是明日谷仓三垛的数目，一笔一笔，从头核起。"
    "核完一笔，按一个墨点。"
    "尼科斯靠回墙上，闭了眼。"
    "他没有睡，耳朵留着一条缝，朝着桌面的方向。"
    "翻页声，落笔声，页脚墨点按下去的那一声很轻的响。"
    "他一样一样地数。"
    "数到第四十一下，桌上的笔搁下了。"
    "科斯塔斯站起来的凳脚声很轻。"
    "脚步绕过桌角，停在墙根跟前。"
    "一样东西轻轻放在他膝盖旁边的地上。"
    "是那床搭着账册防灰的旧毡子。"
    $ fv_focus("syros", "neutral")
    syros "墙根凉。"
    "脚步退回去，凳子响了一声。"
    "尼科斯睁眼，伸手把毡子拽过来一半。"
    "桌上灯还亮着，牌子摊在册页上。"
    "科斯塔斯的笔又走起来了。"
    "走到页脚，墨点。"
    "尼科斯数到第七十个墨点的时候，那支笔忽然停住。"
    "屋里很静。"
    "然后他听见一声很轻的、喉咙里的气音。"
    "一个字的口型，先出了半个音。"
    syros "尼科斯，"
    "那个名字出口的时候比气音重了一点。"
    "笔尖重新落在纸上，没有写下去。"
    "尼科斯撑着地坐起来，毡子从肩上滑下去一半。"
    "他走过去两步，停在桌角。"
    "科斯塔斯的手压在账册上，指节绷得发白。"
    "眼下的纹路比昨夜深了一道，走到颧骨。"
    syros "谷仓那笔，接得上。"
    "他说完，抿了下嘴，很短。"
    "笑完才抬眼看尼科斯。"
    syros "箭册那笔，接不上。"
    "尼科斯把灯往桌沿推了半寸。"
    $ fv_focus("nestor", "neutral")
    nestor "差多少。"
    $ fv_focus("syros", "neutral")
    syros "差四天。"
    "科斯塔斯的尾巴在凳子边压着，一动没动。"
    syros "城西那一仓的旧账要重核。"
    syros "我一个人核，要四天。"
    "尼科斯看那本册子，页脚的墨点排成很齐的一列。"
    $ fv_focus("nestor", "neutral")
    nestor "我识字不多。"
    $ fv_focus("syros", "neutral")
    syros "你认数就行。"
    "科斯塔斯把账册掉了个头，推到桌子另一边。"
    syros "我念，你数。"
    syros "数错了就敲桌子。"
    "尼科斯拖过墙边那条凳子，凳脚在地上刮了一声。"
    "他坐下来，左手还带着解了一半的胸甲带子。"
    "他先把左肩的带子抽开，甲片卸下来靠在凳腿上。"
    "然后两只手摊开，放在桌面上。"
    $ fv_focus("nestor", "neutral")
    nestor "念。"
    "科斯塔斯看了他一眼，看他空着的手。"
    "那半边烧缺的耳朵动了动。"
    "笔尖蘸墨，从新的一页起头。"
    $ fv_focus("syros", "neutral")
    syros "麦，六十一袋。"
    "尼科斯的手指跟着点桌面。"
    syros "豆，三十七袋。"
    "点到第三样的时候，科斯塔斯的声音顿了一下。"
    "他盯着那行字，没出声。"
    "然后他把契约匣从怀里拿出来，放在账册旁边。"
    "匣子没有打开。"
    syros "四十八。"
    "尼科斯在桌面上敲了一下。"
    $ fv_focus("nestor", "neutral")
    nestor "你念错。"
    "科斯塔斯重新看那行，看了很久。"
    $ fv_focus("syros", "neutral")
    syros "四十九。"
    "他改了口，声音比刚才低。"
    syros "接着念。"
    "窗外过了打更的声音，两长一短。"
    "灯芯结了个花，尼科斯伸手拨了一下。"
    "光亮了一截，照见两个人中间那本摊开的册子。"
    "数目一行一行地落下去。"
    "科斯塔斯念到后半夜，声音哑了。"
    "他停下来，呵了口气，抹了一下眼睛。"
    syros "还剩两仓。"
    $ fv_focus("nestor", "neutral")
    nestor "喝口水。"
    "尼科斯起身，去墙角的水瓮那边舀了半碗。"
    "碗放下去的时候，压住账册的一角。"
    "科斯塔斯看了那碗一眼，没碰。"
    "他把汤勺从碗边拿开，搁到桌子另一头去。"
    $ fv_focus("syros", "neutral")
    syros "城西那仓，明天我带你去看。"
    syros "你站门口就行。"
    "尼科斯坐下，把毡子捡起来，搭在科斯塔斯凳子背后的横档上。"
    $ fv_focus("nestor", "neutral")
    nestor "站门口，然后呢。"
    $ fv_focus("syros", "neutral")
    syros "然后没有。"
    "科斯塔斯的耳朵朝他偏了一下。"
    syros "有人在门口，那边的仓吏数数就老实。"
    "尼科斯把这句话记下了，没再问。"
    "他伸手把灯芯又拨短一点。"
    "笔声重新响起来，比刚才慢。"
    "尼科斯守着桌面上那些墨点，一个一个地看过去。"
    "看完一页，科斯塔斯翻一页。"
    "翻到倒数第二页，笔尖悬在纸上，没有落。"
    "科斯塔斯的手按在页脚，那里的纸比别处皱。"
    syros "这一笔是去年围城头一个月的。"
    syros "不用核。"
    "他把那页翻了过去，翻得很快。"
    "尼科斯的手在桌面上停了一下，没敲。"
    "最后一页核完，科斯塔斯在页脚按了墨点。"
    "那个墨点按下去以后，他把笔搁下了。"
    "他把两本册子摞齐，账册压在箭册上面。"
    "契约匣收回到怀里，抱好。"
    syros "差的那四天，我想过了。"
    syros "让龙先把北门的旧册拿来。"
    syros "他认识那边管仓的。"
    "尼科斯站起来，膝盖响了一声。"
    "他把胸甲重新挂回凳背上，左肩的带子先搭好。"
    $ fv_focus("nestor", "neutral")
    nestor "天亮我去叫龙。"
    $ fv_focus("syros", "neutral")
    syros "天亮再说。"
    "科斯塔斯把灯挑到最小的一线。"
    "他把毡子从横档上抽下来，抖开，半边搭在自己肩上，半边推过去给尼科斯。"
    "凳子拖到桌边，两个人中间隔着一摞账册。"
    "灯的那一线光落在册子的书脊上。"
    "打更的声音又过一遍，三长。"
    "科斯塔斯的呼吸慢慢匀了。"
    "尼科斯没有合眼，耳朵朝着门口那边。"
    "门闩在暗处横着，位置他没有再看第二遍。"
    "后半夜更声过了两遍。"
    "尼科斯把胸口的旧甲卸下来，先卸左肩，甲片靠在桌腿上。"
    "解到最后一样，他从领口里拽出一根皮绳，绳上拴着块磨旧的铜牌。"
    "他把牌子攥在手心里，掌垫压着，没出声。"
    "牌面刻字磨去了边角，爪垫压在牌角，皮绳在掌心里绕了一圈。"
    "尼科斯走到门房那根木柱前，抬手把铜牌钉上去，钉帽压平，又解下绳结，回身把牌子连同绳递到科斯塔斯面前。"
    syros "还没睡。"
    $ fv_focus("nestor", "neutral")
    nestor "睡过了。刚才。"
    "科斯塔斯把契约匣从怀里抱出来，放到桌上，掀开一条缝，核了核最上面一页的墨点。"
    $ fv_focus("syros", "neutral")
    syros "那是什么。"
    $ fv_focus("nestor", "neutral")
    nestor "狗牌。围城那年发的。"
    "灯只剩一线，铜牌边缘有一点反光。"
    nestor "科斯塔斯，科斯塔斯。你收着。"
    "科斯塔斯的手在牌子上面停了一下，没碰。"
    $ fv_focus("syros", "neutral")
    syros "我算过。这东西不在我该收的账里。"
    $ fv_focus("nestor", "neutral")
    nestor "不在账里。在人身上。"
    "科斯塔斯低了低头，才敢出声。"
    $ fv_focus("syros", "sad")
    syros "……你总是这样。"
    "他伸手把牌子接过来，翻到背面，指腹在刻痕上抹了一遍。"
    $ fv_focus("nestor", "neutral")
    nestor "天天摸。就磨浅了。"
    "更声三长，过了。"
    "科斯塔斯把牌子攥了一整夜，天将亮才把它递回去。"
    $ fv_focus("syros", "neutral")
    syros "还你。戴好。"
    "尼科斯立着耳，接过去，当场把它重新系回领口，打了个死结。"
    $ fv_focus("nestor", "neutral")
    nestor "好。"
    "他背包袱往肩上正了正，走到门边，把门闩拨开一半又停住。"
    "门外墙根钉着一块门房木牌，他伸手取下来，抹掉上面的旧粉笔字。"
    "他用炭条在牌上新写两行，端端正正挂回去。"
    "牌上写着，归：尼科斯。粮：添一人份。"
    if wire_auto:
        $ flag_dog_trust = True
        $ flag_dog_saved = True
        jump vn5_ch07_fork_trust
    else:
        menu:
            "把狗牌还他，当面给他戴上，留人守夜":
                $ flag_dog_trust = True
                $ flag_dog_saved = True
                jump vn5_ch07_fork_trust
            "收下狗牌不相认，让他出城避祸":
                $ flag_dog_doubt = True
                jump vn5_ch07_fork_doubt
    jump vn5_ch08

label vn5_ch07_fork_trust:
    scene bg vn5_009
    $ fv_focus("nestor", "neutral")
    nestor "牌子我自己戴，绳结还是军中的打法。"
    syros "明日天没亮，谷仓三垛，苫布你来掀。"
    nestor "我记着。守夜的人添灯，天经地义。"
    scene bg vn5_012
    "后巷的风从墙根过，灯芯被拨正，焰心稳住了。"
    nestor "灯油剩半盏，我后半夜来添。"
    syros "墙根凉，毡子给你留着。"
    jump vn5_ch08

label vn5_ch07_fork_doubt:
    scene bg vn5_004
    $ fv_focus("nestor", "neutral")
    nestor "牌子递到这儿，你不收？"
    syros "这东西不在我该收的账里。你先出城避一避。"
    nestor "城都这样了，我往哪儿避。"
    scene bg vn5_008
    "疫后街巷的霜压在爪印上，风把灰卷过墙根。"
    nestor "牌子我收回。添灯的话，当我没说。"
    "他把绳结系回领口，转身走进巷尾的灰白里。"
    jump vn5_ch08

# ---------- Ch08 ----------
label vn5_ch08:
    $ fv_bgm("urgent", fade=0.6)
    scene bg vn5_006
    # CG: cg_vn5_ch08_01
    $ fv_focus("syros", "neutral")
    "正午的钟从圣城内城敲起，敲到第九下停在半空。"
    call vn5_cg_mount_cg08  # CG 挂载: cg08
    "钟声顺着石坡滚下来，白庭审判厅前广场的霜化了一半，剩下半摊黑水。"
    "两名披甲的狮卫在前引路，矛杆点地的节奏比钟声慢半拍。"
    "科斯塔斯跟在后面，契约匣抱在胸前，铜锁扣随着步子一下一下硌他的锁骨。"
    "引路的狮卫不与他说话，只在岔路口各自偏一下矛头，指方向。"
    "他认得路，从城南到白庭要过两道岗，岗上的口令换过好几回。"
    "第二道岗的老卒核他的通关木牌时多看了他一眼，看完把木牌还了回去。"
    "老卒的爪背上有一块旧烫疤，形状贴着牌角，是常年握牌烙出来的。"
    "过第二道岗前他被引进一间候审的偏房，房里只有一条石凳和一盏灯。"
    "石凳的边角磨圆了，凳面中间凹下去一块，坐过的人比他多。"
    "他在凳上等了两刻，把三本账的页数在心里各过了一遍。"
    "配给簿一百四十页，箭册六十二页，名册九十七页，数目都对得上。"
    "带他进来的狮卫来收人时，他先起身，才站住。"
    "厅前的台阶一共十八级，青石被鞋底磨出两道浅槽，槽里积着昨夜的雨水。"
    "他踏上最后一级，左耳缺了半边的地方灌进一阵风，风里有香灰和冷蜡的味道。"
    "台阶两侧立着无字石柱，柱身高过人两个头，柱顶的棱角被雨磨圆了。"
    "侧门比正门窄，门轴上了油，推开时没有响。"
    "厅内的地面是整块青石，石缝里嵌着经年的香灰，踩上去不滑。"
    "科斯塔斯被引到铁栏内站定，鞋底碾到一小撮灰，压出了半个印。"
    "铁栏到他胸口的高度，栏顶的漆磨掉了一圈，露出的铁在烛火下发暗。"
    "他站定，把契约匣从腰侧挪到胸前，两只爪一起扣住匣盖。"
    "厅顶很高，垂下来七盏油灯，只有审判席上方那盏点到了双芯。"
    "灯油的味道压不住蜡的味道，两种味道混在一起，落在人的领口上。"
    "旁听席坐满了白鬃，一排一排，银线绶带垂在椅背两侧。"
    "前排三个狮鬃修得极齐，银线压着鬃的边缘，从头到尾没有一根乱毛。"
    "后排有人挪动长凳，凳脚刮过石面，随即没了声音。"
    "科斯塔斯数了一遍旁听席的头，数到第四排就数乱了。"
    "他重新数，数完一遍，尾巴垂下去，尾尖的白毛贴着后腿。"
    "来之前他在城门外等了半刻，等门开，等狮卫核完他袖底的清单。"
    "清单上列着他随身的三样东西，契约匣，半锭墨，一小卷契皮的封套。"
    "核清单的狮卫在墨那一项底下划了道横线，问他墨锭做什么用。"
    "他答按页脚墨点用的，狮卫把那一项圈了个圈，没再问。"
    "宣状官立在审判席左侧，翻开罪状册，戴戒的爪压住页角。"
    "戒面是一枚旧银环，环上的纹磨浅了，翻页时不磕纸面。"
    fv_spk_003 "肃立。"
    fv_spk_003 "冬月廿八，白庭审判厅，通龙一案。"
    fv_spk_003 "被告，科斯塔斯，临终城城仓算吏。"
    "科斯塔斯笑了一下，很快收住，扣匣盖的爪指节压得发白。"
    "他怕的时候先绷脸，绷完才敢出声，这一回比往年短。"
    fv_spk_003 "状列四款。"
    fv_spk_003 "一款，私录龙名于配给簿页脚，凡十七处。"
    fv_spk_003 "二款，围城期间以仓米资龙，数目待核。"
    fv_spk_003 "三款，刻阵引龙入城，未经教会勘验。"
    fv_spk_003 "四款，通龙，罪在不赦。"
    "他念一行，翻一页，眼始终不离册面。"
    "念到第四款时他的语速没有变，尾音和前三款落在同一个高度。"
    "录事在侧桌蘸笔，笔尖悬在册页上方，等宣罢落墨。"
    "录事的袍角压在桌沿下，坐姿端正，从进门起没有换过姿势。"
    $ fv_focus("syros", "neutral")
    "科斯塔斯张了张嘴，先抿住，才接上话。"
    syros "十七处，我算过。"
    $ fv_focus("syros", "serious")
    syros "是十九处。"
    fv_spk_003 "被告如实供述，录。"
    "录事的笔落下去，墨在纸上洇开一个小点。"
    $ fv_focus("syros", "confident")
    syros "第二款也可以核。"
    $ fv_focus("syros", "neutral")
    syros "仓米出库的数目，簿上笔笔有页脚。"
    fv_spk_003 "簿子已录入证物册，被告无权过问。"
    syros "第三款也有一条要问。"
    syros "刻阵的地，是我自家宅下的窖。"
    syros "私地刻阵，状上写的是引龙入城。"
    "他把这两句压得很平，尾音没有抬。"
    "宣状官翻到状册第三页，爪尖点住一行，又抬开。"
    fv_spk_003 "状上写的是，未经勘验。"
    fv_spk_003 "入城与否，查勘之后再录。"
    "旁听席上有人交头接耳，被前排一声咳嗽压了回去。"
    "咳完那声，全厅只剩灯芯烧油的细响。"
    "科斯塔斯盯着侧桌上那只悬着的笔，笔尖的墨聚成一粒，没坠。"
    "状册第三页的边角有一处折痕，折过又抚平过，纸面留着印。"
    "他看着那道印，把匣子又拢近了一寸。"
    "证物册摞在侧桌的另一头，册脊上贴着三张封条，条口都压着火漆。"
    "其中一张火漆的颜色比另外两张浅，是后补的，漆面还发软过。"
    "他把三张封条的次序记下了，从上到下，浅色那张排第二。"
    "厅侧高门推开，杖头点地声一下一下进来，长袍扫过门槛。"
    "门外的光切进来一道，落在青石上，又随着门合上缩没了。"
    $ fv_focus("orion", "neutral")
    "狮圣王走到审判席前站定，权杖立在手边，银鬃垂到胸甲上缘。"
    "权杖比他还高，杖身包着一层旧金皮，杖头有一道裂痕，裂纹从兽额一直劈到颌下。"
    "他没有看科斯塔斯，先抬手抚平了绶带上一道褶。"
    orion "教会需要秩序。"
    $ fv_focus("orion", "serious")
    orion "秩序需要这桩案子有一个结。"
    "科斯塔斯把契约匣抱得更紧，下巴抵在匣盖上。"
    $ fv_focus("syros", "neutral")
    syros "结不结得上，得先对账。"
    "旁听席有人低低吸了一口气，又憋回去。"
    $ fv_focus("orion", "confident")
    orion "本王不与被告对账。"
    "白狮的目光落在案上的圣徽上，淡蓝的眼里没有起伏。"
    "案上的圣徽是黄铜的，铜面擦得发亮，亮出一圈圈同心纹。"
    $ fv_focus("orion", "neutral")
    orion "状册之外的事，本王自己问。"
    "宣状官重新翻开罪状册，圣徽按在胸前。"
    fv_spk_003 "宣罪状。"
    "狮圣王抬起一只手，五指张开，宣状官的声音停在半句上。"
    "那只手停在半空两息，掌心的茧对着旁听席，没有指任何方向。"
    "他俯身，手指按在案上圣徽正中，压住了那点金光。"
    orion "召唤者。"
    "科斯塔斯抬起头，眼下反噬纹在厅内烛火下显出暗色。"
    "那道纹从眼尾斜下来，颜色比半个月前深，纹路走到颧骨就断了。"
    orion "本王问你一句。"
    orion "龙名十九处也好，十七处也好，页脚那一个名字，是谁教你写上去的。"
    "厅内静下来，录事的笔悬在册页上方，一滴墨坠在纸边。"
    "墨坠在册页的边框上，录事没擦，接着悬住笔等。"
    "科斯塔斯盯着案上那只按住圣徽的手，爪尖在匣盖上刮出一道细响。"
    $ fv_focus("syros", "neutral")
    syros "账是我记的。"
    syros "名字是我自己落的笔。"
    $ fv_focus("orion", "neutral")
    orion "落笔之前，你见过它几次。"
    "科斯塔斯的尾巴垂在身后，尾尖那截白毛蹭到了铁栏。"
    $ fv_focus("syros", "neutral")
    syros "围城后几个月，隔一天见一次。"
    syros "送米的时候，隔着仓门。"
    $ fv_focus("orion", "neutral")
    orion "隔着仓门。"
    "狮圣王直起身，手指从圣徽上收回来，声音压得比先前更低。"
    orion "教会需要知道，仓门开了几回。"
    $ fv_focus("syros", "neutral")
    syros "我记性没有簿子好。"
    syros "簿子在仓房，你们封了。"
    fv_spk_003 "证物封存有册，被告无权查阅。"
    "科斯塔斯笑出声，这一次没压住，笑声撞在铁栏上散开。"
    syros "对，你们封账的时候，从来不让记账的人看最后一眼。"
    "宣状官抬眼扫了他一下，随即又落回册页。"
    "旁听席第三排有一头狮把两只前爪叠在膝上，从头到尾保持着这个姿势。"
    "狮圣王的爪在案沿上敲了一下，整座厅的烛火同时矮了半分。"
    $ fv_focus("orion", "neutral")
    orion "被告，本王再问最后一次。"
    orion "仓米资龙，你认，还是不认。"
    "契约匣的铜扣硌在科斯塔斯胸口，他把匣子往下挪了半寸，又挪回去。"
    $ fv_focus("syros", "neutral")
    syros "米出了仓，账上结得清。"
    syros "进了谁的口，账上没记。"
    $ fv_focus("orion", "neutral")
    orion "阵呢。"
    orion "刻阵的刀，你现在还留着。"
    "白狮的目光落到他抱匣的爪上，停了两息。"
    "科斯塔斯的爪在匣底摸了一下，隔着铜皮碰到底层残件的轮廓。"
    $ fv_focus("syros", "neutral")
    syros "刀在匣底，墨也剩半锭。"
    syros "刀数到第几刀我停的手，你们状上没问，我也不报。"
    "录事低声念了一句什么，笔尖重新落下。"
    "写下的那行字压在先前那滴墨上，墨比笔画深一色。"
    "狮圣王俯身，从案下取出一卷黄纸，封蜡完好。"
    "黄纸卷得很齐，卷口用一根细麻绳系着，绳结打得和城仓库房的结法一样。"
    "他把那卷纸沿着案沿推到铁栏前，停在科斯塔斯爪边一掌远的地方。"
    $ fv_focus("orion", "neutral")
    orion "这是赦免状。"
    orion "教会需要你按上一个墨点，换城里三万人的口粮册。"
    "科斯塔斯看着那卷纸，封蜡上的印纹在烛火下泛着红。"
    "红蜡的边上有一处细小的崩口，崩口处的蜡色发白，是脱模时磕的。"
    "他的爪从匣盖上松开一只，悬在赦免状上方，没有落下去。"
    "爪悬了三息，收了回去，重新按在匣盖上。"
    $ fv_focus("syros", "neutral")
    syros "赦是免我的罪。"
    syros "我这条命记在围城十一年的账上，不由一卷纸销。"
    "白鬃的旁听席起了一阵低响，随后又静下去。"
    fv_spk_003 "被告对赦免状无异议，请圣王示下。"
    $ fv_focus("orion", "neutral")
    orion "状上有一栏空着。"
    "白狮把赦免状展开一角，露出末行签名栏，栏内没有墨迹。"
    "栏线的墨直得没有一处洇，画线的人悬腕悬得很稳。"
    orion "本王不替你签。"
    orion "签了，赦就归教会出，你的账就归教会记。"
    orion "空着，三日之内，你自己来落笔。"
    "科斯塔斯盯着那道空栏，数了一遍栏线到纸边的宽度。"
    "宽度容得下三个字，够写一个全名，也够只按一个墨点。"
    $ fv_focus("syros", "neutral")
    syros "三日之后不来呢。"
    $ fv_focus("orion", "neutral")
    orion "状作废，案不缓，教会回收召唤。"
    "科斯塔斯低下头，抿了下嘴，很短，尾音落在匣盖上。"
    $ fv_focus("syros", "neutral")
    syros "圣王算得比我快。"
    syros "一个墨点，换一城仓簿，外加三日。"
    syros "这价钱，我十一年前就该开出来。"
    $ fv_focus("orion", "neutral")
    orion "教会不做买卖，只做需要的安排。"
    $ fv_focus("syros", "neutral")
    syros "我懂。"
    "他抱紧契约匣，匣角顶进胸口，缺了半边的左耳压下去半寸。"
    syros "在我落笔之前，有一句话要听清楚。"
    syros "赦的是我，还是连尼基塔斯一起赦。"
    "白狮没有立刻答，先抬手按了按胸前的圣徽。"
    $ fv_focus("orion", "neutral")
    orion "赦免状上只会有一个名字。"
    $ fv_focus("syros", "neutral")
    syros "那龙呢。"
    $ fv_focus("orion", "neutral")
    orion "龙在赦免状之外。"
    $ fv_focus("syros", "neutral")
    syros "你们把状子抬进来，就只写了我的名字。"
    "白狮向前半步，绶带的银线在灯下亮了一下。"
    $ fv_focus("orion", "neutral")
    orion "教会需要的不止一份状子。"
    orion "教会不杀召唤者。"
    orion "教会回收召唤。"
    "厅内静了两息，灯芯爆了一下，油面上荡开细纹。"
    $ fv_focus("syros", "neutral")
    syros "回收是什么写法。"
    $ fv_focus("orion", "neutral")
    orion "龙由教会收押，名录圣所，阵归教会封存。"
    orion "你亲手签押，交出他。"
    "科斯塔斯把契约匣抱得更紧，指节压在匣盖的铜环上。"
    "铜环上刻着七道相扣的环刻，指腹贴着第二道环的缺口，那里磨得最亮。"
    $ fv_focus("syros", "neutral")
    syros "龙不是教会的东西。"
    "他抬起头，眼下反噬纹在烛火里深了一道。"
    syros "龙是我叫来的，叫来那天，围城第十一年，冬月初一。"
    syros "我开阵，他应约，契皮上按的是我的血。"
    syros "这笔账教会一本都没记过。"
    $ fv_focus("orion", "neutral")
    orion "本王记的就是这一本。"
    "白狮俯身，把赦免状又向前推了半掌，直到纸角碰到铁栏。"
    orion "签与不签，本王等你三日。"
    orion "三日过，赦免状作废，状上空着的名字也作废。"
    "宣状官在旁翻开册页，戴戒的爪停在行首。"
    fv_spk_003 "圣王，依律当庭具结，或当庭收押。"
    orion "本王说，缓议三日。"
    "宣状官的声音停在半句上，合册，退半步。"
    "退的半步正好踩在他先前站的位置上，鞋尖对齐了石缝。"
    "录事提笔，在册页上先写下日期，笔尖悬着等落判语。"
    # 回读：ch04 是否读毕全文，在此影响他对末行小字的留意（读毕 / 跳过小字两路径可见不同一句）
    # ROUND3 recall-flag_ch04_A_read_full
    if flag_ch04_A_read_full:
        "当初在配给簿前读毕全文才签，此刻提笔之前，先把末行小字又核了一遍。"
    elif flag_ch04_B_skip_small:
        "当初跳过末行小字直接签押，此刻目光从那行字上滑过去，直接落到具结位置。"
    if wire_auto:
        $ flag_ch08_A_答应容我三日 = True
    else:
        menu:
            "答应容我三日":
                $ flag_ch08_A_答应容我三日 = True
                jump vn5_ch08_a
            "当庭拒签":
                $ flag_ch08_B_当庭拒签 = True
                jump vn5_ch08_b
            "求教会先替狐国挡债主":
                $ flag_ch08_C_求教会先替狐 = True
                jump vn5_ch08_c
    jump vn5_ch09

label vn5_ch08_a:
    $ flag_ch08_A_答应容我三日 = True
    jump vn5_ch09

label vn5_ch08_b:
    $ flag_ch08_B_当庭拒签 = True
    jump vn5_ch09

label vn5_ch08_c:
    $ flag_ch08_C_求教会先替狐 = True
    jump vn5_ch09

# ---------- Ch09 ----------
label vn5_ch09:
    $ fv_bgm("suspense")
    scene bg vn5_007
    # CG: cg_vn5_ch09_01
    $ fv_focus("syros", "neutral")
    "故纸房的灯只剩一盏，油面已经矮过铜托半指。"
    call vn5_cg_mount_cg09  # CG 挂载: cg09
    "案上摞着三册账，最上面一本是配给簿，边角磨出了毛边。"
    "科斯塔斯把配给簿摊在案上，页脚按了一个墨点，墨还没干透。"
    "门外脚步很沉，落地不散，一步压着一步。"
    "偏殿的窗只留一条缝，风从缝里挤进来，灯焰歪了歪才立直。"
    "窗缝里带着正殿的烛气味，混着石阶上的湿灰味。"
    "正殿方向还有人在收拾庭审的卷宗，木匣磕在石阶上响了一声，随后静了。"
    "庭录上那四个字他背得出，缓议三日，落印的红还没干。"
    "他先抿住嘴，才把契约匣抱到胸前。"
    "匣角的铜扣缺一枚铆钉，开合要错半分角度，指痕磨在扣鼻内侧。"
    "案角还压着庭审那日带回的席帖抄底，字迹淡得只剩行距。"
    "他把抄底抽出来，对着灯照了一遍，又塞回册底。"
    $ fv_focus("orion", "neutral")
    orion "召唤者，教会需要与你单独谈一笔账。"
    $ fv_focus("syros", "neutral")
    syros "圣王夜里来故纸房，这账不上簿。"
    $ fv_focus("orion", "serious")
    orion "不上簿的账最干净。"
    "塞奥多罗斯把权杖立在门边，自己走进来，绶带垂在白金圣甲上没有一点褶。"
    "他站定的位置离案三步，影子压住半张账册。"
    "他扫了一眼案上的配给簿，没有伸手。"
    $ fv_focus("orion", "confident")
    orion "围城三个月，你的簿子记了多少条龙字。"
    $ fv_focus("syros", "serious")
    syros "七条，五条销了，两条结不清。"
    $ fv_focus("orion", "neutral")
    orion "结不清的，教会来结。"
    $ fv_focus("syros", "confident")
    syros "教会结账，走什么科目。"
    $ fv_focus("orion", "neutral")
    orion "白庭今夜定不了你的罪，这比定罪更糟。"
    $ fv_focus("syros", "neutral")
    syros "缓议三日，是圣王给的。"
    $ fv_focus("orion", "neutral")
    orion "王座可以容忍罪，不能容忍不确定。"
    "科斯塔斯翻账的手停在页角，指腹压住那个墨点，多压了一息。"
    "墨点在指腹下洇开一小圈，他把手指挪开，纸面留下一个浅印。"
    $ fv_focus("syros", "neutral")
    syros "我算过，尼基塔斯这条不在教会的科目里。"
    $ fv_focus("orion", "neutral")
    orion "本王今日换一个科目，封圣。"
    "灯芯爆了一下，油面又矮了一线。"
    orion "圣兽入教籍，受膏，受名，受香火。"
    orion "他头顶的名字由教会来写，比你那张契约写得久。"
    $ fv_focus("syros", "neutral")
    syros "他的名字，他自己认。"
    $ fv_focus("orion", "neutral")
    orion "教会写下的名字，比本人认的久。"
    "科斯塔斯把契约匣抱得更紧，木角硌进胸口的旧袍里。"
    $ fv_focus("syros", "neutral")
    syros "契约上有我按的墨点，十一年的墨点。"
    $ fv_focus("orion", "neutral")
    orion "墨会褪，教籍不会。"
    "塞奥多罗斯抬手，指腹按住胸前的圣徽，按了一下才放下。"
    orion "教会需要一头受膏的龙，站在城墙缺口上。"
    $ fv_focus("syros", "neutral")
    syros "城墙缺口，他自己站了三个月，没收过香火钱。"
    $ fv_focus("orion", "neutral")
    orion "没收钱，所以教会更要给。"
    "科斯塔斯听见自己先出了声，压得很低，低到灯焰都没晃。"
    $ fv_focus("syros", "neutral")
    syros "圣王的意思，是把尼基塔斯交出去。"
    $ fv_focus("orion", "neutral")
    orion "是把龙交给教会，交给不是交出，是归位。"
    $ fv_focus("syros", "neutral")
    syros "它不是东西。"
    "塞奥多罗斯没有接这句，把权杖在门边靠稳了。"
    $ fv_focus("orion", "neutral")
    orion "在教会的册子上，入籍的都记物件一栏。"
    $ fv_focus("syros", "neutral")
    syros "册子是死的。"
    $ fv_focus("orion", "neutral")
    orion "册子比人守规矩。"
    "案上墨点干透了，颜色沉下去，比周围纸面深一圈。"
    "科斯塔斯翻回簿子第一页，翻页的手很稳，稳得过了头。"
    $ fv_focus("syros", "neutral")
    syros "第一页记着定金，半袋盐，两把钝刀。"
    syros "教会拿什么接得上。"
    $ fv_focus("orion", "neutral")
    orion "拿赦免状。"
    "塞奥多罗斯从绶带内侧抽出一卷文书，封蜡是白的，立在案上没有推过来。"
    orion "城破以来，召厄者名下该清的账，教会一并赦。"
    $ fv_focus("syros", "neutral")
    syros "连我这条命一起记进去。"
    $ fv_focus("orion", "neutral")
    orion "记进去，才能销干净。"
    "科斯塔斯的爪尖抵住契约匣的锁扣，抵了很久，没有掀开。"
    $ fv_focus("syros", "neutral")
    syros "赦一笔账，换一头龙，圣王的秤不平。"
    $ fv_focus("orion", "neutral")
    orion "秤在教会手里，平不平教会说了算。"
    $ fv_focus("syros", "neutral")
    syros "我核一晚上的账，圣王等得起么。"
    $ fv_focus("orion", "neutral")
    orion "教会等了三百年，不差一夜。"
    "灯油见了底，火苗贴着铜托矮下去，屋里只剩两个影子压在账册上。"
    "塞奥多罗斯把白庭今夜的庭录卷起，掖进绶带内侧，卷得很紧。"
    orion "缓议三日，三日之后，本王来收答复。"
    orion "明日谷雨祭前，本王先听你的数目。"
    "塞奥多罗斯取回门边的权杖，杖尖点了一下门槛，出门。"
    "脚步声沉下去，一步是一步，到走廊尽头才散。"
    "科斯塔斯呵了口气，抹净匣面的浮灰，又对着铜扣看了一眼。"
    "铜扣里映出他自己的脸，眼下那道纹比早上深了半分。"
    "他把赦免状立着的封蜡拨了一下，蜡没碎。"
    "白蜡上压着教会的旧纹，纹路干净，没有一枚指印。"
    "他把配给簿合上，压回契的页角多按了一个墨点。"
    "两个墨点并排，一个干的，一个湿的。"
    "灯灭了。"
    $ fv_focus("syros", "neutral")
    "三更的梆子敲过，账房的窗纸透进一点灰白。"
    "灰白落在案角，照出昨夜按下的两枚墨点。"
    "科斯塔斯把第七册配给簿翻回第一页，指尖在页脚数墨点。"
    "数到第三个，他的手停了。"
    syros "少一个。"
    "他把册子举到灯前，凑近看那页角，纸纤维起了毛。"
    syros "有人揭过页。"
    "他把册子放平，抽出一张素笺覆在上面，用镇纸压住。"
    "镇纸压下去之前，他对着纸茬看了三息，毛边朝外，茬口是新的。"
    "小炉上的水开了，壶盖响了两声。"
    "他起身倒茶，杯沿磕在壶嘴上，磕出一道旧豁口对旧豁口的声音。"
    "走廊尽头传来杖尖点地的声，一下，又一下。"
    $ fv_focus("orion", "neutral")
    "门没敲，塞奥多罗斯侧身进来，绶带在肩上纹丝不动。"
    "他手里的烛台没点，白庭的走廊只留值夜的灯。"
    orion "召唤者，本王数过你的灯，三夜没熄。"
    $ fv_focus("syros", "neutral")
    syros "账要结清，圣王。"
    "塞奥多罗斯把袖中一卷牛皮纸抽出来，在账案上摊开。"
    "图上墨线纵横，几处山口用朱砂点过，最里一圈圈着一个洼地。"
    "纸边卷着，摊开时自己又拱起来半寸。"
    $ fv_focus("orion", "neutral")
    orion "龙巢的方位，三百年来教会只描出这一张。"
    "他伸手抚平图面一道折痕，掌根压过去，压得很慢。"
    "科斯塔斯把茶杯放下来，杯底落在图角上。"
    "杯里的热气漫上来，图角那片朱砂洇湿了一点。"
    orion "本王要它铺平。"
    $ fv_focus("syros", "neutral")
    syros "纸受潮，墨会走。"
    "塞奥多罗斯的手停在图心那个洼地上方，没有落下。"
    $ fv_focus("orion", "neutral")
    orion "本王读过你的配给簿。"
    $ fv_focus("syros", "neutral")
    syros "数目有错，我认。"
    $ fv_focus("orion", "neutral")
    orion "数目没错，错在页脚。"
    "他把手指从洼地上收回来，按在自己胸前的圣徽上。"
    orion "描图的人死在围城第三年，只他一人到过山口。"
    $ fv_focus("syros", "neutral")
    syros "与我何干。"
    $ fv_focus("orion", "neutral")
    orion "教会需要一张能铺平的图。"
    "他把契约匣往怀里拢了拢，匣角铜扣硌进前襟。"
    $ fv_focus("syros", "neutral")
    syros "我算过。"
    $ fv_focus("orion", "neutral")
    orion "算过什么。"
    $ fv_focus("syros", "neutral")
    syros "这张图铺平，要压四角。"
    "他用另一只手把第二只茶杯推过案面，停在图的另一角。"
    "两只杯子压住对角，图纸中间仍旧拱着一道脊。"
    $ fv_focus("orion", "neutral")
    orion "还有两角。"
    $ fv_focus("syros", "neutral")
    syros "你一只手，我一只手，就平了。"
    "塞奥多罗斯没接这句话，权杖靠在门边，他两手都空着。"
    "炉上的水又开了，壶盖响。"
    "科斯塔斯看了一眼那只空杯，没有再倒。"
    "图心的洼地被灯焰照着，朱砂一圈泛着暗红。"
    $ fv_focus("orion", "neutral")
    orion "龙在洼地底下过冬，人看不见，兽能闻见。"
    $ fv_focus("syros", "neutral")
    syros "闻见什么。"
    $ fv_focus("orion", "neutral")
    orion "硫。"
    "科斯塔斯把怀里的匣子抱紧了一分，左耳缺口的边缘动了动。"
    $ fv_focus("syros", "neutral")
    syros "硫我认得，城破前西墙底下也烧过。"
    $ fv_focus("orion", "neutral")
    orion "烧过的是人。"
    "灯焰矮下去一截，两人都没去挑灯芯。"
    "图纸中间那道拱脊还在，两只杯子各自压着一角。"
    $ fv_focus("syros", "neutral")
    syros "圣王要我做什么，把话说平了。"
    $ fv_focus("orion", "neutral")
    orion "本王要你领路。"
    $ fv_focus("syros", "neutral")
    syros "路钱怎么算。"
    "塞奥多罗斯把手按回图上，指尖点在那圈朱砂上。"
    $ fv_focus("orion", "neutral")
    orion "教会出赦免状，本王亲手签。"
    "科斯塔斯低头看案上的赦免状，封蜡完好，立着没动。"
    "他伸手把案角那杯凉茶端起来，喝了一口，又放下。"
    "杯底落回图角，压得比先前更实了一分。"
    "科斯塔斯把契约匣从怀里挪出来，放在图旁。"
    "匣面铜扣磨得发亮，他没开，手指在扣上停了停。"
    $ fv_focus("syros", "neutral")
    syros "赦免状上写什么名目。"
    $ fv_focus("orion", "neutral")
    orion "教会需要一名熟悉地脉的引路人。"
    $ fv_focus("syros", "neutral")
    syros "不写召厄者。"
    $ fv_focus("orion", "neutral")
    orion "名目由本王定。"
    "塞奥多罗斯把赦免状往栏前推了半寸，封蜡在灯下泛着暗红。"
    "科斯塔斯盯着那半寸，尾巴垂着，尾尖一下没动。"
    $ fv_focus("syros", "neutral")
    syros "教会要的东西，从来没白要过。"
    "塞奥多罗斯从袖中又抽出一页文书，纸上只留一个空白的名字栏。"
    $ fv_focus("orion", "neutral")
    orion "猎龙令，名字栏还空着。"
    $ fv_focus("syros", "neutral")
    syros "空着好。"
    syros "空栏填谁，谁就得走这一趟。"
    "那页纸在灯下停了两息，又被收回袖中，边角压得很平。"
    "名栏空着，栏边墨槽未干，镇纸在纸角留了一道压痕。"
    "科斯塔斯的视线跟着那页纸收进袖口，收到底才挪开。"
    $ fv_focus("orion", "neutral")
    orion "本王要一条路，不别的东西。"
    $ fv_focus("syros", "neutral")
    syros "路走到一半，你压住声音说话的时候，路还算不算我的。"
    "塞奥多罗斯没答，抬手抚了一下绶带的褶。"
    "褶是平的，他还是从头抚到尾。"
    $ fv_focus("orion", "neutral")
    orion "途中处置之权归本王。"
    $ fv_focus("syros", "neutral")
    syros "那我不去。"
    "科斯塔斯把契约匣抱回怀里，抱得比先前紧。"
    "他绷住脸，才敢接着出声。"
    syros "我算过，第九年跟着教会走的那批，账面上一个都没销干净。"
    $ fv_focus("orion", "neutral")
    orion "名册有误的，本王改。"
    $ fv_focus("syros", "neutral")
    syros "名册没错。"
    "灯芯哔了一声，两人都没动。"
    "塞奥多罗斯的手指按在圣徽上，按了三息，才松开。"
    $ fv_focus("orion", "neutral")
    orion "你要什么。"
    $ fv_focus("syros", "neutral")
    syros "处置之权划一半给我，走到哪一步，划到哪一步。"
    "塞奥多罗斯站起来，权杖在身侧立直，杖头落地没出声。"
    "他低头看那圈朱砂，看了很久。"
    $ fv_focus("orion", "neutral")
    orion "杀人之权，教会不给。"
    $ fv_focus("syros", "neutral")
    syros "我没要杀人的权。"
    syros "我要把人拦下的权。"
    "科斯塔斯把匣子转了半圈，铜扣朝外，推到两人中间。"
    syros "拦下了之后怎么发落，走一步，记一笔，两颗印都落。"
    $ fv_focus("orion", "neutral")
    orion "本王签押之地只有祭坛。"
    $ fv_focus("syros", "neutral")
    syros "那就带着印走。"
    "塞奥多罗斯抬手止住科斯塔斯还没出口的下一句。"
    "他俯身，从袖中取出一枚小印，放在契约匣上。"
    "印面朝下，是白金的，边缘刻着教会旧纹。"
    $ fv_focus("orion", "neutral")
    orion "此印可行拦人之权，不可行杀罚。"
    orion "用过一次，印面留痕，教会录档。"
    "科斯塔斯没伸手，先呵了口气在铜镜上，擦净，照了照那枚印。"
    "镜里的印很亮，他自己的反噬纹很深。"
    $ fv_focus("syros", "neutral")
    syros "录档给谁看。"
    $ fv_focus("orion", "neutral")
    orion "给本王。"
    $ fv_focus("syros", "neutral")
    syros "你死了给谁看。"
    "塞奥多罗斯直起身，没答，把赦免状又推近半寸。"
    "封蜡的角磕在图纸边上，停住。"
    syros "行。印我收，状子走完再签。"
    $ fv_focus("orion", "neutral")
    orion "签名目要现在落。"
    $ fv_focus("syros", "neutral")
    syros "那先写引路人。"
    syros "写完我核对字数。"
    "塞奥多罗斯取笔，蘸墨，在赦免状上落了三个字。"
    "科斯塔斯凑近，一个字一个字地看，看到第三个才点头。"
    "他伸手取那枚印，指尖碰到印身，先缩了一下，再拿起来。"
    "印收进契约匣，匣子抱回怀里。"
    "茶杯还压在图角，凉透的水面映着灯，纹丝不动。"
    "印身凉，压进掌心没多久就回暖了。"
    "科斯塔斯把契约匣的铜扣拨上，又拨开，验了一眼印还在。"
    syros "引路人三个字，笔画我数过了。"
    syros "横竖都齐，没有添笔。"
    "塞奥多罗斯把笔搁回笔山，绶带的边垂下来，扫过桌面。"
    $ fv_focus("orion", "neutral")
    orion "字落了，印也收了。"
    orion "接下来，本王要听核账的规矩。"
    "科斯塔斯的尾巴在椅腿边绕了半圈，停住。"
    "他把契约匣往怀里又搂紧一分，指节压在匣盖的棱上。"
    $ fv_focus("syros", "neutral")
    syros "规矩就一条。"
    syros "账页归我翻，翻到哪页，印盖到哪页。"
    syros "页脚的墨点是我按的，按一个，销一笔。"
    $ fv_focus("orion", "neutral")
    orion "教会的书记官要坐在你侧后。"
    $ fv_focus("syros", "neutral")
    syros "坐可以。"
    syros "手不能过我的肘。"
    "塞奥多罗斯淡蓝的眼落在那只压着匣棱的手上，看了两息。"
    $ fv_focus("orion", "neutral")
    orion "记录可以，触碰不行。"
    orion "这条写进卷宗。"
    "他抬手，指腹按在胸前的圣徽上，停了一停。"
    orion "核账从哪一册起。"
    "科斯塔斯报账式的声调接上来，句子放平。"
    $ fv_focus("syros", "neutral")
    syros "围城第九年的配给簿起。"
    syros "然后是箭册。"
    syros "箭册末页缺角，缺口是旧的，我说在前头。"
    $ fv_focus("orion", "neutral")
    orion "缺角记档，不算污账。"
    $ fv_focus("syros", "neutral")
    syros "话是这么说。"
    syros "可纸缺一角，后头补的数就得多核一遍。"
    "他打开匣盖，取出一册边角磨损的簿子，摆在桌面，推到灯光下。"
    "灯芯偏了，他伸手把灯座扶正，光重新铺满纸面。"
    $ fv_focus("orion", "neutral")
    orion "今夜就翻。"
    orion "书记官在外间候着，传他进来。"
    "科斯塔斯先把簿子拉回自己面前，压了一只手掌在封皮上。"
    $ fv_focus("syros", "neutral")
    syros "传可以。"
    syros "我先翻第一页，你看着，看懂我的点法。"
    syros "看不懂，人进来也是白坐。"
    "塞奥多罗斯坐下，坐姿端正，白金甲的肩缘停在桌沿上方，没有碰倒任何东西。"
    $ fv_focus("orion", "neutral")
    orion "本王看着。"
    "科斯塔斯翻开第一页，指腹贴着行末，一格格点下去。"
    "点到页脚，他蘸墨，在角落按下一枚小小的墨点。"
    $ fv_focus("syros", "neutral")
    syros "一个点，一笔结清。"
    syros "第二页起，数目接得上接不上，我念给你听。"
    "他翻页，指背推着纸角，纸声很轻。"
    syros "谷仓三座，存麦四百二十石。"
    syros "去岁损耗十七石，账上写了，我核过仓底的数。"
    $ fv_focus("orion", "neutral")
    orion "接着念。"
    $ fv_focus("syros", "neutral")
    syros "盐二窖，人份配给，一旬一轮。"
    syros "第九年冬，轮次少了一轮。"
    "塞奥多罗斯的指尖在圣徽上又按了一下。"
    $ fv_focus("orion", "neutral")
    orion "少的那一轮，记在谁名下。"
    $ fv_focus("syros", "neutral")
    syros "记在城里，不记在任何人名下。"
    syros "配给簿上只写了两个字，均减。"
    $ fv_focus("orion", "neutral")
    orion "均减是教会的令。"
    $ fv_focus("syros", "neutral")
    syros "令是令。"
    syros "账是账。"
    syros "账上少了一轮，就得有一轮的去处。"
    "他把簿子转了半圈，纸面朝向塞奥多罗斯，指腹停在那一行。"
    "灯焰跳了一下，影子在纸面上晃过去又回来。"
    $ fv_focus("orion", "neutral")
    orion "去处若查不到，这一轮算悬账。"
    $ fv_focus("syros", "neutral")
    syros "悬账挂尾，不销点。"
    syros "我算过，挂尾的悬账如今一共四笔。"
    syros "这一轮是头一笔。"
    "塞奥多罗斯看那行字，看了足有三息，才把簿子转回去。"
    $ fv_focus("orion", "neutral")
    orion "念下一页。"
    "科斯塔斯收手，呵了口气，用袖口抹了抹簿面浮尘。"
    $ fv_focus("syros", "neutral")
    syros "下一页是箭册的开头。"
    syros "箭册数字粗，我念得也粗。"
    syros "粗处你多担待。"
    $ fv_focus("orion", "neutral")
    orion "粗细由账定，不由人担待。"
    "科斯塔斯抿了下嘴，很短，才把箭册从匣里取出来。"
    "册子的右下角缺了一小块，纸茬发黄，是旧伤。"
    "他把缺口朝上摆正，指尖先在缺口边停了一停。"
    $ fv_focus("syros", "neutral")
    syros "缺口后头的数，今晚多核一遍。"
    syros "你坐好，别催。"
    "灯焰稳定下来，纸面白得很实。"
    "他翻开箭册第一页，指腹落在行首。"
    "第一页是三年前的箭目，一笔一笔往后翻。"
    "他念数的声音不高，一个数一顿，一个数一个数落下去。"
    syros "麻杆箭，头一批，一千二。"
    syros "铁头箭，八百，入库折了十一支。"
    "折数那一行的页脚有一个墨点，指腹大的圆。"
    "塞奥多罗斯坐在灯影外，权杖立在身侧，手搭在杖首上没动。"
    $ fv_focus("orion", "neutral")
    orion "折十一支，折在何处。"
    $ fv_focus("syros", "neutral")
    syros "库房西角漏雨。"
    syros "雨季那年，檐口塌了半边。"
    syros "账上记了，修檐的工钱另册。"
    "他翻到下一页，纸声很轻。"
    "塞奥多罗斯的耳尖朝前偏了一点，尾梢压在椅腿边，纹丝不动。"
    $ fv_focus("orion", "neutral")
    orion "另册如今在何处。"
    $ fv_focus("syros", "neutral")
    syros "烧了。"
    syros "围城第三年冬天，柴不够。"
    syros "账都接得上，你放心。"
    "话说到一半，他自己停住，把册子往灯下挪了半寸。"
    "灯焰晃了一下，他伸手拢住灯罩，等焰立直才继续。"
    $ fv_focus("orion", "neutral")
    orion "本王没有问柴。"
    orion "本王问的是，接不接得上。"
    $ fv_focus("syros", "neutral")
    syros "接得上。"
    syros "缺口的页，我背得出。"
    "他翻到有缺口的那页，纸茬在灯下发黄，边上一行数字浅了一半。"
    "他把那行念了，念完又念，第二遍慢了一半。"
    syros "你数着，别对嘴型。"
    "塞奥多罗斯没应声，指头在圣徽上按了一下。"
    "第二遍念完，科斯塔斯在页脚按下一个墨点，按得很正。"
    syros "对上了。"
    syros "当年凑这批箭，库底刮得只剩铜皮。"
    syros "刮铜皮那晚，册子也在这张桌上。"
    "他说完才想起这张桌不是那张桌，手在册面上停了停。"
    "塞奥多罗斯的耳朵又偏过来一点。"
    $ fv_focus("orion", "neutral")
    orion "那年刮铜皮的，共几人。"
    $ fv_focus("syros", "neutral")
    syros "三个。"
    syros "一个守库，一个刮皮，一个记账。"
    syros "守库的没熬过那个冬天。"
    $ fv_focus("orion", "neutral")
    orion "名字。"
    $ fv_focus("syros", "neutral")
    syros "名字销了。"
    syros "账上不留名字，只留数目。"
    "他把箭册合到一半，又停住，翻回去核对页脚墨点。"
    "核对完，才真正合上，缺角朝外摆回匣边。"
    "匣盖没盖，他还留着下一本的位置。"
    $ fv_focus("orion", "neutral")
    orion "缺口后的数，你多核了几遍。"
    $ fv_focus("syros", "neutral")
    syros "三遍。"
    syros "今晚再一遍，就四遍。"
    "他把契约匣往怀里拢了半寸，册子贴着匣脊放。"
    "灯油烧下去一指，灯焰矮了。"
    "他起身剪了灯芯，火苗重新立起，影子在墙上短了一截。"
    syros "下一本是配给簿。"
    syros "簿子厚，念起来久。"
    $ fv_focus("orion", "neutral")
    orion "久由本王来坐。"
    "科斯塔斯把配给簿抱过来，翻第一页之前停了手。"
    "他的视线落回案上那张没铺平的图，中间那道拱脊还立着。"
    "两只茶杯各压一角，第三角空着，第四角压着赦免状的封蜡。"
    orion "路的事，本王只要一句。"
    orion "头一程，从哪个山口进。"
    if wire_auto:
        $ flag_ch09_A_谎报龙巢在北 = True
    else:
        menu:
            "谎报龙巢在北":
                $ flag_ch09_A_谎报龙巢在北 = True
                jump vn5_ch09_a
            "交出真方位":
                $ flag_ch09_B_交出真方位 = True
                jump vn5_ch09_b
            "起身告退":
                $ flag_ch09_C_起身告退 = True
                jump vn5_ch09_c
    jump vn5_ch10

label vn5_ch09_a:
    $ flag_ch09_A_谎报龙巢在北 = True
    jump vn5_ch10

label vn5_ch09_b:
    $ flag_ch09_B_交出真方位 = True
    jump vn5_ch10

label vn5_ch09_c:
    $ flag_ch09_C_起身告退 = True
    jump vn5_ch10

# ---------- Ch10 ----------
label vn5_ch10:
    $ fv_bgm("investigate")
    scene bg vn5_008
    # CG: cg_vn5_ch10_01
    $ fv_focus("syros", "neutral")
    "故纸房的窗纸破了一角，暮色从那个角进来，落在账册堆上。"
    call vn5_cg_mount_cg10  # CG 挂载: cg10
    "故纸房里堆着三架废册，最底下那架受过潮，纸页粘成了砖。"
    "科斯塔斯把契约匣放在膝上，左耳缺口的边缘沾着灰。"
    "他翻到配给簿第九年春的那一页，指头停在一处墨迹上。"
    "数目对得上，可页脚少了他自己的墨点。"
    $ fv_focus("syros", "serious")
    "他把那一页折了个小角，又抚平，折痕留在了纸上。"
    "案头的烛芯偏了，火光把契约匣的影子拉长到墙根。"
    "烛油顺着蜡身淌下来，在碟子里积了小半圈。"
    "门外有爪刮过门槛的声音，很慢，一下，又一下。"
    "科斯塔斯先把汤勺从账册边抽出来，塞进怀里，再抬头。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯弯身进门，角尖擦着门框，黑鳞上落了巷子里的浮土。"
    "他袍角带进来的冷气贴着地面走，烛火朝一侧歪了歪。"
    pyros "故纸房。你把我的债藏在一堆要烂的纸里。"
    "他先不看账册，鼻端朝屋里空气动了两下，才在对面坐下，尾从案底绕出来一圈。"
    $ fv_focus("pyros", "serious")
    pyros "墨是新的，灰是旧的，这屋子三天下过一次雨，你数过。"
    $ fv_focus("syros", "neutral")
    syros "我算过。"
    "契约匣往胸前收了半寸。"
    $ fv_focus("syros", "serious")
    syros "第九年春，仓存四千一百石，损三十七石，账目接得上。"
    $ fv_focus("pyros", "confident")
    pyros "我验账先翻最容易造假的那本。"
    "爪尖从袍袖里探出来，按住箭册，往上推了半掌。"
    "他翻页不用指腹，用爪尖侧面，纸响得很轻。"
    $ fv_focus("pyros", "neutral")
    pyros "围城第五月起，箭册补了四次，每次都补在雨天。"
    $ fv_focus("syros", "confident")
    syros "雨天损耗最大，补得勤是常理。"
    $ fv_focus("pyros", "neutral")
    pyros "常理不会连雨天都挑在同一名书手当值的日子。"
    "科斯塔斯的手停在半空，落回簿页，在页脚按下一个墨点。"
    "尼基塔斯看着那个墨点，竖瞳缩了缩，又松开。"
    pyros "你还留着那把勺子。"
    "科斯塔斯的爪先按住怀口，才出声。"
    $ fv_focus("syros", "neutral")
    syros "城仓的旧物，销不了账，我记在私册上。"
    "尼基塔斯伸爪，掌心朝上。"
    "科斯塔斯看了看那只爪，又看了看他自己的怀口，把木勺掏出来，放上去，指头多压了一息才松。"
    "尼基塔斯把勺凑到鼻端，从勺柄闻到勺底，闻得很慢。"
    $ fv_focus("pyros", "neutral")
    pyros "第七年配给汤的底味，第九年只闻得到霉。"
    "他把勺搁回案上，勺柄朝向科斯塔斯那一侧。"
    pyros "这屋子欠你的，比这册子上记的多。"
    $ fv_focus("syros", "neutral")
    syros "债走账，不走别的。"
    $ fv_focus("pyros", "neutral")
    pyros "那你抱着匣子做什么。"
    "科斯塔斯抿了下嘴，很短，才敢把声音放出来。"
    $ fv_focus("syros", "neutral")
    syros "匣子要交接，我说过。"
    $ fv_focus("pyros", "neutral")
    pyros "你说过三次，三次都在我提城里的死数之后。"
    "科斯塔斯把匣子又抱紧了些，抱到木角硌进旧袍的褶里。"
    "窗纸那角透进来的暮色暗了一层，屋里的灰浮在光里。"
    "灰在光柱里转，转得比屋外巷子的脚步声慢。"
    pyros "青隘入夏头一月，病死了六十七人，你的簿子上记成疫耗四十一。"
    $ fv_focus("syros", "neutral")
    syros "四十一入官账，二十六入我私册，两头都接得上。"
    $ fv_focus("pyros", "neutral")
    pyros "接得上，算不平。"
    "尼基塔斯把箭册合上，推回原处，爪尖在封皮上停了一停。"
    pyros "你是被围城逼上簿房的，第九年才坐进仓里，那年冬天，饿死的比病死的多。"
    $ fv_focus("syros", "neutral")
    syros "粮册我背得出来，不必你念。"
    $ fv_focus("pyros", "neutral")
    pyros "我念的不是粮册。"
    "屋外巷子里有人挑水走过，扁担响了两声，远了。"
    "水桶磕了一下门框，泼出小半桶水，淌过门槛外的石阶。"
    "石阶上的水没往缝里渗，冻出了一层薄壳。"
    "科斯塔斯盯着案上那把旧木勺，勺底一层霉斑没擦。"
    $ fv_focus("syros", "neutral")
    syros "瘟疫那年，仓里发汤，一人一勺，轮到第九日就断了。"
    "他把这句说完，耳尖压了压，没接下去。"
    $ fv_focus("pyros", "neutral")
    pyros "所以你留勺。"
    $ fv_focus("syros", "neutral")
    syros "我留的是账。"
    $ fv_focus("pyros", "neutral")
    pyros "你留的是没腌透的东西，放着不管，只会更坏。"
    "科斯塔斯的尾巴在身后绷直了，又慢慢垂下来，尾尖的白色扫过地面。"
    "他呵了口气，在袖口的铜镜面上抹了抹，看了一眼，放下去。"
    $ fv_focus("syros", "neutral")
    syros "契约债未清，我不开口。"
    $ fv_focus("pyros", "neutral")
    pyros "今日清最后一笔，你自己念数。"
    "尼基塔斯把契约匣从他怀里取走，取的动作不快，科斯塔斯的指头松开时一根一根来。"
    "匣盖开了，契纸摊在两人中间，墨线在暮色里发暗。"
    "契纸边角有一道旧折，折口比匣内的其他纸都旧。"
    pyros "旧约一诺一抵，你还剩最后一诺，念吧。"
    "科斯塔斯的手悬在契纸上方，指尖离墨线半寸，停着。"
    "他抿了下嘴，比刚才停得久些，声音压得很低。"
    $ fv_focus("syros", "neutral")
    syros "我要许愿。"
    $ fv_focus("pyros", "neutral")
    pyros "讲价先讲价，许愿是许愿，你混着来。"
    $ fv_focus("syros", "neutral")
    syros "我算过，价讲不下来了。"
    "他把手收回，抱住自己的胳膊，怀里的温度没了，他抱得更紧。"
    syros "瘟疫退去。"
    "故纸房里只剩窗纸破角漏进来的风声。"
    "风从破角进来，掀了掀契纸的边，又放下。"
    "科斯塔斯用指腹压住纸边，压得很平。"
    syros "青隘的瘟疫，退去，从入夏这一月起。"
    "尼基塔斯的竖瞳缩成一线，黑鳞上的旧裂纹在暗色里显出来。"
    $ fv_focus("pyros", "neutral")
    pyros "再说一遍，我一诺一抵，念全了才算数。"
    $ fv_focus("syros", "neutral")
    syros "瘟疫退去，从此月起，青隘城内，病死止于六十七。"
    "科斯塔斯说到止于六十七时，指头在契纸页脚的位置虚按了一下，那里没有纸。"
    "尼基塔斯盯着他，尾尖从案底抽回，拖过地面，收进自己身侧。"
    $ fv_focus("pyros", "neutral")
    pyros "病退不去人身上，只去城上，你要认这一条。"
    $ fv_focus("syros", "neutral")
    syros "我认。"
    $ fv_focus("pyros", "neutral")
    pyros "病根出城，落进土里，土里的东西往后不归你管。"
    pyros "最后一条。"
    "尼基塔斯把爪收进袍袖，声音放得更慢。"
    pyros "你许这一愿，反噬从明日入你的账，我不替你平。"
    "科斯塔斯点头，点得很慢，左耳缺口的边缘颤了一下。"
    "他重新把契约匣抱回怀里，木角顶在旧袍的褶上，压出一道印。"
    "尼基塔斯把契纸折回匣里，扣上匣盖，扣鼻错开半分才咬合。"
    "他把匣子放回科斯塔斯膝上，爪尖在匣面上停了一息。"
    pyros "明日天亮动身，你跟着，别靠太近。"
    $ fv_focus("syros", "neutral")
    syros "我算过，半条街外，数窗正好。"
    "案上那把旧木勺，勺柄仍朝他这一侧，霉斑没擦。"
    "烛芯烧到了根，火苗矮下去，屋里的影子先合拢。"
    $ fv_focus("pyros", "neutral")
    "天刚亮，长街上的水汽还没散。"
    "街口的老槐枝上挂着一条白布，湿的，垂到檐口。"
    "白布是丧家的记号，一条布，记一户没了的人。"
    "白布下摆结了一层夜霜，霜化成水，一滴一滴砸在槐树根上。"
    "尼基塔斯赤足立在井口边，先俯身闻了闻井沿，再直起腰。"
    pyros "开窗的都还关着，好，病气睡在井里，味是死的。"
    "他抬爪按住井口的石栏，黑鳞沿指节裂开一道旧纹。"
    "石栏上冻着夜里的霜，爪掌压上去，霜化出一圈湿印。"
    "井里的味顺着鳞缝往上走，他尾巴垂在地上，尾尖压住了自己一道影子。"
    pyros "第一条街，收。"
    "他沿街往前走，步子慢，走十步停一停，鼻端朝两侧各闻一次。"
    "街口各家的檐下挂着白布，一条比一条旧。"
    "他走过前十步，那条湿白布上的水珠掉了两滴。"
    "每户门缝里的疫气被他从鳞缝里带进去，肩背的黑鳞泛出一层灰。"
    "鳞缝里透出几道暗纹，纹路顺着旧裂纹的走向发黑。"
    "收进鳞缝的疫气压成一层暗，狐跟在半条街外，抬起的手先收了回来，没再指下一户。"
    "半条街外，科斯塔斯抱着契约匣跟在墙根下。"
    "墙根的阴影盖到他胸口，他把匣子换了个方向抱。"
    "他不靠近，只数窗。"
    $ fv_focus("syros", "neutral")
    syros "南街，十六户，窗都关着。"
    "他在袖中藏的册子上按了一个墨点。"
    "尼基塔斯走到街尾，回头望了一眼，金眼竖瞳在晨光里缩成一线。"
    $ fv_focus("pyros", "neutral")
    pyros "你数窗做什么。"
    $ fv_focus("syros", "neutral")
    syros "你收一条街，我记一条街，开窗要等你走完整城。"
    $ fv_focus("pyros", "neutral")
    pyros "记得对，账目式的人。"
    "科斯塔斯的视线落在尼基塔斯的肩背上，停了两息。"
    $ fv_focus("syros", "neutral")
    syros "这会烧坏你的鳞。"
    $ fv_focus("pyros", "neutral")
    pyros "第二愿，账记你头上。"
    "科斯塔斯没再接话，把册子往怀里收了半寸。"
    "他转过身，继续往第二条街去。"
    $ fv_focus("pyros", "neutral")
    "第二条街有户人家贪暖，天没亮就推开了半扇窗。"
    "灰气从窗缝里漏出来，贴着墙根淌。"
    "尼基塔斯停在窗下，仰头看那半扇窗，尾巴在地上划了半圈。"
    pyros "我说了，走完整城才准开。"
    "窗内没人应声，窗后传来压着的咳。"
    "咳声一阵一阵，中间隔着数得清的停顿。"
    "他抬爪把灰气从窗缝里一股一股拢进鳞缝，爪尖没碰窗框。"
    "科斯塔斯在半条街外停下，数到第十七户。"
    $ fv_focus("syros", "neutral")
    syros "十七户，窗开了半扇，收了。"
    "他又按一个墨点，指尖在墨上多停了一息。"
    "墨点旁边记着户数，字挤得很小。"
    "尼基塔斯走完第二条街，鳞缝里的灰厚了一层，肩背的黑鳞色泽发乌。"
    "街口那条旧白布从绳结里褪出来，飘在街心。"
    "布落在青石上，盖住了一道旧车辙。"
    $ fv_focus("pyros", "neutral")
    pyros "灰得快，这城欠的账比你想的重。"
    $ fv_focus("syros", "neutral")
    syros "重多少。"
    $ fv_focus("pyros", "neutral")
    pyros "收到城北你再看，急什么。"
    "科斯塔斯把册子往袖里塞了半截，又抽出来。"
    $ fv_focus("syros", "neutral")
    syros "四十七街，四十街之后我跟你并排走。"
    $ fv_focus("pyros", "neutral")
    pyros "并排挡风，你在下风口走，闻得少些。"
    "科斯塔斯看了他一眼，换到了下风口那侧。"
    "第三条街窄，两侧的檐几乎相接。"
    "尼基塔斯的角几乎擦着檐口，他矮了半寸身量，走进巷子里。"
    "檐口滴水在他爪背上砸了一滴，水顺着鳞缝渗进去，没留痕。"
    "巷子深处有井，井沿结着薄霜化的水。"
    "井台边搁着一只木桶，桶底一圈干泥。"
    "他俯身闻井口，闻了很久，尾尖先动了。"
    pyros "这井味不对，病气底下压着别的味。"
    $ fv_focus("syros", "neutral")
    syros "什么味。"
    $ fv_focus("pyros", "neutral")
    pyros "铁锈，还有旧血，你要我一起收。"
    "科斯塔斯把契约匣抱得更紧，木角顶进旧袍的褶里。"
    $ fv_focus("syros", "neutral")
    syros "只收病，别的你不接。"
    $ fv_focus("pyros", "neutral")
    pyros "账目分明，好。"
    "他把铁锈味留在井里，只把疫气收进鳞缝，转身出巷。"
    "出巷时他的尾巴擦过井台，桶身晃了一下，没倒。"
    "巷口一户没关紧的门缝里漏出一线灰，他停步，侧头闻了闻。"
    pyros "这一户，病气最厚，我最后收它，压轴的总是最贵的。"
    "科斯塔斯在半条街外数窗，数到巷尾第三十一户，笔停了。"
    $ fv_focus("syros", "neutral")
    syros "你收一条街，鳞就灰一层，收到城北你还剩几层。"
    $ fv_focus("pyros", "neutral")
    pyros "我的账不用你算。"
    "科斯塔斯低头翻了下册子，才敢再出声。"
    $ fv_focus("syros", "neutral")
    syros "我算过，全城四十七街，你走到城北，反噬就该入我的账了。"
    $ fv_focus("pyros", "neutral")
    pyros "所以你数窗，替我盯着别户开窗。"
    $ fv_focus("syros", "neutral")
    syros "对，我不催你。"
    "第四条街走了一半，日头升到檐口，街面开始有人隔着门缝张望。"
    "门缝后的眼睛跟着他移动，他走一步，那道缝就窄一分。"
    "尼基塔斯不停步，鳞缝继续收灰，长尾在地上拖出一线浅痕。"
    "科斯塔斯数到第三十九户，在册页脚按了今日第五个墨点。"
    syros "南四街过半，窗还都关着。"
    $ fv_focus("pyros", "neutral")
    pyros "窗关得好，人忍得住，病就走得快。"
    "街面静下来，只剩檐口滴水的声音，一滴一滴数得清。"
    "科斯塔斯跟着那声音数自己的步子，四十步一页。"
    "他走到街口，停步，鼻端朝城北方向闻了一次，竖瞳动了动。"
    pyros "城北的味最陈，压了不止一个谷雨，我在那里要多停。"
    $ fv_focus("syros", "neutral")
    syros "多停多久。"
    $ fv_focus("pyros", "neutral")
    pyros "停到你数完第四十七街。"
    "科斯塔斯把册子翻回第一页，页脚五个墨点排成一列。"
    "他把契约匣换到左臂抱着，右手捏住炭笔。"
    $ fv_focus("syros", "neutral")
    syros "那我从四十街开始跟你，你走慢些。"
    $ fv_focus("pyros", "neutral")
    pyros "我从来的第一天就走得慢。"
    "尼基塔斯抬步往北，鳞缝里的灰又沉了一层，长街在他身后合上门缝。"
    "科斯塔斯站在半条街外，先数窗，再按墨点。"
    "第四十户的窗关得最紧，窗后一线灰气贴着窗纸渗出来。"
    "他抬手朝前指了一下。"
    $ fv_focus("syros", "neutral")
    syros "四十户，漏气了。"
    "窗后有人影动了一下，随即缩回去。"
    "尼基塔斯没有回头，只把尾巴摆向那一侧。"
    "灰气顺着尾尖的鳞缝被引过去，收进他背上的裂纹里。"
    $ fv_focus("pyros", "neutral")
    pyros "看见了，数你的窗，别替我指路。"
    "科斯塔斯收回手，在页脚按下第六个墨点，墨点比前五个都大。"
    "长街向北延伸，两个人的影子隔着半条街，一前一后压在青石上。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯在街口停了半步，鼻端先动，才迈出下一步。"
    "风从北面过来，带着灶灰和一点潮木头味。"
    pyros "第三十七户烧的是湿柴，省炭省到烟气里去了。"
    "科斯塔斯落后他七步，契约匣抱在胸前，指腹压着匣盖的铜扣。"
    $ fv_focus("syros", "serious")
    $ fv_focus("syros", "neutral")
    syros "三十七户到三十九户，账上炭例都是减半。"
    "尼基塔斯竖瞳扫过窗纸上的破洞，尾巴尖在青石上拖出一道浅痕。"
    "他没有接话，继续往北走，鳞缝里的灰气随步伐一收一放。"
    "科斯塔斯低头翻册子，翻到页脚，指尖悬在墨点上没按下去。"
    syros "第四十户的窗纸是新糊的。"
    "街边一个酒客靠墙坐着，碗沿豁了口，闻到风里的味道，把头埋得更低。"
    "尼基塔斯从酒客面前过，赤足的爪掌没有出声。"
    "灰气从三十九户的窗缝渗出来，贴着瓦檐爬，爬到半空就散了。"
    $ fv_focus("pyros", "neutral")
    pyros "散得这么快，这街的气口不止一处。"
    "科斯塔斯快走两步跟上，左耳烧缺的那半边压向风来的方向。"
    $ fv_focus("syros", "neutral")
    syros "我算过，四十户往北，还有十一户接得上。"
    "尼基塔斯终于侧过头，金眼落在科斯塔斯怀里的匣子上。"
    $ fv_focus("pyros", "neutral")
    pyros "你抱它抱了一路，匣子比你先累。"
    "科斯塔斯的手臂收得更紧，指节在匣盖上发白。"
    "街面的青石缝里积着灰，尼基塔斯的爪掌踩过去，灰往鳞缝里钻。"
    "第四十户的门前堆着劈柴，柴堆码得整齐，齐得反常。"
    "尼基塔斯在柴堆前停下，鼻端凑近最上面一根。"
    pyros "柴是干的，烧它的人却嫌它湿。"
    "科斯塔斯站到柴堆侧面，翻开配给簿，指腹顺着名录往下走。"
    $ fv_focus("syros", "neutral")
    syros "四十户户主，仓西厢第三档，炭例减半，领过三次。"
    "尼基塔斯的尾巴绕过柴堆，尾尖搭在最上面那根柴上，一压。"
    "柴动了半寸，底下露出一角灰布。"
    "科斯塔斯按住簿子，抿了下嘴，才开口。"
    syros "柴堆底下压着东西，账上没有这一项。"
    "尼基塔斯收回尾巴，爪尖挑开那角灰布。"
    "布下是一只旧木勺，勺柄磨得发亮，勺窝里积着黑灰。"
    "尼基塔斯把木勺凑到鼻端，闻了很久，竖瞳缩成一线。"
    $ fv_focus("pyros", "neutral")
    pyros "这勺子烧过不该烧的东西，火候不对，跟没腌透的肉一样。"
    "科斯塔斯探过半个身子看了一眼，又缩回去，把匣子换到另一侧手臂。"
    $ fv_focus("syros", "neutral")
    syros "第四十户，门后有呼吸声，很浅。"
    "街北的风又过来一阵，灰气从四十户的窗纸缝里挤出来，比刚才浓。"
    "隔壁窗缝里透出一点熬糊的粥气，焦味混在灰气里。"
    "尼基塔斯把木勺搁回柴堆上，灰布重新盖住一半。"
    $ fv_focus("pyros", "neutral")
    pyros "别动它的门，先数完你的窗。"
    "科斯塔斯翻回册页，在四十户那一行页脚按下第七个墨点。"
    "墨点按下时，门后的呼吸声停了一拍，又接上。"
    "尼基塔斯站在原地没动，只有尾巴尖在青石上点了一下。"
    "街北的灰气顺着墙根爬过来，落在两人之间的青石上，薄薄一层。"
    $ fv_focus("syros", "neutral")
    syros "第四十一户，窗纸是新的，浆糊味还没散。"
    "科斯塔斯没靠近，站在街心，笔尖悬在册页上方，先数窗棂。"
    syros "三扇窗，两扇糊死，一扇开着半指宽。"
    "尼基塔斯抬起下颌，鼻端对着那扇半开的窗，停了两息。"
    $ fv_focus("pyros", "neutral")
    pyros "里面在熬东西，油多水少，锅底快干了。"
    $ fv_focus("syros", "neutral")
    syros "我算过，这条街的柴火配给，撑不起天天熬油。"
    "尼基塔斯的爪尖从袍袖里探出半截，又收回去。"
    $ fv_focus("pyros", "neutral")
    pyros "柴不够，就有人送，送柴的人不在这册子上。"
    "科斯塔斯抱紧匣子，走了三步，到墙根下捡起一小截烧剩的柴枝。"
    "柴枝断口是新的，白茬，没沾雨。"
    $ fv_focus("syros", "neutral")
    syros "断口齐，是斧子劈的，不是捡的。"
    "他把柴枝翻过来，闻了一下，眉毛细了。"
    syros "松脂，这条街没有松树。"
    $ fv_focus("pyros", "neutral")
    pyros "松脂引火快，烟大，他们在赶时间。"
    "第四十二户的窗纸上有个指头大的洞，洞的边缘向内卷。"
    "科斯塔斯贴着对面墙走过去，从洞口斜看进去，很快退开。"
    $ fv_focus("syros", "neutral")
    syros "屋里没人，桌上摆着两副碗筷，汤面上结了皮。"
    $ fv_focus("pyros", "neutral")
    pyros "摆好碗筷再走的人，不慌，慌的人来不及摆碗。"
    "科斯塔斯在册页上翻到四十二户那一行，笔尖停了停。"
    $ fv_focus("syros", "neutral")
    syros "这户上个月迁走了，簿子上写着销账，房子该贴封条。"
    $ fv_focus("pyros", "neutral")
    pyros "封条呢。"
    $ fv_focus("syros", "neutral")
    syros "门框上有浆糊痕，纸被人完整揭走了。"
    "尼基塔斯沿街墙走了一段，尾巴扫过墙根的灰，留下五道浅沟。"
    $ fv_focus("pyros", "neutral")
    pyros "揭封条要从头揭，纸不破，手上得有耐性。"
    "科斯塔斯把那截松脂柴枝收进匣子旁边，扣好匣盖。"
    "街尾传来一声木桶磕地的响，两人同时停住。"
    "响声之后是滚桶的声音，由远及近，又停在拐角。"
    $ fv_focus("syros", "neutral")
    syros "后巷通这里，桶该走水路，不走石路。"
    $ fv_focus("pyros", "neutral")
    pyros "石路上滚桶，是想让人听见。"
    "拐角先出来一只手，然后是半边身子，一个驼背的兽人推着木桶，掌垫磨得发亮。"
    "那人看见街心站着两人，桶把松了一下，又立刻攥紧。"
    $ fv_focus("syros", "neutral")
    syros "桶是仓里的记号，桶底烙着甲字。"
    "尼基塔斯没动，金眼落在桶箍上，竖瞳慢慢收窄。"
    $ fv_focus("pyros", "neutral")
    pyros "桶箍是新换的，旧箍的锈痕还在木头上，一圈没对齐。"
    "驼背兽人把桶往前推了半步，又停住，喉咙里滚了一声。"
    "科斯塔斯翻开册子最后一页，笔尖蘸了蘸墨。"
    $ fv_focus("syros", "neutral")
    syros "报你的名，桶是几点领的，领条给我看。"
    "驼背兽人的爪在腰间摸了两下，什么也没摸出来。"
    syros "领条在身上摸了两回，摸不出来，那就是没有。"
    "尼基塔斯向前走了一步，尾巴在青石上拖出一道长音。"
    "驼背兽人后退，后腰撞上木桶，桶盖松了，一小把松脂柴枝从缝里滑出来，散在地上。"
    "柴枝落地没有声音，断口全是白茬。"
    "尼基塔斯垂眼看那几根柴枝，声音放得很慢。"
    $ fv_focus("pyros", "neutral")
    pyros "甲字仓的柴，劈好了不进仓，先进灶。"
    "驼背兽人把手从桶把上拿开，垂在身侧，指缝里全是松脂的黄。"
    $ fv_focus("syros", "neutral")
    syros "四十户，四十一户，四十二户，你今天送了几家。"
    "驼背兽人抬眼看科斯塔斯，又看尼基塔斯，吻部抿成一条线。"
    syros "我算过，你桶里的柴，够三家灶用七天。"
    "尼基塔斯蹲下身，捡起一根柴枝，凑到鼻端，只闻了一息。"
    $ fv_focus("pyros", "neutral")
    pyros "这柴离火不远，烟味渗进木头里了，今天烧过。"
    "科斯塔斯在册页页脚按下第八个墨点，墨没干，他吹了一下。"
    "驼背兽人的爪慢慢伸向怀里，摸出一个布包，放在桶盖上，没有解开。"
    $ fv_focus("syros", "neutral")
    syros "布包里是什么。"
    "驼背兽人不答，爪悬在布包上方，等着谁先伸手。"
    "尼基塔斯站在原地，竖瞳缩成一线，尾巴尖点了一下青石。"
    "驼背兽人的爪抖了一下，又缩回桶边，布包还在桶盖上搁着。"
    "科斯塔斯把册子往怀里收了半寸，左耳那道缺口朝向布包的方向。"
    syros "柴账记到第七天，你先说布包，还是先对柴账。"
    "驼背兽人的吻部动了动，从喉咙里挤出半截话。"
    fv_spk_005 "是粮票，城仓的票子，三张。"
    "尼基塔斯把那根柴枝放回桶里，放得很轻，没有一点声响。"
    $ fv_focus("pyros", "neutral")
    pyros "粮票出仓，要过两道章，你的票子，章是后补的。"
    "驼背兽人的尾巴垂下去，尾梢扫过青石缝里的碎屑。"
    fv_spk_005 "票是我旧部之子的口粮，他腿断了，来不了仓前，我替他领。"
    "科斯塔斯蹲下身，掀开布包一角，爪垫没有碰到票面。"
    "三张票摞在一起，边角磨圆了，最上面一张的骑缝章压得偏斜。"
    $ fv_focus("syros", "neutral")
    syros "偏斜章是照描的，真章压上去，墨会吃进纸纹里。"
    "他把布角放回去，掌心朝下按了按，把票盖严。"
    "尼基塔斯凑近，鼻端离票面三寸，停了一息。"
    $ fv_focus("pyros", "neutral")
    pyros "墨是新磨的，磨墨的水里带井腥，城仓后院那口井的水。"
    "驼背兽人的爪扶住木桶，桶沿吱了一声。"
    "科斯塔斯翻到册子空页，抽出炭笔，压着票面轮廓描了一道。"
    $ fv_focus("syros", "neutral")
    syros "票号、日期、骑缝缺口，三处都要描，你记在册上的后辈名字报上来。"
    fv_spk_005 "……他不叫这个名字。"
    "驼背兽人又改口，声音压得更低。"
    fv_spk_005 "票是我自己的，我领了两回，第二回丢了，这张是补的。"
    "尼基塔斯直起身，黑金袍角扫过门槛上的灰。"
    $ fv_focus("pyros", "neutral")
    pyros "补票要旧吏押印，押印吏上个月迁走了，你的印，出自一只不在城里的爪。"
    "巷子里有人推车经过，车轮碾过石缝，咔哒一声远了。"
    "科斯塔斯把炭笔搁在册脊上，抿了下嘴。"
    $ fv_focus("syros", "neutral")
    syros "我算过，两回领粮相隔十九天，中间夹着一次仓点查。"
    fv_spk_005 "点查那日我在灶间，没出屋。"
    "科斯塔斯在空页页脚按下一个墨点，墨迹压得很正。"
    "尼基塔斯的尾尖绕到桶后，卷起一根烧剩的柴头，凑到眼前。"
    "柴头断口发白，茬是新折的，断面上沾着一点粮袋的粗麻屑。"
    $ fv_focus("pyros", "neutral")
    pyros "灶间烧柴的人，手边不该有仓里的麻线。"
    "驼背兽人的爪从桶沿滑下来，垂在身侧，指节一根根收紧。"
    fv_spk_005 "粮是我搬的，票是照别人那张描的，描了三遍才敢用。"
    "巷子另一头，板门响了一下，又静了。"
    "科斯塔斯合上册子，契约匣抱到胸前，抱得比先前紧。"
    $ fv_focus("syros", "neutral")
    syros "描票这一条，先记下，票先收走。"
    "他伸手把布包拿过来，三张票抽出来，夹进册子最后一页。"
    syros "你那旧部之子的口粮，从明日起，按灶头记，一天一记，我来核。"
    "驼背兽人抬起头，吻部的线松开了一点。"
    "他把袖口挽下来，盖住指缝里的松脂黄。"
    fv_spk_005 "……要押什么。"
    syros "押柴，七天烧多少，你就劈多少，劈好码在门边。"
    "尼基塔斯收回尾尖，竖瞳缓开，金眼里映着桶沿的一点天光。"
    $ fv_focus("pyros", "neutral")
    pyros "这一手接得上接不上，你自己认。"
    "驼背兽人把桶把重新攥住，往回拖了半步，朝两人低了一下头。"
    "他推着桶进了巷子，桶轮碾过石缝，声音一路矮下去。"
    "科斯塔斯把夹了粮票的册子塞回袖底，压了压袖口。"
    "日头过了檐口，街面的灰淡了一层，只剩墙根一线。"
    $ fv_focus("syros", "neutral")
    syros "城北还剩几条街。"
    $ fv_focus("pyros", "neutral")
    pyros "北七街，收完是犬营方向，再往外是外壕，气顺着风走百里。"
    pyros "犬营的病气厚，外壕的散，这笔账怎么记，你说。"
    $ fv_focus("syros", "serious")
    "科斯塔斯把契约匣抱正，指腹在匣面上敲了两下。"
    # 回读：ch07 犬线态度在此落到尼科斯的回应上（信托 / 怀疑两路径可见不同一句）
    if flag_dog_trust:
        "尼科斯靠在门边，耳立着，替他把出去的位置先让了出来。"
    elif flag_dog_doubt:
        "尼科斯的耳塌了半寸，爪在胸前狗牌上停着，没往前凑。"
    if wire_auto:
        $ flag_ch10_A_亲自押阵陪他 = True
    else:
        menu:
            "亲自押阵，陪他收完全城":
                $ flag_ch10_A_亲自押阵陪他 = True
                jump vn5_ch10_a
            "加码，要他顺带封锁百里":
                $ flag_ch10_B_加码要他顺带 = True
                jump vn5_ch10_b
            "绕道，先收犬营疫气":
                $ flag_ch10_C_绕道先收犬营 = True
                jump vn5_ch10_c
    jump vn5_ch11

label vn5_ch10_a:
    $ flag_ch10_A_亲自押阵陪他 = True
    jump vn5_ch11

label vn5_ch10_b:
    $ flag_ch10_B_加码要他顺带 = True
    jump vn5_ch11

label vn5_ch10_c:
    $ flag_ch10_C_绕道先收犬营 = True
    jump vn5_ch11

# ---------- Ch11 ----------
label vn5_ch11:
    $ fv_bgm("day")
    scene bg vn5_115
    $ fv_focus("syros", "neutral")
    "账房只剩一盏油灯，灯芯结了花，科斯塔斯用指甲掐掉半截。"
    call vn5_cg_mount_cg11  # CG 挂载: cg11
    "契约匣抱在胸前，匣角的铜扣硌着锁骨，他没挪开。"
    "私册摊在算盘右侧，页脚三枚墨点，是昨日核完围城箭册留下的。"
    "门外脚步声进来，很重，先卸左肩的甲带声，然后才是人。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯。"
    $ fv_focus("nestor", "serious")
    nestor "你还没吃。"
    "尼科斯把包袱放在桌角，离墨点三寸远，自己先把手在围巾上擦了两下。"
    $ fv_focus("syros", "neutral")
    syros "账没结清，先不提吃的事。"
    $ fv_focus("nestor", "confident")
    nestor "城南那仓，米还剩多少。"
    $ fv_focus("syros", "serious")
    syros "四百二十七石，够到谷雨后九日。"
    "科斯塔斯报完数目，指尖在私册上停了一下，又收回契约匣边。"
    $ fv_focus("nestor", "neutral")
    nestor "四百二十七。"
    nestor "我记下了。"
    "尼科斯从怀里摸出狗牌，摩挲一圈，又塞回去，没坐下。"
    nestor "今天有个灰袍的，在仓门口站了半个时辰。"
    $ fv_focus("syros", "confident")
    syros "站半个时辰，问什么了。"
    $ fv_focus("nestor", "neutral")
    nestor "没问我。"
    nestor "一直看你的窗户。"
    "科斯塔斯先抿住嘴，才把声压出来。"
    $ fv_focus("syros", "neutral")
    syros "看窗户的人多了。"
    $ fv_focus("nestor", "neutral")
    nestor "他袖口有铜线。"
    nestor "教会那种缝法，我在破关那年见过。"
    "尼科斯往前半步，重心压在前脚掌上，正好挡在灯和门之间。"
    $ fv_focus("syros", "neutral")
    syros "铜线也做商旗。"
    syros "我算过，青隘带铜线的货担，一年过四十七趟。"
    $ fv_focus("nestor", "neutral")
    nestor "四十七。"
    nestor "那你数过几趟走夜路。"
    "科斯塔斯的手指停住，算盘珠一颗没拨。"
    "灯花又结了一粒，他没去掐。"
    "尼科斯昨晚不该知道围城箭册压在哪个格子里，今早却把后巷那头守了一整夜。"
    "他把这句咽回去，只把契约匣抱得更紧，铜扣在锁骨上压出一道印。"
    $ fv_focus("syros", "neutral")
    syros "你昨夜，睡在哪儿。"
    $ fv_focus("nestor", "neutral")
    nestor "后巷。"
    nestor "谁告诉你的，箭册在那头。"
    "尼科斯的耳朵塌下去半寸，尾巴没有动。"
    nestor "我猜的。"
    nestor "你核数的时候，总朝那个方向看。"
    "科斯塔斯点头，点得很慢，左耳烧缺的边缘在灯下绷着。"
    "他呵了口气，抹了抹袖口的铜镜，镜里尼科斯的眉骨疤痂刚脱，皮色发亮。"
    "教会那边叫他召厄者，知道这称呼的人，城里不超过一只手。"
    "尼科斯三日前才从破关道回来，进门就问他配给簿放在哪层。"
    "科斯塔斯把私册合上，页脚按了一枚新墨点，按得比往常重。"
    "灯花又结一粒，这回他伸手掐了。"
    $ fv_focus("syros", "neutral")
    syros "汤我热过了。"
    syros "在灶上，你自己盛。"
    "尼科斯应了一声，没动，先把门闩落了，才转身去端。"
    "勺子磕了碗沿一声，科斯塔斯的手先一步按住案上的私册。"
    # CG: cg_vn5_ch11_01
    "他盯着尼科斯的背影，掌垫压着册页边角，压出一道折。"
    "教会给灰袍的人办事，历来先查账。"
    "查账查得最熟的人，此刻正端着他热好的汤。"
    $ fv_focus("syros", "neutral")
    "汤喝到一半，门外梆子响了，巡夜的点到了。"
    $ fv_focus("nestor", "neutral")
    nestor "我去了。"
    nestor "汤留给你，锅别管，我来洗。"
    "科斯塔斯抱着契约匣点头，等门闩响过，脚步声远了，才把匣子放到案上。"
    "匣子开锁要两把钥匙，一把在他腕上，一把压在私册第三页。"
    "他先数了一遍匣内的纸牌，七张，没少。"
    "然后他伸手去解墙上的钉钩。"
    "钩上挂着那条蓝围巾，褪色起球，洗得发白的那一条。"
    "尼科斯巡夜前解下来的，搭上去的时候还带着灶边的热气。"
    "科斯塔斯把它摊在案上，一折，再一折，缝线的地方捏了很久。"
    $ fv_focus("syros", "neutral")
    syros "没有夹层。"
    syros "我算过。"
    "他对着空案子说了一句，声音只有自己听得见。"
    "围巾翻检完，针脚没动过，领口磨破的一处也没动过。"
    "他没把围巾放回去。"
    "围巾折成方块，压在契约匣最上层，和七张纸牌并排。"
    "然后他从怀里摸出那块狗牌。"
    "铜的，边角磨圆，穿绳的孔拉出一道细豁口。"
    "他呵了口气，用袖口抹了一遍，牌面的刻字显出来，又糊了。"
    "他把私册翻到第三页，取出第二把钥匙，开了匣底那格。"
    "底层格子窄，只放得下一份旧契和一枚箭册封印。"
    "他把狗牌放进去，挨着旧契，绳孔那道豁口朝上。"
    "夹格内侧压着一道旧折痕，折边磨得起毛，是早先压契正本留下的。"
    "锁落回去，两把钥匙分开，一把回腕，一把回私册。"
    "私册页脚，他又按了一枚墨点，这回按得轻。"
    "案上灯只剩半盏，他吹熄了一头。"
    "墙上的钉钩空着，钩尖在灯下有一点亮。"
    "他盯着那点亮看了一会儿，伸手把灯座往墙边挪了挪。"
    "挪完，钩子还是空的。"
    "门外的梆子又敲了一轮，比上一轮近。"
    "科斯塔斯把契约匣抱回胸前，坐回原位，翻开配给簿。"
    "笔尖蘸墨，一行没落下去。"
    "院里传来靴底蹭过门槛的声音，停在门口。"
    "尼科斯推门进来，肩上落了夜露，先把左肩的甲带松了一扣。"
    $ fv_focus("nestor", "neutral")
    "科斯塔斯应了一声，没抬头，笔尖悬在页脚那枚墨点旁边。"
    "尼科斯的眼光落在墙上。"
    "他解甲的手停在左肩，没接着卸。"
    nestor "围巾呢。"
    $ fv_focus("syros", "neutral")
    syros "收了。"
    $ fv_focus("nestor", "neutral")
    nestor "收哪儿了。"
    "科斯塔斯把契约匣抱紧了些，下巴压在匣盖上。"
    $ fv_focus("syros", "neutral")
    syros "账房的东西，都结在匣里。"
    syros "你那条也一样。"
    "尼科斯站着没动，耳朵慢慢塌下去，又立起来一次。"
    "他没再问，转身去灶边，把科斯塔斯说别管的锅刷了。"
    "水声响着，科斯塔斯的笔终于落下去，页脚多了一个墨点。"
    "这一枚，压着前一枚，叠在一起，晕开一小片。"
    "刷完锅，尼科斯擦了手，朝案边走过来。"
    $ fv_focus("nestor", "neutral")
    nestor "匣子能开吗。"
    nestor "我想看看。"
    "科斯塔斯的手先一步覆在锁上，掌垫贴着铜面。"
    $ fv_focus("syros", "neutral")
    syros "两把钥匙。"
    syros "一把在这儿，一把在册里。"
    syros "今晚不开了。"
    "尼科斯看着那双手，看了很久。"
    $ fv_focus("nestor", "neutral")
    nestor "好。"
    nestor "明晚开。"
    "他上炕去睡，翻身面向墙，背对着灯。"
    "墙上的钉钩空着，钩尖那点亮，被挪过来的灯座照着，一直亮到灯芯烧尽。"
    "科斯塔斯抱着契约匣坐到后半夜，配给簿翻过去三页，一行没记。"
    "腕上那把钥匙的绳结，被他解了又系，系了又解。"
    "梆子敲过四轮，他终于把匣子搁上炕头，挨着自己，不挨着墙那头。"
    "灯灭了。"
    "黑里，尼科斯翻了个身，面朝案这边。"
    "钩子空着。"
    "匣子在炕头，锁扣朝外。"
    "谁都没再出声。"
    $ fv_focus("syros", "neutral")
    "天亮得慢，账房窗户纸上先灰后白。"
    "科斯塔斯先醒，先把契约匣从炕头挪到案上，锁扣还是朝外。"
    "他呵了口气，抹过铜镜，看眼下那两道纹，比昨夜深。"
    "他放下镜子，去翻配给簿，把昨夜欠下的三页补上。"
    $ fv_focus("nestor", "neutral")
    "尼科斯起身，先卸左肩的甲带，把旧胸甲搁在炕沿。"
    nestor "水我烧。"
    $ fv_focus("syros", "neutral")
    syros "灶膛柴受潮，先抽两根垫底的。"
    "他报这句的时候没抬头，笔尖在数目上停着。"
    "尼科斯应了一声，去院里搬柴。"
    "科斯塔斯核完一页，在页脚按了个墨点，指尖压久了一点。"
    "配给簿翻到箭册那册，纸边卷了，他一页页压平。"
    "尼科斯回来，带着一身院里的凉气，尾巴扫过门框。"
    $ fv_focus("nestor", "neutral")
    nestor "柴干了半垛。"
    $ fv_focus("syros", "neutral")
    syros "接得上接不上，后日就见分晓。"
    "狐的耳朵动了一下，笔没停。"
    syros "嗯。"
    $ fv_focus("nestor", "neutral")
    nestor "水开了你喝，别又凉在灶上。"
    $ fv_focus("syros", "neutral")
    syros "我算过，这一壶够两个人。"
    "尼科斯把壶提下来，倒了半碗放在他手边。"
    "碗沿磕了下案角，没磕出响。"
    "科斯塔斯喝了半碗，把碗推回去，接着写。"
    "晌午前有人敲门，三下，停，又两下。"
    "科斯塔斯先把契约匣抱进怀里，才去应门。"
    "门外是送炭的伙计，只留下一筐炭就走了。"
    "科斯塔斯关上门，背靠着门站了一会儿。"
    $ fv_focus("nestor", "neutral")
    nestor "谁？"
    $ fv_focus("syros", "neutral")
    syros "送炭的。"
    $ fv_focus("nestor", "neutral")
    nestor "你没让他进来。"
    $ fv_focus("syros", "neutral")
    syros "没记账的人，我不让进。"
    "他把匣子放回案上，坐下，翻开私册。"
    "私册纸薄，他认不得的地方多，指腹一行一行磨过去。"
    "磨到一处，手停了，又往前翻回去。"
    syros "尼科斯，你过来看。"
    "尼科斯走过来，弯腰，耳朵立着。"
    "纸上是一列名字，旁边画着杠，最后一行的墨色不一样，新。"
    $ fv_focus("nestor", "neutral")
    nestor "这条杠谁画的。"
    $ fv_focus("syros", "neutral")
    syros "我画的。三年前的箭册，我结清的那批。"
    $ fv_focus("nestor", "neutral")
    nestor "那这行新的。"
    $ fv_focus("syros", "neutral")
    syros "我没画。"
    "屋里静了一会儿，窗纸上的光移了一指宽。"
    "尼科斯直起身，把案上的灯座往里挪了挪。"
    $ fv_focus("nestor", "neutral")
    nestor "还开吗，明晚。"
    $ fv_focus("syros", "neutral")
    syros "开。"
    syros "只是开之前，我要先把这本核完。"
    $ fv_focus("nestor", "neutral")
    nestor "要多久。"
    $ fv_focus("syros", "neutral")
    syros "天黑前。"
    "尼科斯点头，转身去把胸甲从炕沿提起来，只卸了左肩带又放下。"
    $ fv_focus("nestor", "neutral")
    nestor "那你核，我守门。"
    $ fv_focus("syros", "neutral")
    syros "守门用不着甲。"
    $ fv_focus("nestor", "neutral")
    nestor "甲放着也是放着。"
    "科斯塔斯抿了下嘴，很短，才敢说下一句。"
    $ fv_focus("syros", "neutral")
    syros "那你坐门边，别挡灶的火光。"
    "尼科斯搬了条凳，坐在门边，背上贴着门板。"
    "科斯塔斯接着核账，核一页，按一个墨点。"
    "墨点从页脚一路按下去，到私册中段，有一个位置空着。"
    "那一行的字被水渍洇过，数目只剩一半。"
    syros "这里，昨夜还能读出三个数。"
    $ fv_focus("nestor", "neutral")
    nestor "现在呢。"
    $ fv_focus("syros", "neutral")
    syros "剩两个。"
    "尼科斯站起来，走过去，伸出手指在纸边比了一下。"
    $ fv_focus("nestor", "neutral")
    nestor "窗漏的，纸潮了。"
    $ fv_focus("syros", "neutral")
    syros "不是潮，是有人蘸了水翻过。"
    "尼科斯的耳朵背了一次，又立回来。"
    $ fv_focus("nestor", "neutral")
    nestor "门闩我今晚再加一道。"
    $ fv_focus("syros", "neutral")
    syros "加闩好，别钉死。"
    $ fv_focus("nestor", "neutral")
    nestor "为什么。"
    $ fv_focus("syros", "neutral")
    syros "明晚要有人来，走的是这扇门。"
    "尼科斯看他，看了很久，然后把凳子往门边挪了半尺。"
    $ fv_focus("nestor", "neutral")
    nestor "那闩留半截。"
    "科斯塔斯把私册合上，压在配给簿底下，又把契约匣抱回怀里。"
    "抱了一阵，他松开，只把腕上钥匙的绳结又系紧了一圈。"
    "窗外日头过了中天，院里炭筐的影子斜过来，搭在门槛上。"
    nestor "科斯塔斯，核到天黑，中间你吃什么。"
    $ fv_focus("syros", "neutral")
    syros "有水就行。"
    $ fv_focus("nestor", "neutral")
    nestor "不行。"
    "尼科斯起身去灶上，把早晨剩下的粥坐上去，添了半瓢水。"
    "勺子在锅里响，科斯塔斯的眼跟过去了。"
    nestor "粥好了我叫你。"
    $ fv_focus("syros", "neutral")
    syros "先凉着。"
    $ fv_focus("nestor", "neutral")
    nestor "凉着也是吃。"
    "他说完就不再劝，回去门边坐下，手搭在膝上。"
    "科斯塔斯低头接着核，私册往后翻，翻到封底，忽然停住。"
    "封底夹层的纸角翘起来，翘得和别处不一样。"
    "他用指甲把那角挑开，里面是一张折了四折的薄纸。"
    "他展开，只看了一眼，就把它扣在案上，手压着。"
    $ fv_focus("syros", "neutral")
    syros "尼科斯。"
    $ fv_focus("nestor", "neutral")
    nestor "嗯。"
    $ fv_focus("syros", "neutral")
    syros "别过来，先别过来。"
    "尼科斯还是站起来了，走到案边，站在他背后，没伸手。"
    $ fv_focus("nestor", "neutral")
    nestor "写的什么。"
    $ fv_focus("syros", "neutral")
    syros "一个数，和一个日子。"
    $ fv_focus("nestor", "neutral")
    nestor "什么日子。"
    $ fv_focus("syros", "neutral")
    syros "就是明晚。"
    "灯座在案角，光落在扣着的那张纸背上，四折的折痕压得很死。"
    "科斯塔斯把它重新折好，塞回夹层，指腹把纸角抚平。"
    "抚平了，又翘起一点，他就再抚一次。"
    $ fv_focus("nestor", "neutral")
    nestor "还开匣子吗。"
    $ fv_focus("syros", "neutral")
    syros "数不对的话，开的就不是匣子了。"
    $ fv_focus("nestor", "neutral")
    nestor "是什么。"
    $ fv_focus("syros", "neutral")
    syros "是账，谁欠的，跟谁结清。"
    "尼科斯回到门边坐下，这回把凳子正对着门放。"
    "科斯塔斯点起第二盏灯，天光开始往下沉。"
    "他把配给簿、箭册、私册从左到右排开，压上镇纸。"
    "契约匣摆在正中间，锁扣朝外。"
    "他呵了口气，抹了抹铜镜，看了一眼，放下。"
    "腕上钥匙的绳结又紧了一圈。"
    "灶上的粥凉了，勺子搁在锅沿，没人去动。"
    "门外过了一个人，脚步声由近到远。"
    "尼科斯的手按在门闩上，半截闩，留了出来。"
    "案上三本册子页脚的墨点排成一线，只差最后一页。"
    "科斯塔斯翻到最后一页，墨点压在页脚。"
    $ fv_focus("syros", "neutral")
    "科斯塔斯翻到最后一页，笔尖在页脚悬着。"
    syros "还差三笔。"
    $ fv_focus("nestor", "serious")
    "尼科斯从门边看过来，耳朵立着。"
    $ fv_focus("nestor", "neutral")
    nestor "三笔，急不急。"
    $ fv_focus("syros", "neutral")
    syros "不急。"
    "笔尖落下去，第一笔，粮数对上了。"
    "第二笔，箭册的尾数，他数了两遍才落。"
    $ fv_focus("nestor", "neutral")
    nestor "我数过柜里那些箭头，跟你册子对得上。"
    $ fv_focus("syros", "neutral")
    syros "对得上就好。"
    "第三笔停在半截，他抬眼看铜镜，呵了口气又抹了一下。"
    "镜里眼下那道纹比昨日深了些。"
    syros "这一笔得对名字。"
    "尼科斯站起来，走到案边，没碰册子。"
    $ fv_focus("nestor", "neutral")
    nestor "念出来，我听着。"
    "科斯塔斯低头写，一笔一笔，写完在页脚按了个墨点。"
    "墨点排成一线，他数了一遍，五个。"
    $ fv_focus("syros", "neutral")
    syros "结清了。"
    "他把三本册子摞好，镇纸压上去，手没松开。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯，科斯塔斯，手抖了。"
    $ fv_focus("syros", "neutral")
    syros "我算过，不抖。"
    "他先把册子推到案角，手收回来。"
    "灶上的粥又凉了一层，勺子还搁在锅沿。"
    "尼科斯走过去，端起锅，另一只手去拿勺。"
    "科斯塔斯的手先一步把勺抢回怀里。"
    syros "我自己来。"
    "尼科斯把锅放回灶上，退开两步，手摊开给他看。"
    $ fv_focus("nestor", "neutral")
    nestor "行，你盛，我端碗。"
    "科斯塔斯盛了两碗，粥没热透，面上浮着一层皮。"
    "尼科斯接碗，往窗边让了半个身位，背对着门。"
    nestor "吃完把那把钥匙给我看看。"
    $ fv_focus("syros", "neutral")
    syros "看什么。"
    $ fv_focus("nestor", "neutral")
    nestor "绳结，我看你紧了三回。"
    "科斯塔斯把腕子抬起来，钥匙贴着掌垫，绳结勒出一道印。"
    "尼科斯看了一眼，没伸手。"
    nestor "太紧，血走不动。"
    "科斯塔斯把绳结松了半圈，又想紧回去，手停在半截。"
    "他喝了一口粥，勺子在碗里转了一圈，停住。"
    "门外有人叩了三下，间隔一样。"
    $ fv_focus("nestor", "serious")
    "尼科斯把碗放下，站到门后，手搭上半截闩。"
    "门外的人压着嗓子传话：算吏大人，前头有人问账，说是旧年的。"
    $ fv_focus("syros", "neutral")
    syros "记下名字，明天再结。"
    "门外脚步声走远，尼科斯的手还搭在闩上。"
    $ fv_focus("nestor", "neutral")
    nestor "旧年的。"
    $ fv_focus("syros", "neutral")
    syros "旧年都是我经手的，我一笔一笔记着。"
    "他起身走到墙边，去够衣钩。"
    $ fv_focus("nestor", "neutral")
    "钩上挂着一条蓝围巾，叠得整整齐齐压在钩下。"
    "尼科斯的耳朵塌了一下，尾巴没动。"
    nestor "这条你收好就行。"
    $ fv_focus("syros", "neutral")
    syros "我没动它。"
    "科斯塔斯的手从钩边收回来，去接另一件袍子。"
    "围巾一角从钩下垂下来，拂过他的袖口，又落回去。"
    $ fv_focus("nestor", "neutral")
    nestor "起球了，你上次说要拆了重织。"
    $ fv_focus("syros", "neutral")
    syros "我记过，账上没这一笔。"
    "尼科斯把凳子往门边又挪了半掌，坐下。"
    "科斯塔斯把新袍子披上，袖口卷起两折。"
    "他回到案前，铜镜立在册子旁，他呵气抹了一下，又看了一眼。"
    syros "名字那笔，等天亮再核。"
    "腕上的钥匙垂下来，贴在册子边上，他伸手把钥匙压回袖子底下。"
    "粥碗见了底，两只碗摞在一起，勺子重新搁回锅沿。"
    $ fv_focus("syros", "neutral")
    "灯芯剪短了一截，火苗压低，账房的墙角影子缩到桌腿边。"
    "科斯塔斯把最底下那本册子翻过来，封皮的线脚松了半寸。"
    $ fv_focus("nestor", "serious")
    "尼科斯没走，背靠着门板，围巾在膝盖上叠成一方块。"
    $ fv_focus("nestor", "neutral")
    nestor "我坐到天亮。"
    $ fv_focus("syros", "neutral")
    syros "凳子硬。"
    $ fv_focus("nestor", "neutral")
    nestor "军里的凳子更硬。"
    "科斯塔斯翻开册页，指尖顺着一行小字往下走。"
    "页脚空着，他从笔洗里蘸了墨，在末行按下一个墨点。"
    $ fv_focus("syros", "neutral")
    syros "谷雨前七日，出仓四十石，接得上。"
    $ fv_focus("nestor", "neutral")
    nestor "四十石，够多少人吃。"
    $ fv_focus("syros", "neutral")
    syros "半城，五日。"
    "尼科斯的手在膝上的围巾上按了按，耳朵朝前立着。"
    $ fv_focus("nestor", "neutral")
    nestor "五日之后呢。"
    "科斯塔斯没答，把册子往回翻，翻到有折角的那页。"
    "折角压出一道印，印里嵌着一粒沙，他用指甲把沙剔出来。"
    $ fv_focus("syros", "neutral")
    syros "这笔对不上，多出一石二斗。"
    "他把册子转了个方向，推到灯下，指腹点在其中一行。"
    $ fv_focus("nestor", "neutral")
    nestor "谁领的。"
    $ fv_focus("syros", "neutral")
    syros "画押的那个名字，天亮再核。"
    "腕上的钥匙又滑出来，这回他没去压，任它垂在桌沿。"
    "门外有更夫敲梆，两长一短，敲过就远了。"
    "科斯塔斯从案下拖出契约匣，抱到胸前，扣袢解开一道，又扣回去。"
    syros "你明天几时出城。"
    $ fv_focus("nestor", "neutral")
    nestor "辰时。"
    $ fv_focus("syros", "neutral")
    syros "辰时之前，我把数目给你。"
    $ fv_focus("nestor", "neutral")
    nestor "数目，还是名字。"
    "科斯塔斯的手指在匣盖的铜扣上停了停，铜扣映着灯，一小点亮。"
    "他呵了一口气，用袖口把铜扣抹了一遍，再低头看。"
    $ fv_focus("syros", "neutral")
    syros "数目。"
    "尼科斯站起来，把凳子挪回原位，凳脚在地砖上磕了一声。"
    $ fv_focus("nestor", "neutral")
    nestor "我去后院看看水缸。"
    "门开了半扇，夜风进来，灯苗歪了一下又直回去。"
    "尼科斯出门前回头，看了一眼案前的狐。"
    nestor "粥在锅里，别凉透才吃。"
    "门合上，闩木没落，留了一指宽的缝。"
    $ fv_focus("syros", "serious")
    "科斯塔斯盯着那道缝看了一会儿，重新低头翻册。"
    "翻到空页，他从匣里取出一支细笔，蘸墨，悬着没落。"
    "笔尖在纸上悬了三息，落下去，写的是数目，不是名字。"
    "写完他把那页折角，折角压平了先前那道旧印。"
    "契约匣挪到膝盖下压着，他的手指按在匣面上，指腹一下一下地磨。"
    "灯芯又结了一朵灯花，他没剪，由它爆出一星火，落进灯盘里灭了。"
    "铜镜立在册旁，镜面映着半张脸，眼下那几道纹在灯下显出来。"
    "他抬手把镜子扣倒在册子上，继续翻页。"
    "页脚又空出一个位置，他蘸墨，按下一个墨点。"
    "门外后院传来提桶入水的声音，一声，又一声，接着是尼科斯的脚步踏上门槛。"
    "那道门缝里的风变大了些，灯苗伏低，他伸手拢了一下灯罩。"
    $ fv_focus("syros", "neutral")
    syros "水缸满了。"
    $ fv_focus("nestor", "neutral")
    nestor "满了，缸沿我擦过。"
    "尼科斯把围巾重新围上，在门边站定，重心落在前脚掌。"
    nestor "还有几本。"
    $ fv_focus("syros", "neutral")
    syros "三本。"
    $ fv_focus("nestor", "neutral")
    nestor "我守着，你核。"
    if wire_auto:
        jump vn5_ch11_a
    else:
        menu:
            "签筒抱回门后，狗牌压在心里":
                jump vn5_ch11_a
            "账册正对门口，写教会名号等门响":
                jump vn5_ch11_b
            "匣子塞册底，出门挡在他回去的路上":
                jump vn5_ch11_c
    jump vn5_ch12

label vn5_ch11_a:
    jump vn5_ch12

label vn5_ch11_b:
    jump vn5_ch12

label vn5_ch11_c:
    jump vn5_ch12

# ---------- Ch12 ----------
label vn5_ch12:
    $ fv_bgm("investigate")
    scene bg vn5_010
    # CG: cg_vn5_ch12_01
    $ fv_focus("pyros", "neutral")
    "夜房里核完的册子压在膝上，他掀开门帘，山腹石壁在灯苗里现出一层薄黄。"
    call vn5_cg_mount_cg12  # CG 挂载: cg12
    "山里的雨还没落下来，檐口先滴着化的雪水。"
    "石壁上凿痕层层叠叠，最深的一道从梁口斜到墙根。"
    "尼基塔斯先凑近窗缝闻了闻，才把爪收回袍袖。"
    "他顺着味走了半圈，尾尖扫过案腿，停住。"
    "门洞旁的木钩上挂着一只签筒，筒口的蜡绳磨得发白。"
    "他抽出最上面那支签，签身上刻着一行小字。"
    "尼科斯，三更未归签。"
    "他把签插回筒底，指腹在签尾按了一下。"
    "筒底还压着七八支旧签，签尾的绳结都磨松了。"
    "他又抽回那支签，翻过来看背面，背面有一道旧折痕。"
    pyros "巡夜的签七日一清。这支压了不止七日。"
    pyros "灰味底下压着陈墨，这屋子是一坛忘了倒的酒。"
    pyros "巢里的东西味杂，先把人味认出来。"
    "墙边立着五层木架，架上空的格子比满的多。"
    "架上第二格的木色比别处新，钉眼还带着白茬。"
    "Asbolos抱着第一只记忆瓶走进翼影里，脚步没有声。"
    "瓶里的灰白絮状物贴着瓶壁，转了半圈。"
    "他把瓶子举到标签前，对正，才推入第二格。"
    "他退开半步，站位正落在翼影的边缘，一动不动。"
    "案上的簿册摊着，前几页的墨色深浅不一。"
    "簿册压在他臂弯，页角被他用爪背压平。"
    "架顶横着一方木牌，牌面的凿口是新开过的。"
    $ fv_focus("syros", "serious")
    "科斯塔斯抱着契约匣站在门内三步处，匣角抵着胸口。"
    "他袍角带着山道上的泥点，靴底在门槛内蹭了两次。"
    "雾水顺着他的耳廓滴到肩上，左耳的烧缺口先干了。"
    "他伸手在门边石上蹭靴底的泥，蹭了三下才停。"
    $ fv_focus("syros", "neutral")
    syros "山道比城里冷。雾到膝盖，灯照不穿。"
    $ fv_focus("pyros", "neutral")
    pyros "雾是巢的墙。你走到第二道弯，我就听见你了。"
    $ fv_focus("syros", "serious")
    syros "脚步声也算账。"
    $ fv_focus("pyros", "neutral")
    pyros "算。进巢的每一步都记在册上。"
    "科斯塔斯的视线扫过门洞旁的签筒，在筒口停了一息。"
    $ fv_focus("syros", "neutral")
    syros "签筒也记。"
    $ fv_focus("pyros", "neutral")
    pyros "签筒记巡夜的人，册记进巢的人。各记各的。"
    $ fv_focus("syros", "neutral")
    syros "这几瓶，我认得。"
    syros "第一次那瓶，我吐了三天。"
    "他说完把匣换到左臂，右手在匣扣上按了按。"
    $ fv_focus("pyros", "neutral")
    pyros "吐是账目走不通的声音，我听惯了。"
    "Asbolos捧来第二只瓶，瓶底沉着几缕更深的灰。"
    "科斯塔斯的视线钉在瓶壁那缕灰上，耳朵贴下去半寸。"
    $ fv_focus("syros", "neutral")
    syros "第四年的那瓶，颜色不一样。"
    syros "我记得当时封存，是浅的。"
    $ fv_focus("pyros", "neutral")
    pyros "浅的那瓶你只付了三年的数，剩下的利息沉在底。"
    pyros "沉底的东西不响，但秤知道。"
    "科斯塔斯凑近架前，隔着半步看那瓶底。"
    $ fv_focus("syros", "neutral")
    syros "沉底的利息，折多少。"
    $ fv_focus("pyros", "neutral")
    pyros "折什么，看你想得起什么。想不起的，我替你记。"
    "Asbolos翻过一页簿册，把瓶递到架前。"
    "科斯塔斯伸手要接，指尖停在半寸外，抿了下嘴。"
    $ fv_focus("syros", "neutral")
    syros "我算过。"
    syros "四瓶，加今晚这瓶，五瓶。"
    syros "架上格子有四十一个。"
    $ fv_focus("pyros", "neutral")
    pyros "空格不催债，我只按实际入账。"
    "尼基塔斯俯身，鼻端几乎贴上第二格里的瓶塞，闻了很久。"
    pyros "第一瓶封得糙，木塞没干透。"
    pyros "跟没腌透的肉一样，放得越久越漏味。"
    "科斯塔斯把匣抱得更紧，匣扣硌进袍面，压出一道浅痕。"
    $ fv_focus("syros", "neutral")
    syros "那瓶是仓房里封的，塞子是就地削的。"
    syros "我以为塞得不严也无妨。"
    $ fv_focus("pyros", "neutral")
    pyros "无妨的字，簿上从来不写。"
    "Asbolos把第三只瓶摆进第二格右侧，退回一步，站位不出声。"
    "第五只瓶在门边的木匣里，匣锁是黄铜的，齿口有新刮痕。"
    "尼基塔斯没有开匣，只用爪尖在锁面上敲了两下。"
    pyros "今晚这瓶还温着，我先不入架。"
    pyros "温瓶上架，架会替它记一半，账就短了。"
    "科斯塔斯低头看自己手腕，反噬纹从腕骨爬到袖口。"
    "科斯塔斯低头看向自己袖口，袖缘沾着一点蜡屑。"
    $ fv_focus("syros", "neutral")
    syros "蜡屑是浸瓶时蹭上的。数目对。"
    syros "今晚这笔，我接得上。"
    syros "数目我报给你，你再验。"
    $ fv_focus("pyros", "neutral")
    pyros "报吧，我验最容易造假的那个数。"
    "Asbolos 翻开簿册新页，爪尖蘸了案上残墨，悬着等。"
    "科斯塔斯把匣放到案上，才开口。"
    $ fv_focus("syros", "neutral")
    syros "第一年，三个时辰。"
    syros "第二年，五个时辰加半日昏沉。"
    syros "第三年起，我按夜记，记满一本了。"
    "Asbolos逐行记，每记一行就往页边退一格。"
    $ fv_focus("pyros", "neutral")
    pyros "昏沉的半日，从哪个时辰起。"
    $ fv_focus("syros", "neutral")
    syros "辰时到午时。城仓的钟我听着数完的。"
    "尼基塔斯抽出科斯塔斯的旧私册，直接翻到中间一页。"
    "页脚有一枚按下去的墨点，边缘毛糙。"
    $ fv_focus("pyros", "neutral")
    pyros "墨点按得歪，手抖的年份都在这几页。"
    "科斯塔斯伸手去按册页，指腹压住那枚墨点。"
    $ fv_focus("syros", "neutral")
    syros "这一夜，你没收瓶。"
    syros "你自己说的，那夜利息照记。"
    syros "那夜城头换防，鼓响到三更。"
    $ fv_focus("pyros", "neutral")
    pyros "鼓声不影响墨点。手抖只认手。"
    pyros "照记，我从不让账等人。"
    "科斯塔斯在页脚又按了一枚墨点，位置和旧的对齐。"
    "灯焰把两枚新墨点的影子投在册页上，一深一浅。"
    "Asbolos在新页落了第一行字，笔迹细而直。"
    "笔尖离纸时带着一点墨丝，他用爪背抹掉了。"
    "他把簿册侧过来给尼基塔斯看，尼基塔斯盯着看了一阵。"
    "科斯塔斯数着架上第二格的瓶，指尖隔空点过去，点到第五下停住。"
    $ fv_focus("syros", "neutral")
    syros "第五瓶的格底有一圈旧蜡印，是前一批留的。"
    $ fv_focus("pyros", "neutral")
    pyros "旧蜡印不动。架记的东西比人多。"
    $ fv_focus("syros", "neutral")
    syros "四瓶旧账，一瓶今夜。"
    syros "今夜这瓶封完，数目就齐了。"
    $ fv_focus("pyros", "neutral")
    pyros "齐不了，你腕上的纹是新债。"
    pyros "新债我照例先记账，后收瓶。"
    $ fv_focus("syros", "neutral")
    syros "先记账好。记了账的东西，跑不了。"
    $ fv_focus("pyros", "neutral")
    pyros "跑不了的是册。跑得了的是记册的手。"
    "科斯塔斯的笑没放出来，耳朵贴得更低。"
    $ fv_focus("syros", "neutral")
    syros "你先记着也好。"
    syros "记着的东西，不会自己长出别的数。"
    "Asbolos从翼影里捧出一只空瓶，瓶塞用蜡浸过，放在案角。"
    "尼基塔斯俯身凑近那只空瓶，鼻端停了一息，随即直起身。"
    $ fv_focus("pyros", "neutral")
    pyros "蜡味正，能封得住今夜。"
    "他抬爪，把第二格里第一只瓶转了半圈，让标签朝外。"
    pyros "标签朝外，往后你认瓶，我不必每次都来闻。"
    "科斯塔斯伸手抚平私册卷起的页角，在页脚补按了一枚墨点。"
    "Asbolos 在簿册新页落完最后一笔，合上册子，压在臂弯。"
    "案角那只空瓶立在黄铜匣旁边，瓶身映出架上第二格的空位。"
    "尼基塔斯把私册推回案心，册脊对着灯。"
    pyros "册子留下，人可以歇。巢里有热水。"
    $ fv_focus("syros", "neutral")
    syros "不歇。回程的雾更重。"
    "簿册末行记着：成瓶四只，温过一只，空格占了大半，在册的人两个。"
    "Asbolos捧着封好蜡的新瓶走向瓶架，步幅轻得没惊动案上的灯。"
    "他把瓶身举到灯前照了照，搁进第二格的空位里。"
    "瓶底与木格相触，只磕出一声闷响。"
    "他伸手摆正瓶子，让标签朝外。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯立在架前，竖瞳先落在瓶口的蜡上，又落到标签的空白处。"
    pyros "标签空着，往后翻旧账时，这一格会先骗我。"
    "他自袖中抽出一支细笔，蘸了案上的墨。"
    "爪尖捏着笔杆，在标签上一笔一笔写下三个字。"
    "最后一笔收得轻，纸面上只压出浅口。"
    "字落完，他把瓶转回半圈，标签正对架外。"
    "他吹了吹字迹，墨色一点点沉进纸纹里。"
    pyros "莱奥斯的脸。这一格从今夜起，记这个名目。"
    $ fv_focus("syros", "serious")
    "科斯塔斯抱着契约匣站在案侧，听见那三个字，指腹在匣盖上收紧了一分。"
    "他抿了下嘴，才敢开口。"
    $ fv_focus("syros", "neutral")
    syros "这瓶是我带来的。蜡我认得，是我自己浸的。"
    "他把怀里的私册抽出来，翻到记蜡的那页。"
    syros "蜡的方子也在这页。你可以验。"
    $ fv_focus("pyros", "neutral")
    pyros "验过的东西才上架。今夜验过了。"
    pyros "蜡是你的，格是我的。"
    "科斯塔斯把契约匣换到左臂，腾出右手，朝第二格伸过去。"
    "指尖离瓶身还差半掌，尼基塔斯的爪先落了下来。"
    "那只瓶离开木格，收进暗红的翼膜底下，连蜡味都被翼影盖住。"
    "翼膜垂下来，把第二格整个罩住，架上只余四只瓶的轮廓。"
    pyros "科斯塔斯，你的手停在这里。"
    "竖瞳缩成一线，架前的灯在他眼里压成两个细点。"
    $ fv_focus("syros", "neutral")
    syros "还我。"
    $ fv_focus("pyros", "neutral")
    pyros "这些都是你的。我不看。只收着。"
    $ fv_focus("syros", "neutral")
    syros "收着和拿走，在账上是两个名目。"
    $ fv_focus("pyros", "neutral")
    pyros "在架上也是。瓶在你手里会碎，在我翼下不会。"
    $ fv_focus("syros", "neutral")
    syros "我核过。瓶就这么几只，格空着一大片，多出来的我接不上。"
    $ fv_focus("pyros", "neutral")
    pyros "接不上，便一格一格来。今夜先收这一只。"
    $ fv_focus("syros", "neutral")
    syros "下一格呢。"
    $ fv_focus("pyros", "neutral")
    pyros "下一格的事，下一格再议。"
    "Asbolos把簿册翻开一页，笔尖落在末行之下，添了一行。"
    "他没有抬眼，也没有出声，写完便把册子重新压回臂弯。"
    "那行字比前头的都短，末尾没有墨点。"
    "科斯塔斯的手停在半空，收回来，按在自己胸口。"
    $ fv_focus("syros", "neutral")
    syros "标签是你签的。签了，这瓶便算你的账。"
    $ fv_focus("pyros", "neutral")
    pyros "从头到尾，都是我的账。你只是接得下手的那一笔。"
    $ fv_focus("syros", "neutral")
    syros "接下手的人，也有接不下的日子。"
    $ fv_focus("pyros", "neutral")
    pyros "有。那些日子我替你收着。"
    "翼膜底下透出一点蜡的黄，随即又被暗红盖住。"
    "科斯塔斯退回案边，重新抱紧契约匣，把匣角抵在肋下。"
    "他在私册页脚又按了一枚墨点，按得很轻。"
    "灯花爆了一声，瓶架上第二格的标签朝外立着，字迹未干。"
    "灯焰压低半分，第二格的木框在墙上投出一道直影。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯俯身，凑近第二格里那只新瓶，鼻端离瓶口只余一指。"
    pyros "蜡封还软，字迹未干，跟刚出笼的糕一样，急不得。"
    "他退开半步，让灯焰的角度正照在蜡封上。"
    "他直起身，长尾在砖地上拖出半圈，停在科斯塔斯脚边。"
    pyros "科斯塔斯，念一遍标签。"
    $ fv_focus("syros", "neutral")
    syros "不念。"
    "契约匣往怀里又收紧一分，匣角硌进肋下。"
    syros "你验账先翻最容易造假的那本，这个我懂。"
    syros "我算过，标签签了名，内容便是瓶的，不是口的。"
    "尼基塔斯的竖瞳收细了一线，随即又松开。"
    $ fv_focus("pyros", "neutral")
    pyros "嘴上长进了。手上的呢。"
    "科斯塔斯把袖口拢紧，指尖在袖内蜷了一下。"
    "他抬爪，指了指案角那把旧木勺。"
    "科斯塔斯先一步伸手，把勺抢进怀里，压在契约匣上面。"
    $ fv_focus("syros", "neutral")
    syros "这把不进账。"
    $ fv_focus("pyros", "neutral")
    pyros "我没说要。"
    "爪尖在案沿敲了一下，节奏和翻册时一样。"
    "尼基塔斯收爪入袖，在案前坐下，袍摆铺开半张桌面。"
    pyros "Asbolos，取底册。"
    "灰猫从翼影里出来，脚步没有声音，臂弯里的簿册已经翻开到中段。"
    "他把册子摊在案上，转了个方向，字面朝着尼基塔斯，退开半步站定。"
    "尼基塔斯一页页翻过去，爪尖只在纸角停顿，从不压住字。"
    pyros "第九年，围城，仓粮账。你把三笔亏空并成一笔报。"
    $ fv_focus("syros", "neutral")
    syros "并账是上头的意思。"
    $ fv_focus("pyros", "neutral")
    pyros "签名是你的。"
    "科斯塔斯的呼吸停了半拍，随即又接上，比刚才快。"
    "科斯塔斯把私册往怀里挪了半寸，纸角贴着匣面。"
    $ fv_focus("syros", "neutral")
    syros "那笔我认。数目我核过三遍，页脚有墨点。"
    "尼基塔斯把册子转回半圈，爪尖点在页脚。"
    $ fv_focus("pyros", "neutral")
    pyros "三枚墨点，深浅不一。第一枚是你按的，后两枚不是。"
    "科斯塔斯凑近去看，指腹悬在纸面上方，没有落下。"
    $ fv_focus("syros", "sad")
    syros "……仓里还有副手。"
    $ fv_focus("syros", "neutral")
    syros "他不点墨。"
    "尼基塔斯把册页翻回半页，页脚第二枚墨点墨色发青。"
    $ fv_focus("pyros", "neutral")
    pyros "青墨是教会发的那种。城仓领过三回。"
    $ fv_focus("syros", "neutral")
    syros "领过。发下来没人用。"
    $ fv_focus("pyros", "neutral")
    pyros "没人用的墨，在纸上用出了两枚。"
    "案上的灯焰歪了一下，随即直回来。"
    "案上灯花又爆了一声，第三格的格底还空着，木色发浅。"
    "Asbolos 把另一本薄册压上桌面，翻到空白页，笔搁在页脊。"
    pyros "先记着，不算旧账。"
    pyros "今夜只算今夜这一瓶。"
    $ fv_focus("syros", "neutral")
    syros "只算一瓶，我接得住。"
    $ fv_focus("pyros", "neutral")
    pyros "接得住，就慢慢算。巢里的夜长。"
    $ fv_focus("syros", "neutral")
    syros "夜长好。夜里城仓的鼓不响。"
    "他起身，绕过案角，长尾扫过砖缝，停在新瓶之前。"
    "瓶里没有光，蜡封挡着，里头只是一团沉着的暗。"
    "尼基塔斯隔着瓶身看了很久，竖瞳在暗里缩成两道细线。"
    $ fv_focus("pyros", "neutral")
    pyros "封进去的时候，你在场。"
    $ fv_focus("syros", "neutral")
    syros "在场。"
    $ fv_focus("pyros", "neutral")
    pyros "他愿意。"
    $ fv_focus("syros", "neutral")
    syros "……他自己开的口。"
    "科斯塔斯说完，绷住脸，才把后半句接上。"
    syros "我问过两遍。"
    "翼膜底下的黄又透出来一点，这次停得久些。"
    $ fv_focus("pyros", "neutral")
    pyros "问两遍，是怕他改口，还是怕你改口。"
    "科斯塔斯没有答，把契约匣换到左臂，右手覆上怀里的木勺。"
    "科斯塔斯按住匣扣，扣鼻内侧的指痕对着灯。"
    $ fv_focus("syros", "neutral")
    syros "两遍都问完了，他才点头。"
    $ fv_focus("pyros", "neutral")
    pyros "点头的份量，簿上怎么折。"
    $ fv_focus("syros", "neutral")
    syros "折不了。人点头不是数。"
    $ fv_focus("pyros", "neutral")
    pyros "不是数的东西最贵。这一条我懂。"
    "Asbolos的笔尖落回簿册，添了一行小字，随即停住。"
    "他抬眼看了看尼基塔斯，又把笔搁下。"
    pyros "写。"
    "Asbolos重新落笔，写完，把册页吹了吹，合上。"
    "尼基塔斯的爪搭上瓶架第二格的边框，指腹在木料上按了按。"
    pyros "木料是新换的，格深比旧格深一寸。"
    "科斯塔斯伸手在格框上比了比，指节抵着格底。"
    $ fv_focus("syros", "neutral")
    syros "深一寸，塞标签的地方就宽。"
    syros "宽的地方，改字容易。"
    "尼基塔斯转过头来，金眼落在科斯塔斯脸上，停了三息。"
    $ fv_focus("pyros", "neutral")
    pyros "你防的不是我改，是我验。"
    $ fv_focus("syros", "neutral")
    syros "……都防。"
    "他把勺从怀里挪出来半寸，看了看，又塞回去。"
    syros "账我认。瓶我不碰。"
    syros "从今夜起，这瓶架上的进出，你亲自过目。"
    $ fv_focus("pyros", "neutral")
    pyros "过目的规矩老。我年轻时就守过这条。"
    $ fv_focus("syros", "neutral")
    syros "龙也讲规矩。"
    $ fv_focus("pyros", "serious")
    pyros "讲。规矩比誓言耐用。"
    "尼基塔斯笑意只在眼角动了一下，袍袖垂落，盖住爪背。"
    $ fv_focus("pyros", "neutral")
    pyros "好。那么第一件，把你怀里那把勺，放到灯下我看一眼。"
    "科斯塔斯的手停在勺柄上，指节慢慢泛白。"
    $ fv_focus("syros", "neutral")
    syros "看，还是闻。"
    $ fv_focus("pyros", "neutral")
    pyros "先看。闻是下一步。"
    "Asbolos把簿册抱回臂弯，往翼影里退了半步，站定不动。"
    "灯花矮下去，第二格的影子在砖地上拉长，搭上空着的第三格。"
    "科斯塔斯低头看勺，勺柄上有一道旧刻痕，指腹顺着划了一遍。"
    "他把勺搁上桌面，推到灯光边缘，手没有离开柄尾。"
    $ fv_focus("syros", "neutral")
    syros "只看勺身。柄上有我的记号。"
    "灯焰把勺柄的亮圈照出来，位置正好在虎口压的地方。"
    "尼基塔斯俯身，凑近木勺，鼻端几乎贴上勺沿。"
    "他的竖瞳猛地缩细，长尾在砖地上停住不动。"
    $ fv_focus("pyros", "sad")
    pyros "……这不是旧木。"
    $ fv_focus("syros", "neutral")
    syros "是旧木。九年了。"
    $ fv_focus("pyros", "neutral")
    pyros "旧木没有松脂气。"
    "他把爪收进袍袖，退了半步，给勺让出灯下的位置。"
    "科斯塔斯把勺从灯下抓回来，重新抱进怀里，契约匣压在最外。"
    $ fv_focus("syros", "neutral")
    syros "换过一截柄。"
    syros "只剩这些，别的没换。"
    $ fv_focus("pyros", "neutral")
    pyros "接得上的话，你总说半截。"
    $ fv_focus("syros", "neutral")
    syros "半截够用。整句太长，夜里的仓房放不下。"
    "尼基塔斯直起身，没有再伸手，只把袍袖拢了拢。"
    $ fv_focus("pyros", "neutral")
    pyros "换柄那日，谁经的手。"
    $ fv_focus("syros", "neutral")
    syros "我自己削的。"
    syros "仓里夜里冷，我想着……接得上就接。"
    "他没有把话说完，把脸偏向灯那侧，眼下反噬纹在光里深了一层。"
    "纹路的走向从腕骨斜上，到袖口分成两股细线。"
    "Asbolos在簿册上又落了一笔，写得很短。"
    "瓶里没有光，蜡封下的暗沉着，标签朝外，字迹半干。"
    "尼基塔斯的爪从袖中伸出来，指尖朝第二格的标签虚点了一下，没有碰到纸。"
    $ fv_focus("pyros", "neutral")
    pyros "字干之前，再核对一遍。"
    pyros "Asbolos看着。科斯塔斯，你念。"
    "他走到灯前，把私册翻开到新页，垫在臂弯里。"
    "科斯塔斯抬头，抿了下嘴，才开口。"
    $ fv_focus("syros", "neutral")
    syros "念哪一行。"
    $ fv_focus("pyros", "neutral")
    pyros "从名字那一行念起。"
    "科斯塔斯把契约匣搁上案角，松开手，走到瓶架前站定。"
    "他伸手扶正标签，指腹避开字迹，只压着纸边。"
    "Asbolos翻开簿册，笔尖悬在页面上方，等他出声。"
    "灯花又爆了一声，科斯塔斯的影子投在第二格上，盖住了半个瓶。"
    "他清了清嗓子，念出名字那一行的第一个字。"
    "念到第三个字，他停住，回头看了一眼案角那把木勺。"
    $ fv_focus("syros", "neutral")
    "案角那把木勺搁在灯影边缘，勺柄磨得发亮。"
    "亮圈的边缘有一道新磕的浅口，白茬没上蜡。"
    syros "这行的字，是我刻的还是他刻的。"
    $ fv_focus("pyros", "neutral")
    pyros "你念你的。"
    "科斯塔斯呵了口气，把标签擦净，重新站直。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯站在架子另一侧，先朝空气里嗅了一下，才把手搭上第二格的横板。"
    "他的爪尖顺着木纹划过去，停在一只窄颈瓶的标签下缘。"
    pyros "这一行不是你的。刻痕起笔太深，收笔又浅。"
    "科斯塔斯把自己的手翻过来，对着灯比了比起笔的角度。"
    $ fv_focus("syros", "neutral")
    syros "我的起笔浅。仓里的纸糙，用力大会破。"
    $ fv_focus("pyros", "neutral")
    pyros "破的纸也入过架。破口都在你那一批。"
    $ fv_focus("syros", "neutral")
    syros "起笔深是怕纸滑。"
    $ fv_focus("pyros", "neutral")
    pyros "怕纸滑的人，会先按住纸。"
    "科斯塔斯低头看自己的指尖，指腹上还留着一点墨。"
    "Asbolos把簿册翻过一页，笔尖落下，记了一个字。"
    $ fv_focus("syros", "neutral")
    syros "第三格的签，我认得一半。"
    $ fv_focus("pyros", "neutral")
    pyros "一半。"
    $ fv_focus("syros", "neutral")
    syros "另一半是我认错过的那些。"
    $ fv_focus("pyros", "neutral")
    pyros "认错的记在哪。"
    $ fv_focus("syros", "neutral")
    syros "不记。认错的夜里没有账。"
    $ fv_focus("pyros", "neutral")
    pyros "没有账的夜，我架上替你留着格。"
    "尼基塔斯竖瞳在灯下缩了一线，又放开。"
    "他取下那只窄颈瓶，凑到鼻端，闻了闻瓶塞。"
    pyros "塞子是新削的，瓶里是旧的。谁换的塞。"
    "他把那只瓶放平，塞口的蜡线对着灯转了半圈。"
    "科斯塔斯的手先伸出去，半路收了回来，改而抱住案角的契约匣。"
    $ fv_focus("syros", "neutral")
    syros "去年雨季，塞子裂了三只。"
    syros "我换了。账上有记。"
    $ fv_focus("pyros", "neutral")
    pyros "账上有，签上没有。"
    "科斯塔斯把私册翻到雨季那几页，纸页边角卷着。"
    $ fv_focus("syros", "neutral")
    syros "雨季的账字挤，行距只有半指。"
    $ fv_focus("pyros", "neutral")
    pyros "行距挤不影响签。签是手的事。"
    "Asbolos从臂弯里抽出一张薄页，递到尼基塔斯手边，不出声。"
    "薄页的上缘盖着一方白庭的印，印色偏旧。"
    "印下是一道旧令的格式，令头两个字刀口发钝。"
    "名字那一栏空着，栏线的墨还齐整。"
    "科斯塔斯的视线扫过那道空栏，在栏线上停了一息。"
    $ fv_focus("syros", "neutral")
    syros "猎龙令。名字还空着。"
    $ fv_focus("pyros", "neutral")
    pyros "空着的名字，比填了的名字长。"
    "尼基塔斯接过来，扫了一眼，折起，压进簿册当前那页下面。"
    pyros "念下去。方才停在哪一个字。"
    $ fv_focus("syros", "neutral")
    syros "第四个字。"
    "科斯塔斯重新凑近标签，呵了口气，用袖角擦了擦，再看。"
    "擦过之后，签上的爪刻显出一道极细的旧裂纹，斜着穿过第二个字。"
    syros "这道裂，上回没看见。"
    $ fv_focus("pyros", "neutral")
    pyros "上回你数的是瓶，这回你数的是签。"
    "科斯塔斯抿了下嘴，才把话接上。"
    $ fv_focus("syros", "neutral")
    syros "我算过，一只瓶一道签，一道签一刻字。缺一列，就是缺一夜。"
    "他数完，指尖在格框上停住，没有落下去。"
    $ fv_focus("pyros", "neutral")
    pyros "数目对得上，手对不上。"
    "尼基塔斯把瓶放回格中，尾巴尖在地面拖了一下，停住。"
    "他用两根爪指把标签拨正，纸边对齐格框，一点不差。"
    pyros "Asbolos，这一格记几只。"
    "Asbolos伸出爪掌，隔着格框虚点了一遍，随后翻开簿册，指给他看。"
    "册上一列数字，末尾按着一个墨点，墨点旁边另有一个更小的爪痕。"
    $ fv_focus("syros", "neutral")
    syros "那是谁按的。"
    $ fv_focus("pyros", "neutral")
    pyros "记数的人按墨点，验数的人留爪痕。规矩是老规矩。"
    $ fv_focus("syros", "neutral")
    syros "我从来没在册上留过东西。"
    $ fv_focus("pyros", "neutral")
    pyros "所以这一格不是你的账。"
    "科斯塔斯把私册合上，指腹压着封皮压了两次。"
    "灯花爆了一声，第二格的瓶影在墙上齐齐晃了一晃。"
    "科斯塔斯把契约匣抱紧了些，匣角硌进胸口。"
    $ fv_focus("syros", "neutral")
    syros "缺的那一列，接得上接不上。"
    $ fv_focus("pyros", "neutral")
    pyros "签在，就接得上。签的刻痕不在，就另算。"
    "Asbolos合上簿册，压回臂弯，退到翼膜投下的那片暗影里。"
    "科斯塔斯又看向案角的木勺，这一回走过去，把勺捞进怀里。"
    "勺柄贴着他的旧袍，蹭出一道浅浅的折痕。"
    pyros "勺先放回案上。签还没念完。"
    $ fv_focus("syros", "neutral")
    syros "勺不离手，我念得稳些。"
    "尼基塔斯没接话，竖瞳转向他，又转向架。"
    $ fv_focus("pyros", "neutral")
    pyros "那就抱着念。从第四个字起。"
    "科斯塔斯把木勺抱正，指尖在柄上认了认位置，重新凑近第三格。"
    "他念出第四个字，声音压得低，落进瓶子之间的空处。"
    "Asbolos在暗影里翻开簿册，笔尖重新悬到页面上方。"
    pyros "慢些。Asbolos的笔跟得上，我的耳朵不必赶。"
    "科斯塔斯念完这一行，在页脚的位置比了一下，那里没有纸，只有架板。"
    $ fv_focus("syros", "neutral")
    syros "这行对上了，数目齐。"
    $ fv_focus("pyros", "neutral")
    pyros "签呢。"
    "他弯下腰，鼻端凑近第三格最末一只瓶的标签，闻了闻。"
    pyros "墨是新磨的，刀口是旧的。这一签，描过。"
    $ fv_focus("syros", "neutral")
    syros "描过也是原字。"
    $ fv_focus("pyros", "neutral")
    pyros "描过就是补过。补过的账，我按补过的算。"
    $ fv_focus("syros", "neutral")
    syros "补过的字，笔锋比原来的钝。"
    $ fv_focus("pyros", "neutral")
    pyros "钝的部分算磨损。磨损也记账。"
    "Asbolos递来一张薄页，尼基塔斯接了，看一眼，折进册页里。"
    $ fv_focus("syros", "neutral")
    syros "补的时日我记不全。"
    $ fv_focus("pyros", "neutral")
    pyros "记不全的部分，从今夜起归我记。"
    "科斯塔斯低头看勺柄的旧刻痕，指腹停在那道痕上。"
    $ fv_focus("syros", "neutral")
    syros "归你记的东西，往后我还能翻吗。"
    $ fv_focus("pyros", "neutral")
    pyros "能。翻的时候我在场。"
    $ fv_focus("syros", "neutral")
    syros "在场好。账房有人，账不慌。"
    "科斯塔斯抱紧木勺，指腹在柄上摩挲了一个来回。"
    "灯芯矮下去一截，第三格最末那只瓶的标签边角翘起。"
    "Asbolos伸出爪尖，把那翘起的边角抚平，动作没有一点声响。"
    "他把簿册合好，退回翼影，站姿和先前分毫不差。"
    "尼基塔斯伸出爪尖，把第三格那排瓶逐个拨正，停在末尾那只。"
    $ fv_focus("pyros", "neutral")
    pyros "科斯塔斯。这一格，从头到尾，都是你的东西。"
    "灰猫捧着簿册上前一步，翻开，指腹按住某一行，没有出声。"
    "尼基塔斯垂眼看那行字，竖瞳慢慢收窄。"
    pyros "你交割进来的记忆，缺一段。"
    $ fv_focus("syros", "neutral")
    syros "缺的那段，我记得在城里。"
    $ fv_focus("pyros", "neutral")
    pyros "城里的账我收不到。架上只入送到巢里的。"
    $ fv_focus("syros", "neutral")
    syros "那缺的一段，就先挂着。"
    $ fv_focus("pyros", "neutral")
    pyros "挂着也是账。挂账要留位子。"
    "他抬爪，指向瓶架最下一排尽头的那格。"
    "那一格的木色比别处都浅，格底干净，连蜡印都没有。"
    "摆进来的新瓶釉色还没褪，第三格空着，格底只积了一线薄灰。"
    pyros "第三格。留给还没送到的。"
    $ fv_focus("syros", "neutral")
    syros "还没送到的，是什么。"
    $ fv_focus("pyros", "neutral")
    pyros "送到了，签上会写。没送到，我不猜。"
    "科斯塔斯看向那格空位，指腹在勺柄的亮圈上按了一下。"
    "他退了半步，把契约匣重新抱回胸前，匣角对着心口。"
    $ fv_focus("syros", "neutral")
    syros "空格也记账么。"
    $ fv_focus("pyros", "neutral")
    pyros "空格记在牌上。牌挂在架头，进出都过目。"
    "尼基塔斯走向架头，取下那方旧木牌，翻到背面。"
    "背面只有旧凿痕，没有字。"
    "他从袖中抽出细笔，在牌面落下一行。"
    pyros "第三格：空。"
    "写完，他把木牌挂回架头的钉子上，牌面朝外。"
    "灯焰晃了一下，木牌的影子落在第三格的格底。"
    pyros "今夜的账到此。册归Asbolos，瓶归架，人归你。"
    $ fv_focus("syros", "neutral")
    syros "人归我。这句倒新鲜。"
    $ fv_focus("pyros", "neutral")
    pyros "账房的话都旧，只是你头一回听。"
    # 回读：ch09 方位情报口径在此影响龙对他的回话（交出真方位 / 谎报在北两路径可见不同一句）
    if flag_ch09_B_交出真方位:
        "尼基塔斯报方位时直截了当，金眼没离开他的脸。"
    elif flag_ch09_A_谎报龙巢在北:
        "尼基塔斯念方位时顿了半息，尾尖在案腿上收了一下。"
    if wire_auto:
        $ flag_ch12_A_提议把国库副 = True
    else:
        menu:
            "提议把国库副本也存进龙巢":
                $ flag_ch12_A_提议把国库副 = True
                jump vn5_ch12_a
            "只讨还一只瓶":
                $ flag_ch12_B_只讨还一只瓶 = True
                jump vn5_ch12_b
            "默记瓶架排布":
                $ flag_ch12_C_默记瓶架排布 = True
                jump vn5_ch12_c
    jump vn5_ch13

label vn5_ch12_a:
    # ROUND3 vn5_ch12_a
    $ flag_ch12_A_提议把国库副 = True
    "科斯塔斯提议把国库副本一并存进龙巢记忆瓶架，封皮朝外摆进空出的格位。"
    "尼基塔斯点头，长尾绕过案腿，替他指了第三道刻痕那格。"
    "副本落架时他扶了一把，封皮与格沿对齐，压上刻痕记号。"
    "从此那格摆着副本，日后凭格位可取比对，不必再翻包袱。"
    "瓶架木味混着墨味，他把落架的位置记进心里，又报给米海尔。"
    "灯影里格位空出的那一道，被副本的封皮填满了。"
    jump vn5_ch13
label vn5_ch12_b:
    $ flag_ch12_B_只讨还一只瓶 = True
    jump vn5_ch13

label vn5_ch12_c:
    # ROUND3 vn5_ch12_c
    $ flag_ch12_C_默记瓶架排布 = True
    "科斯塔斯没开口要副本，只默记瓶架排布：哪格空着，哪格压第几道刻痕。"
    "他把格位次序记在心里，爪沿案面虚点，一一对应过去。"
    "副本没上架，那格只落了一层薄灰，他没伸手去摆。"
    "尼基塔斯看他只记不讨，没多话，把空格让在原处。"
    "离开瓶架时他回头记了一遍，灰线、刻痕、格宽都对上。"
    "日后要比对，只能凭记忆复述排布，架上没有第二份副本。"
    jump vn5_ch13
label vn5_ch13:
    $ fv_bgm("suspense")
    scene bg vn5_011
    # ROUND3 next-vn5_ch13
    if flag_ch12_A_提议把国库副:
        "瓶架那格摆着国库副本，封皮朝外，压着第三道刻痕。"
    elif flag_ch12_C_默记瓶架排布:
        "那格瓶架空着，副本没上架，格底只落一层薄灰。"
    # CG: cg_vn5_ch13_01
    $ fv_focus("milos", "neutral")
    "账房里点着七盏酒，灯芯都挑到最亮。"
    call vn5_cg_mount_cg13  # CG 挂载: cg13
    "契约摊在案上，皮面翘起一角，被墨囊压住。"
    "米海尔坐下时没有声音，尾巴从袍角底下绕出来，搭在凳腿上。"
    $ fv_focus("syros", "serious")
    "科斯塔斯站在案侧，契约匣抱在胸前，指节扣着匣沿。"
    "米海尔把圆眼镜扶正，先取放大镜，对准契首的小字。"
    $ fv_focus("milos", "neutral")
    milos "先读小字。"
    "他眯起眼，镜片沿着行间一格一格挪。"
    $ fv_focus("milos", "serious")
    milos "第 三 行写着，兑付以簿册所载为准。"
    $ fv_focus("milos", "confident")
    milos "不是以银两所载为准。"
    "科斯塔斯的耳朵压低了一线。"
    $ fv_focus("syros", "neutral")
    syros "簿册。"
    $ fv_focus("syros", "serious")
    syros "哪一册。"
    $ fv_focus("milos", "neutral")
    milos "第 四 行写着，簿册由执笔人续录。"
    milos "执笔人签押在第九行。"
    "放大镜停在第九行，爪尖点在花押的最后一笔上。"
    milos "这一笔收锋向左，同第 七 行的押纹出自一只手。"
    $ fv_focus("syros", "confident")
    syros "第七行是保人。"
    $ fv_focus("syros", "neutral")
    syros "保人和执笔人，一只手。"
    "科斯塔斯把契约匣又抱紧了些，笑了半声才接着出声。"
    syros "我算过配给簿。"
    syros "续录的册子接不上旧账。"
    "米海尔没接这句，爪尖顺着行序往下按，按到末行就停住不放。"
    $ fv_focus("milos", "neutral")
    milos "末行写着，契随皮走，字改皮不改。"
    milos "这句把整张契钉死了。"
    "他放下放大镜，把契皮两边捧起，举进七盏酒的焰光中间。"
    "焰光从背面透过来，皮面上浮出一层浅浅的旧划痕。"
    milos "看这里。"
    milos "旧字被刮过，刮口比现存文字宽两指。"
    "科斯塔斯凑近半步，呵了口气，又退回原位。"
    $ fv_focus("syros", "neutral")
    syros "宽两指。"
    syros "原来写的是什么。"
    $ fv_focus("milos", "neutral")
    milos "我读不出来。"
    milos "但撕口残片对得上刮口的边。"
    "他从袖里摸出墨囊，解开绳，倒出一枚指甲大的皮屑在案上。"
    milos "残片上存半个 字，墨色比正文旧。"
    "他把残片凑到刮口，边缘严丝合缝地咬在一起。"
    "科斯塔斯盯着那半个字，尾巴梢在匣面上扫了一下，又停住。"
    $ fv_focus("syros", "neutral")
    syros "半个字。"
    syros "剩下半个在哪。"
    $ fv_focus("milos", "neutral")
    milos "第 十一 行之后，纸被裁掉一指宽。"
    milos "裁口是刀口，不是撕口。"
    "米海尔把契皮放平，重新压回墨囊底下。"
    milos "契面作数的是皮，不是字。"
    milos "字能刮，裁口改不掉。"
    "他伸出爪尖，抵在裁口的位置，指尖按住不动。"
    milos "要毁契，得连皮一起毁。"
    $ fv_focus("syros", "neutral")
    syros "皮在你手里。"
    $ fv_focus("milos", "neutral")
    milos "现在在。"
    milos "第三 日前，未必在。"
    "科斯塔斯低头看匣，又抬眼看案上的契，下颌紧了一下。"
    $ fv_focus("syros", "neutral")
    syros "第三 日。"
    syros "兑付那日。"
    "米海尔把墨笔搁在指边，笔尖朝外，不放回笔架。"
    $ fv_focus("milos", "neutral")
    milos "第 十二 行写着，逾期一日，簿册收归执笔人。"
    milos "执笔人的花押，一只手，两个押位。"
    "七盏酒里有一盏的芯爆了个花，火光晃了晃，又稳住。"
    "米海尔等火稳了，才把放大镜重新压回第一行。"
    milos "从行首再读一遍。"
    milos "你看着押纹。"
    "科斯塔斯松开一只手，把匣往案上挪了半寸，指头点在第九行的花押上。"
    $ fv_focus("syros", "neutral")
    syros "我看着。"
    "焰光把两个影子投在墙上，一高一低，都压着那张契。"
    "米海尔把放大镜沿着第九行往下推，一行，又一行。"
    "镜沿压过契皮，皮面被灯焰烘得发软，边角翘起。"
    $ fv_focus("milos", "neutral")
    milos "第十行：粮价折算，照城仓旧例。"
    milos "第十一行：折算差额，归执笔人垫付。"
    "科斯塔斯的手指停在花押上没动，尾巴垂到椅腿边，尾尖白毛扫了一下地面。"
    $ fv_focus("syros", "neutral")
    syros "垫付这一条，接不上。"
    syros "我算过，第九年的账，没有一笔差额进过我的私册。"
    "米海尔把镜片又压低了半寸，几乎贴在皮面上。"
    "镜下的小字比正文细了一半，墨色淡，笔画挤在一起。"
    "他眯起眼，眼睛眯成一条线，呼吸放慢了。"
    "爪尖从案边拈起墨笔，在第十二行下方点了一个定位。"
    $ fv_focus("milos", "neutral")
    milos "第十二行末尾，还有半行。"
    milos "那半行不占行位，写在行距里。"
    "科斯塔斯把上半身倾过去，鼻尖几乎碰到镜框。"
    $ fv_focus("syros", "neutral")
    syros "行距里能写字。"
    syros "写给谁看的。"
    $ fv_focus("milos", "neutral")
    milos "写给会读的人。"
    "米海尔运笔，墨圈沿着那半行小字走了一圈，起笔和收笔叠在一处。"
    "圈里两个字，比别处小，比别处淡。"
    "他把笔搁回指边，笔尖朝外。"
    milos "愿望。"
    milos "不是许愿。是愿望，名词，不是动词。"
    "科斯塔斯盯着那个墨圈，抿了下嘴，才出声。"
    $ fv_focus("syros", "neutral")
    syros "名词和动词，在契约里有什么分别。"
    $ fv_focus("milos", "neutral")
    milos "动词要履约。"
    milos "名词只登记。"
    "灯焰又爆了一下，科斯塔斯的耳朵抖了抖，左耳烧缺的那半边缺口对着火光。"
    "米海尔把放大镜从契皮上拿开，转了半圈，镜柄朝外，递过去。"
    "镜柄侧刻着小字“先读小字”，被指腹磨得发亮，递过来时刻字朝着狐。"
    milos "你自己看。"
    "科斯塔斯腾出一只手接镜，契约匣顺势抱回胸前，抱得比先前紧。"
    "他把镜片举到墨圈上方，又凑近七盏酒的焰光。"
    "焰光从皮面底下透上来，小字在光里泛出深浅两层墨。"
    "他看了一遍，把镜子放低，眨了眨眼，再看第二遍。"
    "眼下反噬纹随着皱眉的动作显出来，深了一层。"
    $ fv_focus("syros", "neutral")
    syros "字太小。"
    syros "笔画叠着，我数不出笔顺。"
    $ fv_focus("milos", "neutral")
    milos "从右往左读，不要顺着行走。"
    "科斯塔斯又举镜，这一次呵了口气，抹了抹镜面，再举。"
    "看了一阵，手肘撑上案沿，镜片离皮面不到两指。"
    $ fv_focus("syros", "neutral")
    syros "我还是读不出。"
    syros "你读给我。"
    $ fv_focus("milos", "neutral")
    milos "我自己读，和我替你读，是两回事。"
    $ fv_focus("syros", "neutral")
    syros "两回事在账上是两个科目。"
    syros "科目要结清。"
    "米海尔没有接这句，尾巴压住了袍角。"
    "他把墨笔往指边挪了半寸，没有拿起来。"
    $ fv_focus("milos", "neutral")
    milos "微缩字是花押的配锁。"
    milos "认押的人认得出，认字的人认不出。"
    $ fv_focus("syros", "neutral")
    syros "你是书记官，你认得出。"
    $ fv_focus("milos", "neutral")
    milos "我认得出押。"
    milos "这半行，押和字锁在一起，我只押不字。"
    "科斯塔斯把镜子放在案上，镜面朝上，焰光在镜片里晃。"
    "他伸手去够契皮，指头捏住了右下角。"
    "米海尔的爪尖落下去，按住末行，一个指节压着一个字。"
    "皮面在他爪下绷平，墨圈的边缘压出一线浅痕。"
    "两边都没有用力，也都没有松手。"
    "七盏酒里最矮的一盏先暗了，火缩成豆大的一点。"
    "墙上两个影子的手都停在契皮上，一高一低，压着同一个角。"
    $ fv_focus("syros", "neutral")
    syros "契匣在我手里。"
    $ fv_focus("milos", "neutral")
    milos "契皮在末行上。"
    $ fv_focus("syros", "neutral")
    syros "末行归谁。"
    $ fv_focus("milos", "neutral")
    milos "第十二行写着，末行归持镜人。"
    "科斯塔斯看了一眼案上的镜子，镜面朝着他。"
    "他的指头在皮角上松了半分，又捏回去。"
    $ fv_focus("syros", "neutral")
    syros "我不接这个镜。"
    syros "我只想核这一行。"
    $ fv_focus("milos", "neutral")
    milos "核完要过镜。"
    $ fv_focus("syros", "neutral")
    syros "我算过。"
    syros "过一遍镜，就过一次手。"
    "米海尔把爪尖抬起来，只在末行留了一个墨点，位置正压在愿望二字之间。"
    $ fv_focus("milos", "neutral")
    milos "那就不过手。"
    milos "你自己念。"
    "科斯塔斯俯身，鼻尖离墨点一指，嘴唇动了动，没有出声。"
    "焰光把他的影子拉长，影子里的手指还捏着契皮一角。"
    "米海尔把放大镜的镜柄往案心推了半寸，推到科斯塔斯手边，停在够得着的位置。"
    $ fv_focus("milos", "neutral")
    $ fv_focus("syros", "serious")
    "科斯塔斯的手在镜柄上方停了停，指节压了压，还是缩回去了。"
    $ fv_focus("syros", "neutral")
    syros "我念就行。"
    syros "念到哪一行，你跟到哪一行。"
    $ fv_focus("milos", "neutral")
    milos "可以。"
    "米海尔抽出一张空白的对页纸，铺在契皮旁边，墨笔搁在指边。"
    milos "从第十七行起。"
    milos "你念一个字，我落一个字。"
    "科斯塔斯把契皮捧起来，捧得太平，边角向上弯了一道弧。"
    $ fv_focus("syros", "neutral")
    syros "第十七行。"
    syros "甲方让渡，城仓旧簿一册。"
    "米海尔的笔尖落在纸上，四十七划，末笔收得很短。"
    $ fv_focus("milos", "neutral")
    milos "旧簿有编号吗。"
    $ fv_focus("syros", "neutral")
    syros "簿脊内侧，墨写，仓字下加一。"
    "米海尔的爪尖在契皮上移了一行，停在墨点上方半指的地方。"
    $ fv_focus("milos", "neutral")
    milos "第十八行写着。"
    milos "对价另议，由乙定制，不落纸面。"
    $ fv_focus("syros", "neutral")
    syros "对价另议。"
    "科斯塔斯抿了下嘴，才敢把后半句说出来。"
    syros "四个字，折九年的配给簿，折不平。"
    "米海尔把契皮举进七盏酒的焰光，背面对着火，眯眼看了很久。"
    $ fv_focus("milos", "neutral")
    milos "背面没有压印。"
    milos "对价没落印，等于还没结。"
    $ fv_focus("syros", "neutral")
    syros "没结好。"
    syros "没结的账，还能谈。"
    "米海尔把契皮放回案心，撕口残片从袖里滑出来半截，他又推回去。"
    $ fv_focus("milos", "neutral")
    milos "残片是你袖走的。"
    $ fv_focus("syros", "neutral")
    syros "撕口在我手里，撕口就不算数。"
    "契约匣抱紧了些，匣角抵在肋下，尾巴收拢压住袍角。"
    $ fv_focus("milos", "neutral")
    milos "第十九行。"
    "科斯塔斯低头，鼻尖几乎碰到墨点，念到一半停住了。"
    $ fv_focus("syros", "neutral")
    syros "第十九行。"
    syros "乙让渡，愿。"
    "米海尔的笔悬在纸上，一滴墨在笔尖聚起来，没有落。"
    $ fv_focus("milos", "neutral")
    milos "愿字之后。"
    $ fv_focus("syros", "neutral")
    syros "之后是空格。"
    syros "空格后面四个字。"
    "科斯塔斯的手指压住那四个字，压得太用力，契皮凹下去一块。"
    $ fv_focus("milos", "neutral")
    milos "你念，我不看。"
    "焰光晃了一下，七盏酒里有一盏的芯结了花，光暗下去又亮起来。"
    $ fv_focus("syros", "neutral")
    syros "不得转。"
    syros "不得让。"
    syros "不得。"
    "后半截念完之前他抿住嘴，才出声。"
    syros "不得赎。"
    "米海尔的墨笔落下，一行写完，笔杆横搁回指边。"
    $ fv_focus("milos", "neutral")
    milos "第十九行，我录完了。"
    milos "和我先前录的，一字不差。"
    $ fv_focus("syros", "neutral")
    syros "你先前录的，抄的哪一份。"
    $ fv_focus("milos", "neutral")
    milos "抄的你自己核过的那份。"
    "科斯塔斯的手从四个字上挪开，指腹在墨点上蹭了一下，蹭出一点灰。"
    $ fv_focus("syros", "neutral")
    syros "这一行核完了。"
    syros "下面还剩一行。"
    $ fv_focus("milos", "neutral")
    milos "最后一行要过镜。"
    $ fv_focus("syros", "neutral")
    syros "过镜就过手。"
    "米海尔没有接话，把放大镜又往案心推了半寸，镜柄朝他。"
    "科斯塔斯盯着镜柄看了很久，然后伸手，捏住的不是镜柄，是镜片边缘。"
    $ fv_focus("milos", "neutral")
    milos "那样会留指印。"
    $ fv_focus("syros", "neutral")
    syros "留我的，不留它的。"
    "他把镜片举到最后一行上方，手臂绷直，身体往后仰，尽量不靠近案沿。"
    "镜下的字一个一个过，爪垫的纹路映在契皮上，很淡。"
    "科斯塔斯念到倒数第二个词，声音矮了下去。"
    syros "让渡之实。"
    syros "为。"
    "他停了，镜片在指尖转了半圈。"
    $ fv_focus("milos", "neutral")
    milos "为。"
    milos "后面一个词。"
    $ fv_focus("syros", "neutral")
    syros "是交换。"
    "科斯塔斯把最后一个词念完，契皮边缘在他指下弯出一道弧。"
    syros "交换。"
    "米海尔的爪尖落在那行末尾，压住，没有抬起来。"
    $ fv_focus("milos", "neutral")
    milos "第十九行，全句照录。"
    milos "让渡之实，为交换。召厄者亦可被召。"
    "科斯塔斯的契约匣从臂弯里滑了半寸，他用肘部把它顶回胸口。"
    $ fv_focus("syros", "neutral")
    syros "被召。"
    syros "被谁召。"
    $ fv_focus("milos", "neutral")
    milos "契约不写虚位。"
    milos "能召厄者，在契上即为召厄者。"
    "米海尔把放大镜接回来，先对准那行的字距。"
    "字距与其余各行等宽，墨色深浅也一致。"
    milos "同一手。同一遍写成。"
    milos "不是后添的。"
    "科斯塔斯抿了下嘴，唇没张开。"
    $ fv_focus("syros", "neutral")
    syros "九年配给，箭册，账页，我都接得上。"
    syros "接得上，就是让渡之实。"
    syros "让渡之实，为交换。"
    "他停在这里，尾巴垂着，尾尖扫了一下案腿。"
    $ fv_focus("milos", "neutral")
    milos "交换要有对价。"
    milos "第十九行不写对价。"
    $ fv_focus("syros", "neutral")
    syros "不写。"
    syros "它写的是被召。"
    "米海尔眯起眼睛，镜片后的视线从末行挪回撕口。"
    "撕口的毛边卷着，缺的半行正好卡在第十八行与十九行之间。"
    "他用爪尖把残片从案面拨正，拼上去，又拿开。"
    $ fv_focus("milos", "neutral")
    milos "残片上的字不接这一行。"
    milos "是另一份。"
    $ fv_focus("syros", "neutral")
    syros "另一份什么。"
    "米海尔把放大镜移向残片，爪尖按住一角。"
    "残片上只剩四个字的左半边，笔画走向与末行不同，墨里掺着灰。"
    $ fv_focus("milos", "neutral")
    milos "灰墨。契皮收潮之后补写的。"
    milos "补写者手上没有干净的墨。"
    "科斯塔斯的手按在契约匣的铜扣上，呵了口气，用袖口把扣面抹了一圈。"
    $ fv_focus("syros", "neutral")
    syros "灰墨。"
    syros "账房陈年记账用灰墨。"
    syros "库房受潮那批。"
    "他说到库房两个字，声音矮下去，后半句没接。"
    "米海尔没有追，抬手把残片拾起来，袖进墨囊。"
    $ fv_focus("milos", "neutral")
    milos "残片归档。契皮留在案上。"
    "他起身，端起窗台上的酒盏，七盏酒排成一列，焰光矮矮的。"
    "他把契皮平举进第三盏与第四盏之间的焰光上方，倾斜一个极小的角度。"
    "焰光透过契皮，背面浮出几道压痕，走向与正面墨迹相反。"
    milos "背面有压写。"
    milos "先写背面，再覆皮落墨。"
    $ fv_focus("syros", "neutral")
    syros "压写的是那四个字。"
    $ fv_focus("milos", "neutral")
    milos "缺证不答。"
    "米海尔把契皮放回案面，压写一面朝下。"
    "科斯塔斯盯着契皮背面朝案面的那一边，手没有离开铜扣。"
    $ fv_focus("syros", "neutral")
    syros "召厄者亦可被召。"
    syros "从围城第九年起，我算过多少笔。"
    "米海尔把放大镜搁在指边，镜面朝下。"
    $ fv_focus("milos", "neutral")
    milos "笔数与第十九行无关。"
    milos "让渡之实已核。交换之价未核。"
    "科斯塔斯低下头，契约匣的铜扣被他的爪垫按得发亮。"
    $ fv_focus("syros", "neutral")
    syros "价。"
    syros "价在哪一栏。"
    $ fv_focus("milos", "neutral")
    milos "契上无栏。"
    "焰光晃了一下，七盏酒里第三盏的火苗矮下去又立起来。"
    "契皮边缘在案面上又弯出一道弧，末行正对着科斯塔斯。"
    $ fv_focus("syros", "neutral")
    syros "亦可。"
    syros "亦可两个字，是谁的手。"
    $ fv_focus("milos", "neutral")
    milos "同一手。"
    milos "墨色。字距。收笔。三处一致。"
    "科斯塔斯的手从铜扣上拿开，指尖在案沿敲了两下，停住。"
    $ fv_focus("syros", "neutral")
    syros "可我算不出这一行。"
    "米海尔把墨笔从指边拿起，又搁回去，笔尖朝案外。"
    $ fv_focus("milos", "neutral")
    milos "小字读尽，再算。"
    "案上只剩契皮、残片的空位和七盏酒。焰光把末行照得很清楚。"
    $ fv_focus("milos", "neutral")
    $ fv_focus("syros", "serious")
    "米海尔的爪尖按住契皮末行，没有挪开。"
    $ fv_focus("milos", "neutral")
    milos "末行之前，还有一行骑缝小字。"
    milos "字高半分，墨比正文淡。"
    "科斯塔斯凑近，呵了一口气，又直起身。"
    $ fv_focus("syros", "neutral")
    syros "念。"
    $ fv_focus("milos", "neutral")
    milos "第十七行写着，兑讫之日，旧簿并废。"
    $ fv_focus("syros", "neutral")
    syros "旧簿。"
    syros "城仓的配给簿。"
    "米海尔把放大镜从契皮上移开，先对准案角的撕口残片。"
    $ fv_focus("milos", "neutral")
    milos "残片边缘有浆痕。"
    milos "撕的时候，纸是湿的。"
    "科斯塔斯的手按在契约匣上，指节泛白。"
    $ fv_focus("syros", "neutral")
    syros "配给簿昨日还在架上。"
    syros "第七架，东数第三格。"
    syros "我核过数目，页脚按了墨点。"
    $ fv_focus("milos", "neutral")
    milos "墨点几枚。"
    $ fv_focus("syros", "neutral")
    syros "三十七页，三十七枚。"
    "米海尔从墨囊里取出袖进的撕口残片，摊平在案上，与契皮的缺口比对。"
    "撕口吻合，缺口处缺了一角。"
    $ fv_focus("milos", "neutral")
    milos "缺角在哪一页。"
    $ fv_focus("syros", "neutral")
    syros "第十七页。"
    syros "骑缝小字那一页。"
    "科斯塔斯抿了下嘴，才出声。"
    syros "撕的人懂行。"
    syros "专挑有字的页。"
    "米海尔把契皮举起来，走进七盏酒的焰光里，让光从背面透过来。"
    "透光处，契皮夹层里另有一道压痕，笔画被上层的墨盖住。"
    $ fv_focus("milos", "neutral")
    milos "压痕。"
    milos "写字的时候垫了软纸，字透到下层。"
    "科斯塔斯把契约匣抱得更紧，尾尖垂下去，扫过案沿。"
    $ fv_focus("syros", "neutral")
    syros "压痕写的什么。"
    $ fv_focus("milos", "neutral")
    milos "笔画残缺，只能认一半。"
    milos "前半是，簿存。"
    $ fv_focus("syros", "neutral")
    syros "后半。"
    $ fv_focus("milos", "neutral")
    milos "后半像勾销。"
    $ fv_focus("syros", "neutral")
    syros "像。"
    "科斯塔斯的声音压得更低。"
    syros "勾销两个字，做不得准。"
    $ fv_focus("milos", "neutral")
    milos "做不得准，所以我不写进勘验记。"
    "米海尔把契皮放回案上，压平四角，放大镜搁在残片旁边。"
    milos "能做准的有三件。"
    milos "骑缝小字。撕口。墨色同一。"
    "科斯塔斯伸手想去碰残片，指尖到半途停住，收了回去。"
    $ fv_focus("syros", "neutral")
    syros "配给簿现在在哪。"
    $ fv_focus("milos", "neutral")
    milos "不在你架上，便在撕它的人手里。"
    $ fv_focus("syros", "neutral")
    syros "我算过库房的出入。"
    syros "昨日申时后，取簿要过两道门。"
    syros "两道门，都要签押。"
    $ fv_focus("milos", "neutral")
    milos "签押簿带了么。"
    "科斯塔斯低头开契约匣，取出一册窄簿，页脚有他按的墨点。"
    $ fv_focus("syros", "neutral")
    syros "带了。"
    syros "三十七页墨点，一页没少。"
    $ fv_focus("milos", "neutral")
    milos "签押几行。"
    $ fv_focus("syros", "neutral")
    syros "七行。"
    "米海尔接过窄簿，眼睛眯成一条线，放大镜先对准最后一行的落款。"
    "爪尖在末行上停住。"
    $ fv_focus("milos", "neutral")
    milos "第七行，墨是新的。"
    milos "比前六行淡，收笔带钩。"
    $ fv_focus("syros", "neutral")
    syros "带钩。"
    syros "前六行是谁的笔。"
    $ fv_focus("milos", "neutral")
    milos "库正。六行笔迹一致。"
    milos "第七行，另一人。"
    "科斯塔斯把窄簿接回去，翻到第七行，看了很久。"
    $ fv_focus("syros", "neutral")
    syros "这个钩，我在一处见过。"
    "科斯塔斯翻自己的私册，页脚墨点一页页滑过去，翻到某页，手停了。"
    syros "九年前。"
    syros "围城那年的箭册。"
    $ fv_focus("milos", "neutral")
    milos "箭册如今在哪。"
    $ fv_focus("syros", "neutral")
    syros "故纸房。"
    syros "封条是教会贴的。"
    "米海尔把放大镜收回墨囊，墨笔重新搁在指边，笔尖朝案内。"
    $ fv_focus("milos", "neutral")
    milos "小字在故纸房。"
    $ fv_focus("syros", "neutral")
    syros "封条。"
    $ fv_focus("milos", "neutral")
    milos "封条也是纸。"
    milos "纸有撕口，撕口能比对。"
    "科斯塔斯盯着案上的残片，把契约匣挪到左手，右手去够灯盏，拨亮了芯。"
    $ fv_focus("syros", "neutral")
    syros "故纸房的锁，钥匙在圣王库房。"
    $ fv_focus("milos", "neutral")
    milos "那就先取钥匙。"
    $ fv_focus("syros", "neutral")
    syros "取钥匙要报备。"
    syros "报备要落名。"
    "米海尔的尾巴从案角收回来，压住袍角。"
    $ fv_focus("milos", "neutral")
    milos "落我的名。"
    milos "书记官调阅封存文书，契权第十一行给足了凭据。"
    "科斯塔斯看着他，眼下反噬纹在灯下显出深色。"
    $ fv_focus("syros", "neutral")
    syros "你落名，教会那边记得你。"
    $ fv_focus("milos", "neutral")
    milos "我记得契上的每一个字。"
    milos "教会记我，不碍事。"
    "科斯塔斯抿了下嘴，把窄簿合上，塞回契约匣，铜扣按了两声。"
    $ fv_focus("syros", "neutral")
    syros "明早开库。"
    syros "开库前，我先把三十七页墨点重数一遍。"
    $ fv_focus("milos", "neutral")
    milos "数罢记下来，一页一行。"
    "米海尔从案下抽出一张空白契纸，铺平，磨墨。"
    "墨条在砚里转了七圈，他提笔，在纸首行写下故纸房三个字。"
    "写完，笔搁在指边。"
    "案上残片空位旁，七盏酒烧掉了三盏，焰光矮下去一截。"
    milos "故纸房第三十七页，第几行记着封印式样。"
    $ fv_focus("syros", "neutral")
    syros "第九行。"
    syros "第九行下面有一段小字，当年抄簿的人没抄全。"
    "米海尔眯起眼，把放大镜先对准砚边那张故纸房残页。"
    "爪尖压住末行，不放。"
    $ fv_focus("milos", "neutral")
    milos "第九行写着：愿望即交换。"
    "他把契皮举进七盏酒的焰光，残页背面浮出两行细墨。"
    "科斯塔斯把契约匣抱紧了些，凑近半步。"
    milos "小字头一行：以名换厄，厄归其主。"
    milos "小字次一行缺了半句，只余：非其名者，"
    "科斯塔斯呵了口气，抹了抹袖口的铜扣，又看回去。"
    $ fv_focus("syros", "neutral")
    syros "缺的后半句呢。"
    $ fv_focus("milos", "neutral")
    milos "撕口在墨囊里。"
    "米海尔从墨囊夹层抽出撕口残片，对着焰光拼上去。"
    "拼痕歪了一线，字接出一截。"
    milos "非其名者，代承其厄。"
    $ fv_focus("syros", "neutral")
    syros "代承。"
    syros "我算过，围城那三年，签名的不是我。"
    "当年城下问的是只退兵，还是连粮一起烧，他选了城。"
    $ fv_focus("milos", "neutral")
    milos "签的是配给簿的印。"
    milos "印落在契上，算名。"
    "科斯塔斯的手指在匣扣上停住，没再按第二下。"
    $ fv_focus("syros", "neutral")
    syros "最后一行呢。"
    "米海尔的爪尖按着末行不放，放大镜挪下去。"
    "焰光又矮了一截，照出末行六字。"
    $ fv_focus("milos", "neutral")
    milos "末行：召厄者亦可被召。"
    "科斯塔斯退了半步，背靠上账架，架上簿册晃了一晃。"
    $ fv_focus("syros", "neutral")
    syros "谁召。"
    $ fv_focus("milos", "neutral")
    milos "契上没写。"
    milos "写契的人留了这一行，就是要有人读到。"
    "科斯塔斯打开契约匣，抽出窄簿，翻到页脚有墨点的那一页。"
    $ fv_focus("syros", "neutral")
    syros "三十七页里，页脚有墨点的，十一页。"
    syros "我核过两遍。"
    "米海尔取过一张批注笺，提笔。"
    "墨笔在笺上走了两行，写完搁回指边。"
    "批注笺压在故纸房残页上，字面朝上。"
    "笺角压着一枚浅猫爪印，是落笔前按上去的。"
    "笺上一行：末行：召厄者亦可被召。"
    "笺下又一行：复核：待。"
    "七盏酒烧掉了第六盏，焰光贴着灯芯缩成豆大。"
    "科斯塔斯看着那行复核待，没伸手。"
    syros "复核什么。"
    $ fv_focus("milos", "neutral")
    milos "复核谁的名字在契上。"
    milos "开库之后，一页一行地核。"
    if wire_auto:
        $ flag_mihail_truth = True
        $ flag_trust_nikos = True
    else:
        menu:
            "让米海尔抄副本给尼科斯送去":
                $ flag_mihail_truth = True
                $ flag_trust_nikos = True
                jump vn5_ch13_a
            "只自己知情":
                jump vn5_ch13_b
            "托米海尔查教会的契皮封印":
                jump vn5_ch13_c
    jump vn5_ch14

label vn5_ch13_a:
    $ flag_mihail_truth = True
    $ flag_trust_nikos = True
    jump vn5_ch14

label vn5_ch13_b:
    jump vn5_ch14

label vn5_ch13_c:
    jump vn5_ch14

# ---------- Ch14 ----------
label vn5_ch14:
    $ fv_bgm("urgent", fade=0.6)
    scene bg vn5_004
    # CG: cg_vn5_ch14_01
    $ fv_focus("thrax", "neutral")
    "黄昏从长街斜进旧宅外巷，墙根的石秤秤盘压着一枚银印。"
    call vn5_cg_mount_cg14  # CG 挂载: cg14
    "马科斯的尾巴尖先从门框外扫进来，肩随后到，脚步没有声音。"
    "他停在柜台前三步，爪尖搭在腰后刀带上，没解。"
    thrax "开价的在哪。"
    "守门人从门边缩了半步，指了指里间的布帘。"
    "帘子后头有人咳嗽，咳了两声就停住。"
    $ fv_focus("syros", "neutral")
    "科斯塔斯掀帘出来，契约匣抱在胸前，匣角压着袍子的旧补丁。"
    syros "佣兵。教会这边核过你的价目。"
    $ fv_focus("thrax", "serious")
    thrax "价目昨夜递过去了。头款三成，龙骨归他们，龙血我要一瓮。"
    $ fv_focus("syros", "serious")
    syros "数目我算过。三成对得上，龙血这一条簿上没有。"
    "马科斯笑了一下，目光先落在科斯塔斯喉咙上，又移到那半边烧缺的耳朵。"
    $ fv_focus("thrax", "confident")
    thrax "那就加一行。写进契里，银印盖下去，我就动身。"
    "科斯塔斯低头开匣，指头在纸页上停了一停。"
    $ fv_focus("syros", "neutral")
    syros "猎的目标准了。城北黑水陂上游，一头老龙，盘在废渡口。"
    $ fv_focus("thrax", "neutral")
    thrax "几年口。"
    $ fv_focus("syros", "neutral")
    syros "簿上记九年。围城头一年就有人报过。"
    "马科斯用爪尖拨了拨秤盘上的银印，印面朝上转了半圈。"
    $ fv_focus("thrax", "neutral")
    thrax "九年没人接。加价了没有。"
    $ fv_focus("syros", "neutral")
    syros "加过两次。第二次之后接的人没回来，账就销在那。"
    "柜台的油灯芯爆了一下，火苗矮下去半截。"
    "科斯塔斯把契约匣抱紧了些，纸页从匣缝里露出一个角。"
    syros "头款今日能结。你若接，契上你的名字按爪印。"
    "马科斯伸出右爪，四根爪尖在柜面上敲了一下，缺的那根没有声音。"
    $ fv_focus("thrax", "neutral")
    thrax "纸铺开。我看完再按。"
    "科斯塔斯把纸页抽出来，摊平，墨点还湿着，页脚摁了一记。"
    "马科斯俯身，一行一行看，尾巴垂着不动，末了停在龙血那一行。"
    thrax "龙血一瓮，瓮由我验。再写一条，验完才交尾款。"
    $ fv_focus("syros", "neutral")
    syros "写。"
    "科斯塔斯提笔，笔下写得慢，字挤得很近。"
    syros "你哪夜动身。"
    $ fv_focus("thrax", "neutral")
    thrax "第三夜。头两夜我蹲渡口，看它什么时辰出水。"
    $ fv_focus("syros", "neutral")
    syros "城门夜里落锁。"
    $ fv_focus("thrax", "neutral")
    thrax "锁是给走路的看的。"
    "马科斯直起身，爪印按在页脚，按得很轻，抬爪时纸面上只留半个印。"
    thrax "半个印。契成一半。尾款和龙血到手，那一半我自己补。"
    "科斯塔斯盯着那半个爪印看了两息，把纸折起来收进匣里。"
    $ fv_focus("syros", "neutral")
    syros "教会那边认。"
    "马科斯转身，肩先动，布帘被带起又落下。"
    "柜面的银印留在原处，印面朝上，映着灯。"
    "科斯塔斯呵了口气，抹了抹匣面的铜扣，再看了一遍页脚的墨点。"
    "他数了数匣里的纸页，一页，两页，又数了一遍。"
    "帘外脚步声已经没有了，长街上只剩归巢的鸦。"
    "他把契约匣抱回怀里，吹熄了柜台那盏灯。"
    "第三夜，后院的墙头落了一层薄霜，霜上没有印子。"
    $ fv_focus("thrax", "neutral")
    "马科斯蹲在墙根的阴影里，从戌时蹲到子时，尾巴压在自己脚边，一动不动。"
    "灶房里飘出汤气，一股一股翻过墙头，混进夜里。"
    "他的鼻尖动了动，耳廓转了半圈，又转回来。"
    "第一夜他数过更声，第二夜他数过灯影，这一夜他数汤气翻了十几回。"
    "灶房灯熄了，窗纸黑下来。"
    "他起身，肩先动，两只爪搭上墙头，翻过去落地没有声。"
    "院里晾着几件旧袍，绳被夜风吹得轻轻晃。"
    "他贴着墙根走到灶房后窗，爪尖抵上窗缝。"
    "汤气从窗缝里漏出来，浓了一层。"
    "他的匕首出了半鞘，刀刃上没有霜。"
    "窗缝里透出灯芯的气味，混在汤气底下，很淡。"
    "他停了半息，匕首收回半寸。"
    $ fv_focus("syros", "neutral")
    "灶房里的人影在窗纸前晃了一下，端着碗走动，脚步很慢。"
    "马科斯把脸贴近窗缝，看见桌上摆着一只碗，一双筷子，还有一只倒扣的碗。"
    "倒扣的碗旁边压着一张纸，纸角压着那枚银印。"
    "窗纸上的影子停住，转身，朝后门走。"
    "马科斯退到墙角，藏进晾袍的影子里，尾巴收拢贴住腿。"
    "后门开了，科斯塔斯端着自己的那只碗站在门槛上，怀里仍抱着契约匣。"
    "他把碗放在门槛外的石阶上，碗里的汤冒着气。"
    "他没有回头，只把另一只碗放在石阶另一侧，也是热的。"
    "他回身，抿了下嘴，才开口。"
    syros "第三夜。"
    syros "我算过，你会来。"
    "马科斯从影子深处应了一声，声音压得很平。"
    $ fv_focus("thrax", "neutral")
    thrax "汤里有几味料，报个价。"
    $ fv_focus("syros", "neutral")
    syros "不要钱。"
    $ fv_focus("thrax", "neutral")
    thrax "不要钱的汤，我喝过一回。"
    $ fv_focus("syros", "neutral")
    syros "那一回是什么价。"
    $ fv_focus("thrax", "neutral")
    thrax "一条命。"
    "科斯塔斯把怀里的匣子抱得更紧了些，眼下反噬纹在灶房的余光里淡得几乎看不见。"
    "他蹲下来，把自己那只碗往前推了半掌。"
    $ fv_focus("syros", "neutral")
    syros "账我记下了。"
    syros "这一碗不结账，也不销账。"
    syros "先喝，喝完再谈龙血的事。"
    "马科斯从晾袍的影子里走出来，肩先动，脚后到。"
    "他在石阶前站定，先看碗，再看人。"
    "两只碗里的汤是一样的，油花浮在面上，一层葱花压在油花底下。"
    "他伸出爪尖，拨了拨其中一只碗的沿口，碗没有晃。"
    $ fv_focus("thrax", "neutral")
    thrax "两碗。"
    $ fv_focus("syros", "neutral")
    syros "两碗。"
    $ fv_focus("thrax", "neutral")
    thrax "哪碗是请我的。"
    $ fv_focus("syros", "neutral")
    syros "靠墙的这碗。"
    "马科斯把匕首推回鞘里，鞘口合上的声很轻。"
    "他在石阶上坐下，掌垫压着霜凉的石头，尾巴垫在身下。"
    "他端起靠墙那只碗，先看汤面，再看碗底，最后才看科斯塔斯的喉咙。"
    $ fv_focus("thrax", "neutral")
    thrax "开价的那边，龙血几时到。"
    $ fv_focus("syros", "neutral")
    syros "过了谷雨，车马进东门。"
    $ fv_focus("thrax", "neutral")
    thrax "几车。"
    $ fv_focus("syros", "neutral")
    syros "一车。"
    $ fv_focus("thrax", "neutral")
    thrax "一车。我就收一半。"
    "科斯塔斯没有立刻答，先低头看自己那只碗，汤气熏在他缺了半边的左耳上。"
    $ fv_focus("syros", "neutral")
    syros "一半，接得上。"
    syros "另一半，等你看见龙。"
    "马科斯把碗凑近吻部，闻了一下，没喝。"
    $ fv_focus("thrax", "neutral")
    thrax "围城那几年，这锅汤几时断过。"
    $ fv_focus("syros", "neutral")
    syros "第九年冬天断了三个月。"
    syros "配给簿上记着一笔，灶房的豆子挪去了箭册。"
    $ fv_focus("thrax", "neutral")
    thrax "挪给谁。"
    $ fv_focus("syros", "neutral")
    syros "记不清了。"
    "科斯塔斯说完，把那只碗端起来，喝了一口，放回石阶。"
    "马科斯这才低头喝汤，喝了小半碗，把碗搁在膝前。"
    $ fv_focus("thrax", "neutral")
    thrax "倒扣那只碗是等谁。"
    "科斯塔斯抬起眼，看了院墙一眼，又看回石阶。"
    $ fv_focus("syros", "neutral")
    syros "等一个来收账的。"
    syros "他要是今夜不来，明早我自己喝。"
    "院墙外的更声敲过三下，巷子深处有脚步响了一下，又停了。"
    "两个人都没有动。"
    "科斯塔斯数了数石阶上的碗，两只，又看了一眼倒扣的那只。"
    "他把匣子往怀里收了收。"
    syros "明早车马出东门，你跟不跟。"
    $ fv_focus("thrax", "neutral")
    thrax "我蹲我的，你算你的。"
    $ fv_focus("syros", "neutral")
    syros "好。"
    "马科斯端起碗，把剩下的半碗喝净，碗底朝天搁在石阶上。"
    $ fv_focus("thrax", "neutral")
    thrax "碗还你。"
    $ fv_focus("syros", "neutral")
    syros "碗底朝上，我记一笔。"
    "马科斯起身，肩先动，两步退回墙角，脚尖点上墙头。"
    "翻出去之前，他回头看了一眼石阶。"
    "两只空碗并排摆着，倒扣的那只还压着那张纸，银印的边从纸角底下露出一线。"
    "霜在他爪印落过的地方化开了两个小洞。"
    "墙外的巷子里，脚步声又响了一下，比刚才近了半条巷。"
    "科斯塔斯在石阶上坐直，端起自己那只碗，一只一只数到墙根。"
    "他数完，把碗收进灶房，后门没有关。"
    "倒扣的那只碗留在石阶上，霜从碗沿往上爬，一夜爬了半指。"
    "天亮前巷子里过了第一拨挑水的人。"
    "马科斯蹲在对面屋檐的阴影里，肩贴瓦，尾巴收在身侧。"
    "科斯塔斯推开后门，把倒扣的碗收走，纸拿在爪里看了两遍。"
    syros "三天，你说了三天。"
    "院里没有人应他。"
    "他把纸折成四折，塞进契约匣最底下一格。"
    "白天他照常出门，袍角掖着，匣抱在胸前。"
    "马科斯数他的步子，从院门到巷口，四十七步，跟头一天一样。"
    $ fv_focus("thrax", "neutral")
    thrax "上路了，走得稳。"
    "第一夜院里灯亮到三更。"
    "第二夜灯亮到二更，灶房烟囱冒烟的时辰短了一刻。"
    "马科斯在檐上换了两回姿势，爪尖抠着瓦缝，没挪窝。"
    "第三夜更夫敲过二更，巷子两头都静了。"
    "科斯塔斯的窗纸黑下去，又亮起一点，是铜镜反的光。"
    thrax "先看镜，再看账。跟我猜的一样。"
    "他等那点光熄了，等了半炷香。"
    "肩先动，两步借上柴堆，脚后到，落在院墙头上。"
    "瓦没响，霜压在爪垫上化出四个印子。"
    "他贴着廊柱绕到灶房后窗，匕首出鞘半寸，拨开窗闩。"
    "窗里的灶膛还有余温，两只碗并排摆在案上，都是干的。"
    "契约匣不在灶房。"
    "他退出来，绕到正屋，门缝里透着一点炭火的红。"
    "门没锁。"
    "科斯塔斯坐在案后，睡着了，匣抱在胸前，脑袋一点一点。"
    "马科斯进门先看地板，木板三块是新的，钉眼朝东。"
    "他绕开那三块，走到案前。"
    "案上摊着配给簿，页脚有一排墨点，他数到第七个。"
    thrax "七个，第三夜。你自己也在数。"
    "科斯塔斯的耳朵动了一下，人没醒。"
    "马科斯伸出爪尖，把簿子挪开一指宽，底下压着一张城防的布点图。"
    "他的爪尖在北仓那个圈上停了停。"
    $ fv_focus("syros", "sad")
    syros "……接得上。"
    "科斯塔斯在梦里说了一句，声音压得很低。"
    "马科斯的手停在半空。"
    "案角放着那把汤勺，勺柄朝外。"
    "科斯塔斯的手在匣上松了半分，又收紧。"
    $ fv_focus("thrax", "neutral")
    thrax "开价的给我的是三天，三天到了。"
    "他把簿子推回原位，墨点那页朝上，一分不差。"
    "布点图留在底下，他没动。"
    "匕首收鞘，收到最后半寸时，他停了一下，又推到底。"
    "炭火哔剥响了一声，科斯塔斯醒了。"
    "他先绷住脸，才敢出声，手已经把勺子抢进怀里。"
    $ fv_focus("syros", "neutral")
    syros "第三夜，更过二更。我算过，你就该这时候来。"
    $ fv_focus("thrax", "neutral")
    thrax "来得正，门没锁是你算的。"
    $ fv_focus("syros", "neutral")
    syros "我留给你的。北仓那条线，接得上接不上，你要给个数。"
    "马科斯弯腰，跟他平视，笑先落在对方的喉咙上。"
    $ fv_focus("thrax", "neutral")
    thrax "数目先讲清。人手八个，围北仓一夜，价是我报过的双倍。"
    $ fv_focus("syros", "neutral")
    syros "双倍，教会出。"
    $ fv_focus("thrax", "neutral")
    thrax "教会出，你不出。你出的是那三块新地板下面压的东西。"
    "科斯塔斯抱着匣站起来，退了半步，后腰抵住案沿。"
    $ fv_focus("syros", "neutral")
    syros "账没结清，账房不开。"
    "马科斯点头，退到门口，脚避开了那三块新板。"
    "出门前他回头看了一眼灶房的方向。"
    $ fv_focus("thrax", "neutral")
    thrax "碗我留下两只，明早还你。"
    "他翻墙出去，霜上的爪印留在墙头，四个。"
    "院里炭火的红又矮下去一截。"
    "科斯塔斯坐回案后，把契约匣翻开，摸到最底下一格，纸还在。"
    "他呵了口气，抹了抹案上的铜镜，镜里自己眼下那道纹又深了一线。"
    "他在配给簿页脚按了第八个墨点，墨还没干，他就把簿子合上了。"
    $ fv_focus("syros", "neutral")
    "后院只剩炭火的红，霜在墙根结出一线白。"
    "科斯塔斯把契约匣抱回怀里，先去灶房点了灯。"
    "灶膛里添了两根柴，他蹲着看火头起来，起身去架子上翻米袋。"
    "米袋口用麻绳扎着，他解了三圈才解开。"
    "他量了两碗米，第三碗舀到一半，手停住，又倒回去半碗。"
    "案角摆着那两只被留下的碗，青釉，碗沿各缺一个小口。"
    "他拿起一只，指腹摸过缺口，放回原处。"
    "水在锅里响起来，他切了半条咸鱼，骨头剔得很慢。"
    "剔出来的骨头他没扔，用一片叶子包好，压在案角。"
    "锅盖歪着搭上，汤气从缝里挤出来，往梁上飘。"
    "他退到案后坐下，翻开箭册，指头顺着数目一行行走。"
    "走到一半，灶里的柴塌了一下，他抬头看了一眼，又低头。"
    syros "三百七十，接得上。"
    "他在页脚按了一个墨点，墨点按歪了，他没重按。"
    "墙外有爪子踏霜的轻响，两步，停住。"
    "科斯塔斯把箭册合上，抿了下嘴，才开口。"
    syros "汤还没好。"
    "墙外没人应声，霜响也没有了。"
    "他等了一会儿，起身去搅锅，勺子在锅沿磕了两下。"
    "咸鱼的油花翻上来，汤色变白，他把火压小。"
    "回来路上他数灶边的柴，数到七根，数别的手就停了。"
    "他又坐回案后，把配给簿翻开，找到明日那一页。"
    "页上写着西仓的名字，他盯了很久，指头没落下去。"
    "铜镜被他呵了口气，抹干净，镜里的纹比刚才更深。"
    syros "结清一笔，是一笔。"
    "他把铜镜扣在案上，去灶前盛汤。"
    "第一碗盛满，放在案角那两只缺口的碗旁边。"
    "第二碗盛到七分，他自己端着，站在灶边喝。"
    "汤很烫，他吹了三口才咽下去，耳朵尖有点红。"
    "喝到一半，他放下碗，走到院里抬头看墙头。"
    "墙头四个爪印还在，霜把印子的边冻硬了。"
    "他盯着那四个印子数了一遍，转身回灶房。"
    "路过墙根时他放轻了脚，霜上没添新的印。"
    "灶房的灯芯结了花，他用指甲掐掉一截。"
    "锅里的汤又滚了两下，他把锅盖挪开半边。"
    "汤气成了一道白线，贴着墙往上升。"
    "灶上的汤气飘到墙头。"
    "墙头上，霜印旁边落了两只新爪，踩在旧印外侧半寸。"
    "科斯塔斯站在灯影里没动，手里攥着那把汤勺。"
    $ fv_focus("thrax", "neutral")
    thrax "米放多了。"
    $ fv_focus("syros", "neutral")
    syros "我算过，两碗，正好。"
    $ fv_focus("thrax", "neutral")
    thrax "一碗半就够。多的算赊。"
    "科斯塔斯抿了下嘴，把汤勺抢回怀里抱着，勺柄贴住契约匣。"
    $ fv_focus("syros", "neutral")
    syros "赊账要立字据。"
    $ fv_focus("thrax", "neutral")
    thrax "墙头不写字。"
    "霜又落下来一层，盖住爪印的边。"
    "锅盖歪着，白线还在往墙头爬。"
    $ fv_focus("thrax", "neutral")
    "马科斯从墙头翻下来，肩先着地，脚后到，踩在霜上没出声。"
    "他蹲在灶边，爪尖拨了一下锅盖，把歪的摆正。"
    thrax "这锅铁皮薄，烧穿要半年。"
    $ fv_focus("syros", "neutral")
    syros "半年以后的事，不入账。"
    "科斯塔斯把汤舀进碗，勺柄在碗沿磕了两下。"
    "灶房门框外，尼基塔斯探出半身，看了一眼桌上那两碗汤，热气冲上梁，他没进屋。"
    "马科斯接碗前先看碗，再看人，爪底贴着碗壁试了温。"
    $ fv_focus("thrax", "neutral")
    thrax "这碗算清的，还是算赊的。"
    $ fv_focus("syros", "neutral")
    syros "算清的。米钱你昨天夜里放回柴堆了，我数过。"
    "马科斯喝了半碗，把碗放下，右手缺爪的那根指节在碗沿敲了一下。"
    $ fv_focus("thrax", "neutral")
    thrax "第三夜了。"
    "科斯塔斯抱着契约匣，退了半步，站进灯影更深处。"
    $ fv_focus("syros", "neutral")
    syros "三夜没散，你在等什么。"
    $ fv_focus("thrax", "neutral")
    thrax "开价的给了一个名字，名字底下有一笔钱。"
    $ fv_focus("syros", "neutral")
    syros "多少。"
    $ fv_focus("thrax", "neutral")
    thrax "够你在城里吃十年。"
    "科斯塔斯低了低头，才敢出声。"
    $ fv_focus("syros", "neutral")
    syros "十年米价会涨。"
    $ fv_focus("thrax", "neutral")
    thrax "涨了再谈。"
    "马科斯从皮甲里抽出匕首，刀刃在灯下翻了个面。"
    "匕首出鞘半寸，他停在那里，刀背贴着拇指。"
    thrax "簿子上那一页，我看过抄本。"
    "科斯塔斯的手指收紧，契约匣压在胸口，尾巴垂下去不动。"
    $ fv_focus("syros", "neutral")
    syros "抄本算吏也留底。留底要付抄工钱。"
    $ fv_focus("thrax", "neutral")
    thrax "付了。"
    $ fv_focus("syros", "neutral")
    syros "付给谁。"
    $ fv_focus("thrax", "neutral")
    thrax "城门口一个瞎眼的鼠类兽人抄手，一个字两文。"
    "科斯塔斯低头，在匣盖的铜扣上呵了口气，用袖子抹了一下，又凑近看。"
    "马科斯把匕首推回半寸，推回去之前在刀刃上弹了一下指甲。"
    thrax "名字不在抄本里。在页脚。"
    $ fv_focus("syros", "neutral")
    syros "页脚只有墨点。"
    $ fv_focus("thrax", "neutral")
    thrax "墨点有几个。"
    "科斯塔斯没答，把汤勺从怀里抽出来，又塞回去。"
    "灶里的柴塌了一截，火星跳上来，落在霜上灭掉。"
    "马科斯伸出爪尖，拨了一下跳出来的火炭，拨回灶膛里。"
    thrax "三个墨点，三个名字。我只要一个。"
    $ fv_focus("syros", "neutral")
    syros "销哪一个。"
    $ fv_focus("thrax", "neutral")
    thrax "开价的没讲。讲价要当面。"
    "科斯塔斯把匣子换到左手抱，右爪摸到桌沿，扶了一下。"
    $ fv_focus("syros", "neutral")
    syros "当面讲价，得有见证人。"
    $ fv_focus("thrax", "neutral")
    thrax "墙头那个算。"
    "科斯塔斯抬头看墙头，霜印还在，新爪印的外侧多了第三只。"
    "他数了一遍，又数一遍，指尖停在第三只印的边缘。"
    $ fv_focus("syros", "neutral")
    syros "三夜没散，不是一个佣兵的规矩。"
    $ fv_focus("thrax", "neutral")
    thrax "规矩另外算钱。"
    "马科斯把碗推回桌上，碗底在木面拖出一道湿痕。"
    thrax "汤收了。名字，明晚这个时辰，我要听到一个。"
    $ fv_focus("syros", "neutral")
    syros "字据。"
    $ fv_focus("thrax", "neutral")
    thrax "明晚你写。"
    "他起身，膝盖没响，走到墙根，爪尖搭上霜印，在第三只印旁边按了一道新的。"
    "翻上墙头时他停了半息，回头看了灶一眼。"
    thrax "锅盖盖好。米漏气。"
    "霜又落下来，落在他按出的那道爪印上，盖了一半。"
    "科斯塔斯站在灯影里，把汤勺横过来，横在契约匣的锁扣上，数灶里剩下的柴。"
    "灶里的柴一根压一根。"
    "他数到末了，手停在第三根上。"
    if wire_auto:
        jump vn5_ch14_a
    else:
        menu:
            "指灶房烟囱：喝完汤再谈":
                jump vn5_ch14_a
            "摸出骨哨，吹一声唤狗回城":
                jump vn5_ch14_b
            "交底：划掉的人是我，你去谈教会的价":
                jump vn5_ch14_c
    jump vn5_ch15

label vn5_ch14_a:
    jump vn5_ch15

label vn5_ch14_b:
    jump vn5_ch15

label vn5_ch14_c:
    jump vn5_ch15

# ---------- Ch15 ----------
label vn5_ch15:
    $ fv_bgm("memory")
    scene bg vn5_009
    # CG: cg_vn5_ch15_01
    $ fv_focus("syros", "neutral")
    "腊月十九的黄昏来得早，科斯塔斯从城仓交完箭册，天色已经压到墙头。"
    call vn5_cg_mount_cg15  # CG 挂载: cg15
    "他把第三本的缺口页折了个角，折角压在袖底，一路上没松手。"
    "去旧坛的路穿过两条巷，巷口的石板结着薄霜，霜上只有他一个人的爪印。"
    "走到槐巷尽头，坛墙的影子先落下来，盖住半条巷。"
    "他在墙外站了一息，把袖底的折角按平，才继续往前。"
    "旧坛的门是两扇木门，下沿吃透了潮，推开时先响左边那扇。"
    "门轴的锈被霜气咬住，他推到一半停手，换了个角度才把门送开。"
    "他侧身进门，先把尾巴拢进袍摆，再收后脚。"
    "门槛内侧有两道磨浅的凹，凹的位置一左一右，隔着半步。"
    "他量了一眼间距，比自己的步子宽一掌，进门的人比他高，比他沉。"
    "坛内一炷烛火，烛台是石头凿的，油窝里蓄着昨夜烧剩的蜡。"
    "蜡油顺着石台的斜面流下来，凝成一圈黄的边，边上有指头抹过的平痕。"
    "科斯塔斯把契约匣抱在胸前进门，尾巴收在袍摆底下，靴底蹭掉霜碴。"
    "门外的风从门缝里跟进一线，贴着地面走，把坛中的灰扫出一道浅印。"
    "石壁上凿着旧阵的槽，槽里积灰，只有靠灶那一角被人扫得干净。"
    "槽壁的内侧还留着刻痕，一横一竖，排到底，他数了数，数到六十就没再数。"
    "刻痕的刀口和他那夜刻的深浅不一样，旧人的刀口更钝，走得更慢。"
    "他把指腹贴上最近的一道，横的末端偏了半分，是收刀时手抖的偏法。"
    "炭盆放在阵槽围出的正中，炭是新添的，火头还矮着。"
    "盆沿一圈熏出的黑，黑得发亮，是常年架钳子磨出来的。"
    "他先去看灶边，灶上温着一只陶锅，锅盖边沿凝了一圈水汽。"
    "灶膛里的余烬压得很低，灰面上没有翻动的印子，火是压着烧的。"
    "压火的手法他在城仓的老炉上见过，只有守灶多年的人才会这么压。"
    "灶边小凳上压着一张单子，纸角翘起来，字是货郎的粗笔。"
    "他抽出来看，上头记着汤两碗，未收钱，日期是昨天黄昏。"
    syros "两碗。"
    "他念完这一句，把单子折了四折，塞进袍袖贴身的夹层。"
    "折痕压在腕上的暗纹旁边，他把袖口拉下来，盖住那一截。"
    "他数了坛里的烛，一支点着，两支备着，烛芯都剪过了。"
    "剪下来的烛花收在烛台边的石窝里，攒了小小一撮。"
    "烛花的数目比单子上的碗数多，这坛里昨夜坐了不止一个人。"
    "他数了数烛花，七枚，最近的两个还没干透。"
    $ fv_focus("syros", "serious")
    syros "有人先来过。"
    "他绕着阵槽走了半圈，在北面石阶的第三级上看见杖头点出的湿痕。"
    "湿痕很新，边缘还没干透，痕深的一头朝向坛内。"
    "他蹲下去，指腹悬在痕上方，没碰，只估了估深浅。"
    "杖头入霜的深度有两指，点杖的人把全身的分量都交给了杖。"
    "他回头朝门外看，暮色压在门缝里，只透进来一线青灰。"
    "门外的巷子没有脚步声，只有檐口化的霜水一滴一滴落在石板上。"
    "他把契约匣放到阵槽正中的石台上，手没离开匣角。"
    "石台的面上有一圈旧的烫印，印的位置正对炭盆，他没多看。"
    "烫印的边缘齐整，是整只匣底烙上去的，烙过不止一回。"
    "他把匣底对着烫印比了比，四边都对得上，连缺铆钉那半边都对得上。"
    "门外传来杖头点地的声音，一下，一下，隔着门板也能听出节奏很慢。"
    "点地的间隔很长，每一记都落在同一块石板上，声音发闷。"
    "声音在门前停了，门没响，来人没有推门。"
    $ fv_focus("syros", "neutral")
    syros "门没闩。"
    "木门被推开半扇，先探进来的是杖头，人才跟着进来。"
    $ fv_focus("dorus", "neutral")
    "帕夫洛斯侧身过门槛，站姿偏向右边那条腿，左袖空着，袖口垂在身侧。"
    "空袖的布比右边的旧一色，洗得发白，袖口卷了一道又散开。"
    "他肩头落着霜，杖尾也带了一截白，进门先在蹭脚的旧麻垫上站了两息。"
    "麻垫上的霜化成水，垫面的旧纹在水汽里显出来。"
    "垫上的旧纹里有一道裂，裂的走向和他靴底的走向一致。"
    dorus "召厄者。"
    $ fv_focus("syros", "neutral")
    syros "前辈。"
    "科斯塔斯抿了下嘴，才把声音放出来。"
    syros "我算过，您比我先到了一步。"
    $ fv_focus("dorus", "serious")
    dorus "我在台阶上坐了半个时辰。"
    "狼犬闭了闭眼，才接着开口。"
    $ fv_focus("dorus", "confident")
    dorus "霜化之前进门，进门的人就不算踩了坛的地气。"
    "他说完这句，把杖尾的霜在地上磕掉，磕得很轻。"
    "磕完的霜落在麻垫边上，他没再去蹭。"
    $ fv_focus("syros", "neutral")
    syros "台阶上坐半个时辰，霜水要落十几滴。"
    $ fv_focus("dorus", "neutral")
    dorus "四十一滴。我数着坐的。"
    "他走到炭盆边，把空袖搭上桌沿，右手拎起炭钳。"
    "炭钳的木柄被右爪磨出一段深色，正好是握的位置。"
    "他往火里压了一块炭，又添了一块，压在第一块斜面上。"
    "两块炭咬合的缝里冒出细烟，烟贴着盆沿打了个转才散。"
    dorus "一块引火，一块压住，一块留给后半夜。"
    "科斯塔斯看着他的手，指节上裹着旧茧，虎口那块磨得发亮。"
    "亮的位置和空袖里那只手曾经的位置对称，他看了一眼，没说话。"
    "火头立起来，把他浑浊的那只眼照得发白，另一只琥珀色沉在阴影里。"
    "影子从石壁上铺开，把旧阵槽的刻线接长了一截。"
    $ fv_focus("syros", "neutral")
    syros "灶上的汤，是您温的。"
    $ fv_focus("dorus", "neutral")
    dorus "火小，温得住。汤别开，开了就老。"
    "狼犬把炭钳搁回盆沿，转身在石台前站定，木杖靠到桌腿上。"
    "杖头落地的那一下没出声，杖尾缠的布把响动吃了。"
    "他的视线落在石台的契约匣上，停着，不伸手。"
    "匣子在石台正中，铜面朝上，七道环对着火光。"
    dorus "匣子摆出来了。"
    $ fv_focus("syros", "neutral")
    syros "昨夜您说，谁也别动它。"
    $ fv_focus("dorus", "neutral")
    dorus "我说的是别人。"
    "科斯塔斯把匣子往桌心推了半寸，手收回来，垂在袍摆边。"
    "匣面的铜色发乌，七道环环相扣的刻痕在火光里显出深浅。"
    "锁扣缺着一枚铆钉，扣鼻内侧有两块磨出的指痕。"
    "指痕的位置是开合的角度，铜色在那两处比别处亮。"
    $ fv_focus("syros", "serious")
    $ fv_focus("syros", "neutral")
    syros "要看，就从第一行看。"
    $ fv_focus("dorus", "neutral")
    dorus "那时候的规矩是，头一行不念出来。"
    "狼犬拿起木杖，杖尖探进锁扣的缝里，往上挑。"
    "杖尖挑的位置避开缺铆钉那半边，挑的角度错开半分。"
    "铜扣弹开，没出声，坛里只剩炭火一声接一声地响。"
    "匣盖掀起一指宽，灰白的吻部凑近，浑浊的眼贴着缝隙。"
    "他的鼻息拂过匣面，带起一层浮灰，灰在火光里打了个旋。"
    "他只看了第一行，杖尖就撤了，匣盖用手掌合上，压得很稳。"
    "他退后半步，把木杖重新靠回桌腿。"
    "压匣盖的掌印留在铜面的浮灰上，五个指位，边缘清楚。"
    $ fv_focus("syros", "neutral")
    syros "一行就够。"
    $ fv_focus("dorus", "neutral")
    dorus "第一行写的是谁的名字，后头写的都是代价。"
    $ fv_focus("syros", "neutral")
    syros "那我的第一行，写的是什么。"
    $ fv_focus("dorus", "neutral")
    dorus "写的是你的名字。和你的一样。"
    "科斯塔斯的眼下纹路在火光里绷紧，他把匣子拉回怀里。"
    "匣子贴上胸口的位置，正是他平日抱着的那一处，铜面温了。"
    $ fv_focus("syros", "neutral")
    syros "我不看后头。"
    $ fv_focus("dorus", "neutral")
    dorus "第九年的人都不看后头。"
    "狼犬绕到桌边坐下，没坐正，半边身子悬着，空袖重新搭上桌沿。"
    "凳子在石板 上挪了一下，凳腿磨出的白痕又添了一道。"
    "他闭了闭眼，睁开时琥珀那只对着科斯塔斯。"
    dorus "先讲代价，再讲龙。"
    $ fv_focus("syros", "neutral")
    syros "代价我付着。腕上的环，一愿一道墨线。"
    "他把腕子从袖口里让出一截，墨线在烛光下只是一道暗。"
    "让出半息，他把袖口又拉回去，盖到腕骨。"
    $ fv_focus("dorus", "neutral")
    dorus "环上的线，记的是愿。环底下压着的，才是价。"
    "狼犬把左臂抬起，空袖往上捋，断口对准烛台那支火。"
    "断口的皮肉长平了，边缘一圈旧的深痕，是烙印，边缘发灰。"
    "烙印的弧度绕着断口走了大半圈，缺口在靠近身侧的那一面。"
    "烛火晃一下，那圈痕也跟着晃一下，中心一片旧灰不动。"
    dorus "这个烙下去的时候，我没有喊。"
    $ fv_focus("syros", "neutral")
    "科斯塔斯看了两息，把视线挪回匣子的铜扣上。"
    "他的尾巴在袍摆底下贴住腿，压着没动。"
    $ fv_focus("syros", "sad")
    syros "……疼吗。"
    $ fv_focus("dorus", "neutral")
    dorus "疼是第二天才来的。代价都这样，先给你日子过。"
    "炭盆里啪地响了一声，科斯塔斯的爪在匣角上收紧。"
    "炭裂开的那一块烧成了白色，塌进盆底，红光矮了一线。"
    $ fv_focus("syros", "neutral")
    syros "我算过，第九年到围城，我付出去的都记着页脚。"
    "他翻开匣盖底下夹着的私册，指腹按在最后一页的墨点上。"
    "墨点排成一列，最旧的几个已经透进纸背，最新的还在面上。"
    "墨点之间的间隔不等，围城头一年密，后三年疏，去年又密回去。"
    syros "按一个点，结一笔。都是我签的，没有别人。"
    "狼犬闭眼听完，才把断口从烛火前收回来，覆上空袖。"
    $ fv_focus("dorus", "neutral")
    dorus "签自己名字签得动的，都不算最深的。"
    $ fv_focus("syros", "neutral")
    syros "那深的呢。"
    "狼犬没有立刻答，烛芯结了个花，他没去剪。"
    "烛花的火苗歪向一侧，把他的影子在石壁上拉斜。"
    $ fv_focus("dorus", "neutral")
    dorus "替别人签的。"
    "坛里静下来，炭火塌了一角，红光往上冒了冒。"
    "灶上的陶锅轻轻响了一声，锅盖沿的水汽又聚了一圈。"
    $ fv_focus("syros", "neutral")
    syros "您替谁签的。"
    $ fv_focus("dorus", "neutral")
    dorus "那时候的名字，我不提。提了，今晚就说不了正题。"
    "狼犬的右手按在桌沿上，空袖那边的肩沉了一下。"
    "桌沿被按住的那一段，木色比别处深，是常年一只手撑着压出来的。"
    dorus "我先问你这句。龙，是被你召来的吗。"
    $ fv_focus("syros", "neutral")
    syros "阵是我刻的，血是我落的，契皮上第一行是我的名字。"
    "他报完这三样，把私册在桌上放平，手指压着册脊。"
    "报的时候他的声音很平，平到和他平时报账的调子一模一样。"
    $ fv_focus("dorus", "neutral")
    dorus "阵开的是门。门开了，它站在门外。"
    "狼犬闭眼，停了三息才开口。"
    "停顿的空当里，巷子里那只霜水又落了三滴。"
    dorus "它不是被召来的。它是被叫醒的。"
    "科斯塔斯抱着匣子的手臂顿住，尾巴梢从袍摆底下露出一截。"
    "露出的那一截白，在火光里比别处亮。"
    $ fv_focus("syros", "neutral")
    syros "叫醒。"
    $ fv_focus("dorus", "neutral")
    dorus "召是抬轿，醒是敲门。你那夜落的不是阵，是敲在它门上的三下。"
    "科斯塔斯把那夜的动作在脑子里过了一遍，刀落三记，间隔他自己数过。"
    "间隔是齐的，齐得敲给里面的人听。"
    $ fv_focus("syros", "neutral")
    syros "它应约了。"
    $ fv_focus("dorus", "neutral")
    dorus "每代都这么说。"
    $ fv_focus("syros", "neutral")
    "科斯塔斯抿了下嘴，才敢接话。"
    syros "那例外是什么样。"
    $ fv_focus("dorus", "neutral")
    dorus "就是我。"
    "狼犬说完就闭了嘴，空袖在桌沿上摊平，烙印那圈灰对着火光。"
    "科斯塔斯盯着那只空袖，指腹在匣扣上摩挲出一道浅印。"
    "浅印落在旧指痕旁边，比旧的浅一半。"
    $ fv_focus("syros", "neutral")
    syros "前辈的例外，换走了这条胳膊。"
    $ fv_focus("dorus", "neutral")
    dorus "例外不是躲。例外是价钱谈崩了，人还活着走出来。"
    dorus "胳膊是谈崩的那一夜留下的。它记性好，账记了二十六年。"
    $ fv_focus("syros", "neutral")
    syros "二十六年，它没再找过您。"
    $ fv_focus("dorus", "neutral")
    dorus "找过一次。第三年的春天，坛外的巷口。"
    "狼犬停了停，右爪在桌沿上敲了一下。"
    dorus "它没进坛，站在门外，看了一炷香的功夫，走了。"
    $ fv_focus("syros", "neutral")
    syros "它看什么。"
    $ fv_focus("dorus", "neutral")
    dorus "看账结没结干净。看完了，它就没再来。"
    $ fv_focus("syros", "neutral")
    syros "您付完了。"
    $ fv_focus("dorus", "neutral")
    dorus "我付完我的。你的才起了个头。"
    "狼犬抬眼，琥珀那只落在科斯塔斯眼下的纹上。"
    "纹从颧骨爬上来，第三道刚过眼下，颜色比前两道深一层。"
    dorus "第九年了，纹长到眼下第三道。"
    $ fv_focus("syros", "neutral")
    syros "我算过，一个月深一道，还剩四个月。"
    $ fv_focus("dorus", "neutral")
    dorus "算得很准。算得准的人，忘得也干净。"
    $ fv_focus("syros", "neutral")
    syros "我没忘。汤味我还记得。"
    "狼犬闭眼，没接这句，右手把桌上的私册推回他面前。"
    "私册滑过半尺，停在科斯塔斯的手边，封皮上的油渍对着火光。"
    $ fv_focus("dorus", "neutral")
    dorus "汤味是头一层的门闩。门闩撑不了四个月。"
    $ fv_focus("syros", "neutral")
    syros "那撑到第四层呢。"
    $ fv_focus("dorus", "neutral")
    dorus "第四层走过去的人，脸上那张脸就认不得了。"
    "他说完把杖头在地上点了一下，灰动了动。"
    "灰顺着点的位置散开一圈，散完又落回原处。"
    $ fv_focus("syros", "neutral")
    syros "您的第四层，走到哪一步了。"
    $ fv_focus("dorus", "neutral")
    dorus "我停在门口。停了二十六年。"
    "科斯塔斯把私册翻开，翻到他自己认不出字的那几行。"
    "那几行的墨点和别处一样，只是他念不出自己当夜记的是什么。"
    "他把那几行对着烛火看了两息，合上，没念出来。"
    $ fv_focus("syros", "neutral")
    syros "册上有几行，我认不出自己的字。"
    $ fv_focus("dorus", "neutral")
    dorus "认不出的那几行，先做记号。别撕。撕了，账就真的没了。"
    "科斯塔斯照做，用骨刀的背在那几行的页边压了一道浅槽。"
    "槽压得很轻，透光看才能看出来，纸背没破。"
    "狼犬站起身，走到灶边，掀开陶锅的盖，热气贴着盖沿散出来。"
    "热气里的汤气散开，混进坛里的灰气和炭气，压住了一角。"
    dorus "先吃饭。谈代价的人，不能空腹。"
    "科斯塔斯把契约匣放到石台上，在灶边的小凳坐下，凳面还有余温。"
    "他坐下的位置避开第三级石阶，靴尖朝着门的方向。"
    "碗摞在灶台上，两只，一只的边上有豁口。"
    "豁口磨平了棱，是用久了磨的，不是磕的。"
    "狼犬把豁口那只推到他面前，舀了汤，汤面上浮着两片萝卜。"
    "萝卜切得厚，边上起了沙，炖过头了。"
    "科斯塔斯拿起勺，勺柄磨得发亮，亮圈正好落在虎口压的位置。"
    "他握上去，亮圈和虎口对齐，分毫不差。"
    "他喝了第一口，停了停，又喝了第二口。"
    $ fv_focus("syros", "neutral")
    syros "咸淡正好。"
    $ fv_focus("dorus", "neutral")
    dorus "盐放得少。你近来换手端碗，睡得不好。"
    "科斯塔斯的勺停了半息，把袖口往下拉了拉，盖住腕上的暗纹。"
    "碗沿的豁口对着他，他转了半圈，把豁口转到外侧。"
    $ fv_focus("syros", "neutral")
    syros "端碗换手，您也看出来了。"
    $ fv_focus("dorus", "neutral")
    dorus "看不出来，这二十六年就白守了。"
    "他把锅盖重新压上，火拨小，留一块炭在后头。"
    "拨火的动作收得很快，灰没扬起来。"
    dorus "龙那头，你今夜要答我三句。答完了，杖上那行字给你看。"
    $ fv_focus("syros", "neutral")
    syros "三句。"
    $ fv_focus("dorus", "neutral")
    dorus "第一句，它跟你说话，用的是愿，还是用它自己的话。"
    "科斯塔斯把勺搁进碗里，勺柄靠着碗沿，没让它响。"
    "勺柄上那圈磨亮的边贴着碗沿，他看了一眼。"
    $ fv_focus("syros", "neutral")
    syros "第一愿之后，它替我把话说完过一次。我说到一半，它接下去，接得一字不差。"
    $ fv_focus("dorus", "neutral")
    dorus "接话的龙是等你先开口；它一旦开口，就记下一笔账。"
    "狼犬闭眼，停了两息。"
    dorus "它接的是你的话，记的是它的账。两头它都不亏。"
    $ fv_focus("syros", "neutral")
    syros "我知道。愿是我许的，字是我签的。"
    $ fv_focus("dorus", "neutral")
    dorus "知道就好。不知道的人，现在都不在坛里。"
    "这句话说完，炭盆里的红矮了一线，没人去添。"
    "狼犬就着矮下去的火看了一眼匣扣，看的是指痕那一块。"
    dorus "第二句，它闻你的汤，是什么时候。"
    $ fv_focus("syros", "neutral")
    syros "初六那天，门外。它隔着门凑到鼻端，我没开门，它先说话。"
    syros "它说，勺子不参战。"
    "狼犬睁开眼，琥珀那只对着科斯塔斯，看了很久。"
    "他看人的工夫，灶上锅盖的水汽一阵阵往上冒。"
    $ fv_focus("dorus", "neutral")
    dorus "它替你护了东西。龙护东西，护的是它自己的账面。"
    $ fv_focus("syros", "neutral")
    syros "我知道。所以我把数目核了三遍。"
    $ fv_focus("dorus", "neutral")
    dorus "核出来的不是数目。"
    "狼犬说完，把两只空碗摞起，豁口朝里，端到水缸边涮净。"
    "水缸的水面映着烛火，晃了两下，平了。"
    "他用袖口内衬擦净手，搁回杖头。"
    "涮碗的水倒进灶膛边的灰槽，石板上没溅上水。"
    dorus "第三句。北岭关断了三个月的信，你在城仓，箭册上的缺口，你打算怎么补。"
    $ fv_focus("syros", "neutral")
    syros "缺口补不齐，六十支还差着。我打算先报实数，再谈拨法。"
    syros "报实数，城头的将军要问罪。"
    $ fv_focus("dorus", "neutral")
    dorus "问罪是活人的事。你先把活人的名分留住。"
    "科斯塔斯没接这句，把袖底那页折角按了按。"
    "折角在袖底硌着他的腕骨，硌的位置和墨线隔了半指。"
    $ fv_focus("syros", "neutral")
    syros "箭册的实数我今晚就誊，誊完压进匣底夹格。"
    $ fv_focus("dorus", "neutral")
    dorus "压进匣子的账，它也看得见。"
    $ fv_focus("syros", "neutral")
    syros "看得见的账，才是账。"
    "狼犬把木杖横到膝上，杖身中段用布缠了一圈，布下有刻痕的凸起。"
    "布是旧的，颜色和空袖一致，缠的结打在朝里的一面。"
    "他隔着布摸到那个位置，按住，没有解。"
    $ fv_focus("dorus", "neutral")
    dorus "三句都答了。答得不假。"
    $ fv_focus("syros", "neutral")
    syros "杖上那行字。"
    "狼犬把布解开，杖身中段露出一列刻痕，刻的是名字，一列往下排。"
    "刀口深浅不一，最底下几行的刀口比最上头的深。"
    "最上一行的名字被火燎过，木色发黑，笔画边缘还留着力道压出的毛刺。"
    "燎剩的残笔和匣里现行契首行的写法对不上，断在同一处收笔。"
    "刻痕排到底，末一行的位置空着，木面还是白的。"
    "空的位置够再刻一行，刻刀的旧口就在布结旁边别着。"
    $ fv_focus("dorus", "neutral")
    dorus "一代一行。上一行，是我。"
    $ fv_focus("syros", "neutral")
    syros "燎火的是您自己。"
    $ fv_focus("dorus", "neutral")
    dorus "是我自己。谈崩那一夜，我拿灶里的火燎的。"
    dorus "名字还在木头上，可我看着它，想不起当初落阵时想救的人长什么样。"
    $ fv_focus("syros", "serious")
    "科斯塔斯的手按到怀里的汤勺上，隔着袍子按住。"
    "汤勺的柄顶着他的心口，按了一下，又按了一下。"
    $ fv_focus("syros", "neutral")
    syros "……前辈还记得汤的味道吗。"
    $ fv_focus("dorus", "neutral")
    dorus "记得汤味。记不起喝汤的脸。"
    "狼犬把布缠回去，缠得很慢，一圈压着一圈。"
    "缠到头，他把布结打回朝里那一面，结和原来的一样。"
    dorus "所以我说，每代都以为自己例外。"
    dorus "例外走到头，剩下两样东西。一条胳膊，一个烧黑的名字。"
    "科斯塔斯把视线从杖上挪开，落到炭盆里那块留给后半夜的炭上。"
    "那块炭还没烧到，面上的一层白霜化了一半，另一半还挂着。"
    $ fv_focus("syros", "neutral")
    syros "杖上末一行还空着。"
    $ fv_focus("dorus", "neutral")
    dorus "空着好。空一行，底下的人就还有得选。"
    "炭盆里的火矮下去半截，狼犬往里又添了一块。"
    "火头重新立稳，把他口鼻那圈灰白照暖了一层。"
    "坛外的巷子已经全黑了，霜水滴得比先前慢。"
    if wire_auto:
        $ flag_ch15_A_请他出示上代 = True
    else:
        menu:
            "请他出示上代旧契":
                $ flag_ch15_A_请他出示上代 = True
                jump vn5_ch15_a
            "送他出城避祸":
                $ flag_ch15_B_送他出城避祸 = True
                jump vn5_ch15_b
            "只添炭不问":
                $ flag_ch15_C_只添炭不问 = True
                jump vn5_ch15_c
    jump vn5_ch16

label vn5_ch15_a:
    $ flag_ch15_A_请他出示上代 = True
    jump vn5_ch16

label vn5_ch15_b:
    $ flag_ch15_B_送他出城避祸 = True
    jump vn5_ch16

label vn5_ch15_c:
    $ flag_ch15_C_只添炭不问 = True
    jump vn5_ch16

# ---------- Ch16 ----------
label vn5_ch16:
    $ fv_bgm("standoff", fade=0.6)
    scene bg vn5_014
    $ fv_focus("nereus", "neutral")
    "长案擦过两遍，烛台挪到右角，迪米特里把七页账本从包袱里抽出来。"
    call vn5_cg_mount_cg16  # CG 挂载: cg16
    "他用爪尖挑起第一页的页角，翻过去，纸面没沾一点墨。"
    "他一页页翻过去，每页都摊平，指尖压一压折痕，接着翻。"
    "七页铺满整张长案，油灯的光照到最末一行的合计数。"
    "七页账边的墨迹半干，指腹蹭过去不起粉，页角折痕压得很平。"
    "金秤从袖中取出，压在正中，秤砣一点点推到科斯塔斯那一侧；秤砣空心，底膛漏着灯影。"
    "科斯塔斯站在案尾，契约匣抱在胸前，尾巴垂着不动。"
    $ fv_focus("syros", "serious")
    $ fv_focus("syros", "neutral")
    syros "数目我核过。第七页末行，多记了三百斤谷。"
    $ fv_focus("nereus", "neutral")
    nereus "三百斤，放到秤上，轻得很。"
    "迪米特里用爪尖点了点第五页的一行，纸面随着指势凹下去又弹平。"
    $ fv_focus("nereus", "serious")
    nereus "围城第九年，谷雨后三天，狐国向海国借龙一条。"
    $ fv_focus("nereus", "confident")
    nereus "利息按季滚，滚到今日，本息折龙九条。"
    $ fv_focus("syros", "serious")
    syros "八条半。我在页脚按过墨点。"
    $ fv_focus("nereus", "neutral")
    nereus "墨点是你按的，秤是我的。"
    "科斯塔斯抿了下嘴，才把匣子往前送了半寸。"
    $ fv_focus("syros", "neutral")
    syros "我算过。八条半，一分不多。"
    $ fv_focus("nereus", "neutral")
    nereus "九条。念你远来，先给个余地。"
    nereus "龙抵债，今日交割，尾数抹掉三百斤。"
    "秤砣对着科斯塔斯的胸口，秤杆上的星在烛光里一颗一颗亮。"
    "科斯塔斯低头看了一眼匣子上的铜锁，又抬眼去看那颗对着他的秤砣。"
    $ fv_focus("syros", "sad")
    syros "龙不是谷。谷能记账，龙……"
    "他停了半句，把匣子抱得更紧，锁扣硌进袍子的褶里。"
    $ fv_focus("syros", "neutral")
    syros "接得上接不上，我要看过原件。"
    $ fv_focus("nereus", "neutral")
    nereus "原件在你怀里。"
    "科斯塔斯的手指停在锁扣上，指腹压了两下没按下去。"
    nereus "狐国算吏，数目你比谁都清楚。"
    nereus "七页，我只铺出来看，一页都不收走。"
    "迪米特里把爪尖搭回第一页的页角，等着，唇先动了动，眼没动。"
    "秤砣还在科斯塔斯那侧，纹丝不晃。"
    $ fv_focus("syros", "neutral")
    syros "利息滚法，第九年那一条写的是季结。"
    syros "季结改年结，我认八条半。"
    $ fv_focus("nereus", "neutral")
    nereus "季结是我让的，不是你认出来的。"
    "他抽回爪尖，在案沿轻轻敲了两下，掌垫落在木面上没出声。"
    nereus "九条。龙抵债，今晚定。"
    "科斯塔斯盯着第五页，眼下那几道纹在烛光里显出来。"
    "他忽然把契约匣往前一送，压在第一页的正中。"
    "匣底磨过纸面，把那行的年份盖住了。"
    $ fv_focus("syros", "neutral")
    syros "先压着。原件，原件在这儿。"
    "迪米特里的眼落在匣子底下露出的半行小字上，又落回秤杆。"
    $ fv_focus("nereus", "neutral")
    nereus "压住了纸，压不住秤。"
    "秤砣仍对着科斯塔斯，烛芯在这时爆了一声。"
    "科斯塔斯的手没离开匣盖，指节抵着锁扣，白了一块。"
    "迪米特里没有去碰那只匣子。"
    "他把第二页从长案底下抽出来，爪尖挑着页角，铺平。"
    nereus "第二页，箭册的尾数。放到秤上，是四成。"
    $ fv_focus("syros", "neutral")
    syros "箭册是围城的东西，不算。"
    "迪米特里的唇先动了，眼随后才动。"
    $ fv_focus("nereus", "neutral")
    nereus "账不问年头，账问数目。"
    "科斯塔斯抱着匣子退了半步，后腰抵上柜沿。"
    "他低头翻开匣盖，里面那本私册的边角卷着，他没抽出来，只把盖子压回去。"
    $ fv_focus("syros", "neutral")
    syros "第九年的仓册我算过。配给簿、箭册、柴炭，分开记。分开才接得上。"
    $ fv_focus("nereus", "neutral")
    nereus "分开，我报九条。合起来，报七条。"
    "金秤在案心，秤砣黑沉，正对着科斯塔斯的胸口。"
    "迪米特里用爪尖把第三页推过去，纸边停在秤杆前两指。"
    nereus "这是配给簿的抄底。圣王签的那一页，我留了原件。"
    "科斯塔斯的手指在匣锁上停住。"
    $ fv_focus("syros", "neutral")
    syros "原件。"
    $ fv_focus("nereus", "neutral")
    nereus "在我船上。龙一，龙二，各押一页。"
    "烛火矮了一截，科斯塔斯眼下那几道纹暗下去又亮起来。"
    "他忽然抿住嘴，才出声。"
    $ fv_focus("syros", "neutral")
    syros "你把尼基塔斯押在纸上了。"
    $ fv_focus("nereus", "neutral")
    nereus "我把纸押在纸上。放到秤上，等重。"
    "迪米特里把第四页、第五页并排铺开，页脚的墨点一个对着一个。"
    "科斯塔斯的目光落在那排墨点上，看了很久。"
    $ fv_focus("syros", "neutral")
    syros "这些墨点，不是我按的。"
    $ fv_focus("nereus", "neutral")
    nereus "是你的继任按的。第八年冬。"
    "科斯塔斯抱匣子的手紧了一紧，匣角硌进胸口。"
    "他把匣子放到长案上，掀开盖，抽出那本卷边的私册。"
    $ fv_focus("syros", "neutral")
    syros "第九年冬，仓里的柴炭短了三百捆。我记在这页。"
    "他把私册翻开，推到私册对面的空处，指腹压着那行数目。"
    "迪米特里的爪尖落在自己账本的第六页上，没有翻。"
    $ fv_focus("nereus", "neutral")
    nereus "三百捆，折三条。你替谁认。"
    $ fv_focus("syros", "neutral")
    syros "我替簿子认。簿子上的数，得结清。"
    "迪米特里终于翻过第六页，页面上是空的，只在右下角有一个按好的墨位。"
    $ fv_focus("nereus", "neutral")
    nereus "这一页，留给柴炭。"
    "他把金秤提起来，搁在那页空白的正中，秤砣转了半圈，停住。"
    nereus "九条，去柴炭三条，剩六条。龙一今晚进港，抵两条。"
    "科斯塔斯盯着秤砣停住的方向，正对着自己第七页的位置。"
    $ fv_focus("syros", "neutral")
    syros "剩四条呢。"
    $ fv_focus("nereus", "neutral")
    nereus "剩四条，你签。"
    "科斯塔斯的手从私册上收回来，在袍角上蹭了一下。"
    "他呵了口气，凑近匣盖内侧那面小铜镜，用袖口抹了抹，又看。"
    $ fv_focus("syros", "neutral")
    syros "我签，签的是算吏的印。印在仓里。"
    $ fv_focus("nereus", "neutral")
    nereus "仓里的印，明日辰时取。秤留在这儿。"
    "迪米特里把七页账本一页页收拢，只留下那页压着金秤的空白。"
    "他起身，海袍的下摆扫过案腿，金链晃了一下。"
    nereus "狐国算吏，秤先放你这儿。"
    "门外的更声过了二下，科斯塔斯还站在案前，匣子抱着，私册夹在匣盖上。"
    $ fv_focus("syros", "neutral")
    "金秤留在案上正中，秤砣对着门。"
    "科斯塔斯把私册从匣盖上抽下来，翻开，指腹压住页脚的墨点。"
    syros "四条，一晚，仓印。"
    "他把私册合上，塞进匣底，匣子往怀里又收了半寸。"
    "案角那盏油灯芯子结了个花，他用指甲掐掉，火苗矮了一截。"
    "更声从巷子那头传来，第三下，慢。"
    $ fv_focus("syros", "serious")
    "他绕开长案，走到门边，把耳朵贴在门板上。"
    "门外没有脚步声，只有檐下水滴敲在阶石上。"
    $ fv_focus("syros", "neutral")
    syros "秤在这儿，人不在。"
    "他退回案前，盯着金秤的秤星，从砣这边数到钩那边，十二颗。"
    "他数完一遍，又数了一遍，第二遍数到第七颗停住。"
    syros "我说过我没有银。他先报的价。"
    "他把契约匣抱紧，尾尖在袍后压出一道折。"
    "灯油晃了一下，秤砣的影子在案面上拉长，又缩回去。"
    "他伸手，指尖离秤盘半寸，收回来。"
    $ fv_focus("syros", "serious")
    "后窗外有爪垫落地那种闷响，两下，停。"
    "他转身贴着墙根，走到窗下，从窗纸的破口往外看。"
    "院子里立着一条影子，肩宽，头微偏，正在听这边的动静。那是城上换班下来的巡夜人，按例绕后院看一眼账房的灯。"
    "影子站了一会，转身，走出院门，脚步声没有。"
    $ fv_focus("syros", "neutral")
    syros "不是他。他走门。"
    "他回到案前，把契约匣放在膝上，重新抱好。"
    "他低头看匣盖内侧的铜镜，镜面里映着灯和他自己眼下的纹。"
    "他用袖口把镜面抹了一遍，镜里那条纹没抹掉。"
    syros "明日辰时。仓印，取完，回来销这条。"
    "他把私册从匣底又抽出来，翻到配给簿誊抄的那页。"
    "页脚一个墨点，是他昨晚核完按的。他盯着那个墨点看了很久。"
    "灯芯又结了一个花。这次他没掐。"
    "他把私册按页脚那处对折，墨点朝里，塞回匣底最深处。"
    "更声第四下过了。案上的金秤没人碰，秤砣还对着门。"
    "科斯塔斯坐上条凳，匣子从怀里挪到膝上，两只爪掌压在匣盖上。"
    "窗外檐水又滴了三滴。"
    "他数了。三滴，不多不少。"
    "他把金秤往案心推了一寸，让秤砣对准自己的方向，然后盯着它。"
    syros "秤先放我这儿。"
    "他重复了一遍，声音压得很低，尾音散在灯影里。"
    "膝上的爪垫慢慢收紧，匣盖的木棱在他掌下压出一道白印。"
    $ fv_focus("syros", "serious")
    "檐水滴到第七滴的时候，后院的门轴响了。"
    "科斯塔斯把匣子从膝上抱回怀里，两爪扣住盖沿。"
    "脚步声进屋，靴底沾着院子里的湿泥，一步一步不急。"
    $ fv_focus("nereus", "neutral")
    "迪米特里进门，肩上的雨水还没干，深蓝袍角贴着小腿。"
    "他先看案上的金秤，再看秤砣的朝向，最后看科斯塔斯。"
    nereus "挪了一寸。"
    $ fv_focus("syros", "neutral")
    syros "接得上，接不上，先过秤。"
    "迪米特里没坐。他伸出爪尖，把秤盘上的一粒灰拨掉，指腹没碰盘沿。"
    $ fv_focus("nereus", "neutral")
    nereus "九年前那笔，本银两千一百，利滚到今夜，四千七百六十。"
    "科斯塔斯的尾尖在凳沿上停住了。"
    $ fv_focus("syros", "neutral")
    syros "仓里的账我算过。城仓存粮，折价四千二。"
    $ fv_focus("nereus", "neutral")
    nereus "那是粮价。我收的是债。"
    "迪米特里从袖里抽出账本，摊在长案上，只翻了一页。爪尖挑页角，页页不沾墨。"
    "那一页上是配给簿的抄录，日期、数目、经手人，一格不缺。"
    $ fv_focus("syros", "neutral")
    syros "你从哪儿抄的。"
    $ fv_focus("nereus", "neutral")
    nereus "放回秤上再说。"
    "科斯塔斯抱匣的两臂收紧，匣角的铜片硌进胸口。"
    "他唇动了一下，眼睛没动。"
    $ fv_focus("syros", "neutral")
    syros "差五百六。我接得上。"
    $ fv_focus("nereus", "neutral")
    nereus "今夜接得上。谷雨后第七日呢。"
    "迪米特里的金眼落在秤杆的星点上，一粒一粒数过去，数到中间那颗停了。"
    nereus "利息停一夜。本金押你的簿。"
    "科斯塔斯低头看怀里的匣子，匣底那处折角隔着木板顶他的爪垫。"
    $ fv_focus("syros", "neutral")
    syros "簿不能出城仓。"
    $ fv_focus("nereus", "neutral")
    nereus "那就押抄本坐实的那三笔。"
    "迪米特里终于坐下，坐姿摊开，占满半条长凳。"
    "他把账本朝科斯塔斯推了半掌宽，停在金秤旁边。"
    nereus "按个墨点，秤砣就转向门。"
    "科斯塔斯盯着那页抄录，经手人一栏里，他自己的签押描得很深。"
    "他伸爪去够桌角的墨碟，半路停住，收回来按住匣盖。"
    $ fv_focus("syros", "neutral")
    syros "给我一夜。我核完仓底，明日日落给话。"
    $ fv_focus("nereus", "neutral")
    nereus "秤留你案上。砣对门，我明日来看它转向哪边。"
    "迪米特里起身，袍角的泥屑落在门槛内侧。他走到门口，没回头。"
    nereus "狐国算吏，压秤的从来不是银子。"
    "门合上。檐水又滴，一滴，两滴。"
    "科斯塔斯数到第三滴，伸手掐了灯花。"
    "他把账本朝自己拖过来，爪尖捏住页角，翻回经手人那一栏。"
    # CG: cg_vn5_ch16_01
    "墨碟里还剩小半池，他呵了口气，拿袍角抹了抹碟沿的铜环，才蘸笔。"
    $ fv_focus("syros", "neutral")
    "笔尖落回经手人那栏，墨点比平日大了一圈。"
    "他核完一页，页脚按一个墨点，按完把手在袍角擦净。"
    $ fv_focus("syros", "serious")
    "三页下去，铜镜被他从匣底翻出来，呵气抹过，对了自己一眼，又扣回匣里。"
    $ fv_focus("syros", "neutral")
    syros "我算过。第九年起的仓耗，接不上。"
    "他把那页翻过去，抽出私册，只看了半行就合上。"
    "私册的封皮压进契约匣最底下，匣盖合拢时发出一声轻响。"
    "门被叩了两下，门外巡夜人隔着门板报了句，长街有人提灯巡过。"
    "科斯塔斯把匣抱回胸前，指腹压在铜扣上，没松开。"
    $ fv_focus("syros", "serious")
    "他重新摊开账本，翻到末页的合计位。"
    "爪尖捏页角的力道比先前重，页角折出一道白痕。"
    "仓底的旧账一格一格誊过去，写到狐国那行，笔停了三次。"
    $ fv_focus("syros", "neutral")
    syros "利滚了三代。"
    "他把这三个字落进纸面，落得很慢，笔画没有一处连着。"
    "窗外檐水断了，只剩更漏。他添了灯油，接着写。"
    "写到最后一行，砚里的墨只剩浅浅一层，他没再添，直接蘸。"
    "末页合计，他一笔一笔写完，把笔搁在墨碟沿上。"
    "纸上最后一行墨迹未干，他吹了半口气，停在原处，让它自己干。"
    "本息：狐国不清。另议：龙一头。"
    "他盯着那一行，伸手把私册从匣底抽回来，压在账本旁边。"
    syros "龙一头。"
    "他念了一遍，声音压在喉咙里，尾音散掉。"
    "金秤还搁在案角，秤砣正对房门。他看了很久，伸手把秤砣拨转半格，对着窗。"
    "拨完又拨回去，爪尖停在秤杆上没收回。"
    "更漏响到第四声，他把灯芯又掐短一分。"
    "账本合上，末页那行字透过来一点墨影。他起身，把窗闩落下。"
    # 回读：ch15 避祸 / 不问的处置在此留有呼应（两条路径可见不同一句）
    if flag_ch15_B_送他出城避祸:
        "被他送出城的那人，托人带回一句口信，落在私册夹缝里。"
    elif flag_ch15_C_只添炭不问:
        "灶里炭添过一回，他没再提那人去留的事。"
    if wire_auto:
        $ flag_ch16_salt = True
    else:
        menu:
            "抵盐场三年利息":
                $ flag_ch16_salt = True
                jump vn5_ch16_a
            "虚与委蛇拖到明日":
                $ flag_ch16_delay = True
                jump vn5_ch16_b
            "当面撕掉一页账":
                $ flag_ch16_tear = True
                jump vn5_ch16_c
    jump vn5_ch17

label vn5_ch16_a:
    $ flag_ch16_salt = True
    jump vn5_ch17

label vn5_ch16_b:
    $ flag_ch16_delay = True
    jump vn5_ch17

label vn5_ch16_c:
    $ flag_ch16_tear = True
    jump vn5_ch17

# ---------- Ch17 ----------
label vn5_ch17:
    $ fv_bgm("suspense")
    scene bg vn5_015
    $ fv_focus("syros", "neutral")
    "账房里只剩一盏油灯，灯芯结了花。"
    "科斯塔斯把契约匣抱在胸前，指节压在铜扣上。"
    call vn5_cg_mount_cg17  # CG 挂载: cg17
    "桌角搁着那把旧木勺，柄上有他昨夜咬出的浅痕。"
    "他呵了口气，抹了抹袖中铜镜，又收回去。"
    # 回读（场景级）：ch16 账本处置不同，案角折页与撕口在本章开场可见差别
    if flag_ch16_salt:
        "抵盐场三年利息的那页折页压在案角，页边压出一道指痕，墨色未干。"
    elif flag_ch16_tear:
        "账本缺了一页，撕口不齐，纸茬翘在装订线外，案面找不到那半张纸。"
    "门缝先透进来一线金光，然后是气味，烧过檀木又冷掉的味。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯的声音先到，人后到。"
    pyros "第九年的账房，比第三年更矮了。"
    "长尾从门槛上拖过去，鳞片刮过木地板，留下一道极轻的白。"
    "他先凑近空气闻了闻，鼻端动了动，才落座。"
    $ fv_focus("pyros", "serious")
    pyros "灯油掺了松脂，你们城里的账，也掺了松脂。"
    $ fv_focus("syros", "neutral")
    syros "账在这里。"
    "科斯塔斯把匣子放上桌，手没离开铜扣。"
    "尼基塔斯不接，爪尖挑开第一册，翻的是页脚那本，墨点最密的那本。"
    $ fv_focus("pyros", "confident")
    pyros "配给簿，围城后六个月。"
    $ fv_focus("syros", "serious")
    syros "你记性好。"
    $ fv_focus("pyros", "neutral")
    pyros "我记的不是账，是三代。"
    "爪指停在某一页，指腹按住页脚。"
    pyros "这一页，你按了两个墨点。"
    $ fv_focus("syros", "neutral")
    syros "核了两遍。"
    $ fv_focus("pyros", "neutral")
    pyros "核两遍的页，通常差得最多。"
    "科斯塔斯抿了下嘴，才敢接话。"
    $ fv_focus("syros", "neutral")
    syros "差的部分我补上了。"
    "尼基塔斯竖瞳收窄一线，合上册子。"
    $ fv_focus("pyros", "neutral")
    pyros "补上的，叫赊。"
    "他把木勺拉到鼻端，闻了闻，又推回去。"
    pyros "汤是糊的，你也吃这种东西。"
    $ fv_focus("syros", "neutral")
    syros "仓里的米先紧着伤兵。"
    $ fv_focus("pyros", "neutral")
    pyros "所以你欠我的那一份，欠了四天。"
    "科斯塔斯把匣子重新抱回怀里，抱得比刚才紧。"
    "油灯的花掉下来，落在桌面上，他用袖口压灭。"
    $ fv_focus("syros", "neutral")
    syros "利钱我认，本金我也认。"
    $ fv_focus("pyros", "neutral")
    pyros "认，是账房的话。"
    "尼基塔斯的手爪收进袍袖，肩背的黑鳞在灯下泛出旧裂纹。"
    pyros "今晚你不是来认账的。"
    "科斯塔斯低头看匣子的铜扣，看了很久。"
    $ fv_focus("syros", "neutral")
    syros "我想问一件事。"
    $ fv_focus("pyros", "neutral")
    pyros "问。"
    $ fv_focus("syros", "neutral")
    syros "契约还能改条款吗。"
    "尾梢在地板上停住了。"
    $ fv_focus("pyros", "neutral")
    pyros "能。代价照旧翻倍。"
    $ fv_focus("syros", "neutral")
    syros "我算过。"
    $ fv_focus("pyros", "neutral")
    pyros "算过什么。"
    "科斯塔斯的句子到这里断了一次，他把左耳残缺的那半侧偏向灯。"
    $ fv_focus("syros", "neutral")
    syros "销一笔。"
    $ fv_focus("pyros", "neutral")
    pyros "销哪一笔。"
    $ fv_focus("syros", "neutral")
    syros "把债主销掉。"
    "账房里静下来，灯芯又结了一朵花。"
    "尼基塔斯金色的眼睛落在他脸上，一眨不眨。"
    $ fv_focus("pyros", "neutral")
    pyros "再说一遍，用全名说。"
    "科斯塔斯的手指抠进匣子的铜扣，指腹压得发白。"
    $ fv_focus("syros", "neutral")
    syros "让债主消失。"
    $ fv_focus("syros", "serious")
    "匣子的铜扣在他指腹下弹开，露出一枚暗铜契约环。"
    "他把环推到桌心，手没有停。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯先闻了一下空气，尾尖在地板上拖了半圈。"
    pyros "第九年了，你按环的手总算不抖。"
    "科斯塔斯把环按下，桌面上泛起一圈暗红的纹，又沉下去。"
    "他核完数目，在页脚按了一个墨点。"
    $ fv_focus("syros", "neutral")
    syros "结清。这一笔，销账。"
    $ fv_focus("pyros", "neutral")
    pyros "销账可以。"
    "尼基塔斯翻开账册，先翻中间最容易涂改的那一册。"
    pyros "这次收什么。"
    "科斯塔斯的手停在墨点上。"
    "灯花爆了一声，他没有抬头。"
    $ fv_focus("syros", "sad")
    syros "……"
    $ fv_focus("pyros", "neutral")
    pyros "我问了三遍，你答不上来。"
    "尼基塔斯合上册子，竖瞳缩成一线。"
    pyros "从前你收年头，收名字，收你自己的东西。这次收什么，科斯塔斯。"
    "科斯塔斯抱紧了契约匣，绷住脸，才出声。"
    $ fv_focus("syros", "neutral")
    syros "我算过。账能接得上。"
    $ fv_focus("pyros", "neutral")
    pyros "账接得上，人接不上。"
    "爪子收进袍袖，尼基塔斯站起身，长尾扫过门框。"
    pyros "跟我来。销账总得让债主看着。"
    $ fv_focus("pyros", "neutral")
    "黑水陂的雾贴着水面走，船桅的影子一根一根浸在里面。"
    $ fv_focus("syros", "serious")
    "科斯塔斯怀里抱着匣子，指腹把铜扣磨得发热。"
    $ fv_focus("syros", "neutral")
    syros "迪米特里的船，十三艘。债契在这匣里。"
    $ fv_focus("pyros", "neutral")
    pyros "连人带纸。"
    "尼基塔斯俯下身，鼻端凑近水面，闻了很久。"
    pyros "旧木头的味道，泡了三年的债，腌得不算透。"
    "他抬爪，水面的雾忽然立起来，围成一道直的墙。"
    "第一艘船倾斜的时候没有声音，桅杆先没进去。"
    "第二艘、第三艘，吃水线一节一节被雾吞掉。"
    "科斯塔斯数着船沉，数到十三，手指停在匣盖上。"
    $ fv_focus("syros", "neutral")
    syros "债契也要沉。"
    $ fv_focus("pyros", "neutral")
    pyros "你说的，销账。"
    "匣子在他怀里抖了一下，他自己把匣盖打开。"
    "一沓纸从匣里浮起，纸边发黑，一片一片跟着船没进雾里。"
    "最后一页是迪米特里的全名，墨迹在水面上散开，散成灰。"
    "雾墙合拢，水面平了。"
    "只留那杆金秤浮在原处，秤盘空着，随水打转。"
    $ fv_focus("syros", "neutral")
    "科斯塔斯蹲下去，伸手够到秤杆，指尖碰到金，又缩了回来。"
    syros "秤没沉。"
    $ fv_focus("pyros", "neutral")
    pyros "它认得旧主。留着。"
    "尼基塔斯直起身，金眼落在秤上，一眨不眨。"
    pyros "债主销掉了。收的东西，你还没给我。"
    "雾里传来一声船板断裂的闷响，很远。"
    "金秤转了半圈，秤盘停在两人中间。"
    "科斯塔斯把秤从水里捞起来，水顺着秤杆滴回黑水陂。"
    $ fv_focus("syros", "neutral")
    syros "还差什么。"
    $ fv_focus("pyros", "neutral")
    pyros "你先数清自己手里剩什么，再问我。"
    "秤被他塞进契约匣，匣盖压了两下才合拢。"
    pyros "九年的配给簿，箭册，人名册。"
    "尼基塔斯先闻空气，鼻端朝雾墙方向停了一息。"
    pyros "烧过的纸味。你销了多少。"
    $ fv_focus("syros", "neutral")
    syros "三十七个名字。都是死了的。"
    "雾往水面上塌，露出对岸半截码头。"
    "码头桩上还拴着一条小船，船身歪着，缆绳泡得发胀。"
    $ fv_focus("pyros", "neutral")
    pyros "舰队旗沉下去的时候，你在城墙上。"
    $ fv_focus("syros", "neutral")
    syros "我在数箭。"
    $ fv_focus("pyros", "neutral")
    pyros "数完了吗。"
    $ fv_focus("syros", "neutral")
    syros "差四百支，接不上。"
    "科斯塔斯沿着水边走，脚下的泥一步一步陷下去。"
    "尼基塔斯没跟上去，黑鳞的肩背在雾里停着，长尾扫过水面。"
    $ fv_focus("pyros", "neutral")
    pyros "差四百支，你用三个死人的名字补上。"
    $ fv_focus("syros", "neutral")
    syros "账要平。"
    $ fv_focus("pyros", "neutral")
    pyros "账平了，人没了。这笔你打算记在谁名下。"
    "他的手停在契约匣上，指节压着匣角。"
    $ fv_focus("syros", "neutral")
    syros "记在我名下。"
    $ fv_focus("pyros", "neutral")
    pyros "你名下已经没有可抵的东西了。"
    "远处传来橹声，一下，又一下，从雾墙另一侧过来。"
    "科斯塔斯抿了下嘴，才敢出声。"
    $ fv_focus("syros", "neutral")
    syros "还有人活着。"
    $ fv_focus("pyros", "neutral")
    pyros "一条舢板，两个人，撑不动远水。"
    "小船靠上码头，缆绳被一只湿透的爪子抓住，拽了三下才系紧。"
    "船上下来的旧兽披着半张湿帆布，把帆布包搁在码头桩边，没上前。"
    "帆布包里是三袋麦、一包盐、一截裹布缠死的残肢，绷带残段上还拴着半截断缰绳。"
    "尼基塔斯捏起一撮麦，凑到鼻端闻了闻。"
    pyros "没霉。这两个月守得比城仓干净。"
    "麦粒从他爪缝漏回袋里，一粒不少。"
    pyros "粮归城，残肢归我。"
    "旧兽下巴一低，把空帆布卷回肩上，退回舢板。"
    pyros "死物抵死账，最干净。"
    "包扎残肢被放上金秤的秤盘，秤杆晃了晃，平了。"
    "秤针偏到力尽那一格才回正，指针落下的位置正对着第三颗秤星。"
    "尼基塔斯一条前肢压上秤盘，替他把这一愿的力尽担住，肩背鳞纹又裂开一道。"
    "科斯塔斯伸手去扶秤杆，爪停在龙腕边，没有扶上去。"
    "科斯塔斯在旁边看着，左耳缺的那半边动了动。"
    $ fv_focus("syros", "neutral")
    syros "你收这东西做什么。"
    $ fv_focus("pyros", "neutral")
    pyros "记账。账上得有实物，不然我记不住你们这一城。"
    "科斯塔斯想起什么，手在匣沿上停了一下。"
    $ fv_focus("syros", "neutral")
    syros "其实我已经忘了自己为什么想救这座城。"
    "雾墙那边又塌下来一角，露出更远的黑水。"
    "舰队旗沉下去的那截水面，现在只剩一圈一圈的纹，散到岸边就没了。"
    $ fv_focus("pyros", "neutral")
    pyros "旗沉的时候我在场。粮沉的时候我也在场。"
    pyros "救到今天，我数不出一件是为谁做的。"
    "科斯塔斯低头核那杆秤，指腹把秤星一颗一颗摸过去。"
    $ fv_focus("syros", "neutral")
    syros "你不用记。我替你记。"
    $ fv_focus("pyros", "neutral")
    pyros "你的册子烧了三十七页。"
    $ fv_focus("syros", "neutral")
    syros "烧的是死籍。活人的那半，我贴身带着。"
    "契约匣被他翻开一角，露出夹层里一卷薄薄的私册。"
    "尼基塔斯凑近看了一眼，竖瞳缩了缩，又松开。"
    $ fv_focus("pyros", "neutral")
    pyros "字很小。"
    $ fv_focus("syros", "neutral")
    syros "省纸。"
    "旧兽把三袋麦扛上肩，帆布重新裹好，退回雾里。"
    syros "仓门留着，我后半夜到。"
    "橹声退回雾里，一步一步远了。"
    "尼基塔斯把残肢收进袍袖，爪尖在袖口里停住。"
    $ fv_focus("pyros", "neutral")
    pyros "天黑前，把活人那半册子给我看一遍。"
    $ fv_focus("syros", "neutral")
    syros "看完就还我。"
    $ fv_focus("pyros", "neutral")
    pyros "看完销一页。"
    "科斯塔斯的手按在夹层上，没有抽出来。"
    $ fv_focus("syros", "neutral")
    syros "哪一页。"
    $ fv_focus("pyros", "neutral")
    pyros "写你自己名字的那一页。"
    "水面的纹散尽了，金秤留在秤架上，秤盘朝上，空着。"
    "科斯塔斯把私册压回夹层，匣扣合上，抱回胸前。"
    "雾从两人脚边退开，露出一段湿石阶，一直通向城门方向。"
    $ fv_focus("syros", "neutral")
    "湿石阶一级一级往下没进水里，最下面三级只剩个边。"
    "科斯塔斯踩上第一级，鞋底的水顺着石缝淌下去。"
    "尼基塔斯跟在后面，长尾扫过石面，拖出一道湿痕。"
    "海面上没有声音。"
    "没有浪，没有鸟，水面上再听不到一下橹声。"
    syros "水太静了。"
    $ fv_focus("pyros", "neutral")
    pyros "静得是一锅忘了添柴的汤。"
    "科斯塔斯没有接话，把契约匣又往怀里拢了拢。"
    "匣面上凝了一层薄潮，他用袖口擦了一下，扣子再按一遍。"
    "石阶尽头是一段塌了半边的堤，堤上钉着旧缆桩，桩头的麻绳烂成了絮。"
    "尼基塔斯先停下，鼻端朝堤后那片黑压压的屋影嗅了嗅。"
    pyros "城门里没有活火的气味。"
    $ fv_focus("syros", "neutral")
    syros "配给的柴，三天前就停了。"
    $ fv_focus("pyros", "neutral")
    pyros "停给谁。"
    $ fv_focus("syros", "neutral")
    syros "停给外城。内城还剩两日的量，我算过。"
    "尼基塔斯的眼在黑里亮着，竖瞳没有动。"
    $ fv_focus("pyros", "neutral")
    pyros "两日。那本册子里，两日之后一页是空的。"
    "科斯塔斯脚下顿了半步。"
    $ fv_focus("syros", "neutral")
    syros "空页也是页。"
    "堤道上积着旧年的碎陶，爪与靴底都碾过去，声音干得发脆。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯在一处半塌的棚子前停住，伸手抽出一把缺柄的木勺。"
    "他把勺凑到鼻端，闻了很久，勺沿上还挂着一圈发白的垢。"
    pyros "煮过鱼，煮过草，最后煮的是皮子。"
    $ fv_focus("syros", "neutral")
    syros "围城第三年起的顺序。"
    $ fv_focus("pyros", "neutral")
    pyros "第二年的汤就该是这个味了，你迟了一年记账。"
    "科斯塔斯把木勺从他爪里接过来，翻过来看勺背。"
    "勺背有一道刻痕，他指腹在痕上按了按。"
    $ fv_focus("syros", "neutral")
    syros "这不是账。是配给点自己做的记号，一日一划。"
    $ fv_focus("pyros", "neutral")
    pyros "划到哪一天为止。"
    "科斯塔斯数完勺柄上那些深浅不匀的旧刻，没有报数。"
    "他把木勺放回塌棚里，原样放正。"
    "堤道尽头横着一道拒马，木桩上缠的铁丝锈成了红褐色。"
    "尼基塔斯不绕，爪背在铁丝上一压，锈丝断口齐整地垂下去。"
    "科斯塔斯侧身过去，袍角没有碰到铁丝。"
    $ fv_focus("syros", "neutral")
    syros "门洞里有人。"
    $ fv_focus("pyros", "neutral")
    pyros "两个，喘得很浅。"
    "门洞的火把只剩一根，斜插在砖缝里，火苗矮得贴着皮。"
    "门洞里两个守夜的从阴影里挪出来半步，枪杆拄地，枪头是磨平的旧犁尖。"
    $ fv_focus("syros", "neutral")
    syros "没有口令了。上月就停了。开半扇。记一笔，我进城，后头这位跟着，不记名字。"
    "守夜的看清是算吏，视线在黑鳞上停了一停。"
    "科斯塔斯从匣侧摸出一小截干鱼干，递过去。"
    syros "今夜的柴火从我名下支，两个人分。"
    "枪杆从门缝里撤走。"
    "半扇门推开，铰轴的锈响在死水的映衬下格外长。"
    # CG: cg_vn5_ch17_01
    $ fv_focus("syros", "serious")
    $ fv_focus("pyros", "neutral")
    "长街两侧的铺门都钉了条板，条板缝里没有灯。"
    "科斯塔斯走在半步之前，报街名，一声一个。"
    $ fv_focus("syros", "neutral")
    syros "谷仓巷，箭册房，配给点。"
    $ fv_focus("pyros", "neutral")
    pyros "慢些。你数的不是路，是欠条。"
    "科斯塔斯的声音低下去，句子跟着短了。"
    $ fv_focus("syros", "neutral")
    syros "……都是要销的。"
    "街心一口井，井绳断在辘轳上，垂进井里没有碰到水的响。"
    "尼基塔斯探头朝井里嗅了嗅，随即直起身。"
    $ fv_focus("pyros", "neutral")
    pyros "井是干的。那锅汤的最后一味，也是。"
    "科斯塔斯在配给点的门板前停下，从怀里摸出铜镜，呵了口气，抹了再看。"
    "镜面照出他眼下的纹，比昨日深了一线。"
    "他把镜子收回去，抬手在门板的条缝上叩了三下，隔两息，又两下。"
    "门内没有回应，只有一串很轻的、指尖划过泥地的声音。"
    "科斯塔斯的手停在门板上，没有叩第三轮。"
    pyros "里面那位，等的是回数，不是你。"
    $ fv_focus("syros", "neutral")
    syros "是我定的暗号。第三轮，才是人。"
    $ fv_focus("pyros", "neutral")
    pyros "那就没人了。"
    "科斯塔斯把契约匣抵在门板上，额头也抵上去，闭了一下眼。"
    "尼基塔斯立在半步外，尾尖在石面上慢慢扫，不催。"
    "科斯塔斯直起身，从袖里摸出炭条，在门板条缝内侧划了一道短横。"
    $ fv_focus("syros", "neutral")
    syros "配给点，本日未发。记这一笔。"
    "炭条断在里面那半截掉下来，落在门槛上。"
    "尼基塔斯弯爪把它拾起，搁回科斯塔斯摊开的掌心里。"
    $ fv_focus("pyros", "neutral")
    pyros "册子那页，回账房再看。"
    "科斯塔斯合拢手掌，握住那半截炭。"
    "街尾的风绕了一下，火把的味淡了，海面上还是没有声音。"
    $ fv_focus("syros", "neutral")
    "账房的油灯只剩半盏，灯芯结了花。"
    "科斯塔斯用指甲掐掉灯花，火光稳了一点。"
    "尼基塔斯进门先站在门侧，鼻端朝屋里嗅了一遍。"
    $ fv_focus("pyros", "neutral")
    pyros "有人半个时辰前翻过这屋，汗味还在梁上。"
    "科斯塔斯的手停在册柜的铜环上，回头看他。"
    $ fv_focus("syros", "neutral")
    syros "翻过哪里。"
    $ fv_focus("pyros", "neutral")
    pyros "先闻，后找，你猜。"
    "科斯塔斯拉开柜门，抽出一册，页脚按着他的墨点。"
    "他把册子抱到灯下，从中间翻起，翻到折角那页。"
    "页上配给数目是干净的小楷，一行一行，接得上。"
    "科斯塔斯盯着那页看了很久，手指压住页角。"
    $ fv_focus("syros", "neutral")
    syros "这页我核过，核完按了墨点。"
    "他翻到页脚，墨点还在，位置分毫不差。"
    syros "墨点还在。字不是我的。"
    "尼基塔斯踱过来，长尾从灯下扫过，影子晃了一下。"
    "他伸出爪，先翻回册子最前几页，从头看起。"
    $ fv_focus("pyros", "neutral")
    pyros "造假的都改末页，改头几页的手太生，藏不住。"
    "前几页的笔迹是科斯塔斯的，越往后，笔画里掺进别的东西。"
    "尼基塔斯把册子凑近鼻端，闻折角那页的纸边。"
    pyros "墨是新研的，掺了水，薄。像汤兑多了。"
    "科斯塔斯从怀里摸出旧木勺，勺柄上缠着布条。"
    "他没递过去，只把勺举到灯下转了半圈。"
    $ fv_focus("syros", "neutral")
    syros "这把勺量了九年配给，克两没差过。"
    "尼基塔斯的爪收进袍袖，金眼在灯下眯了眯。"
    $ fv_focus("pyros", "neutral")
    pyros "所以造假的人，先拿你的勺对过数。"
    "科斯塔斯把勺塞回怀里，抱紧契约匣。"
    "他抽出下一册，又下一册，一册一册翻到折角页。"
    "第三册的折角页也被换过，第四册没有。"
    "他在两本被换的册页脚各补一个墨点，按得比平时重。"
    $ fv_focus("syros", "neutral")
    syros "两册。配给一册，箭册一册。"
    $ fv_focus("pyros", "neutral")
    pyros "箭册换得急，墨味还没散透。换的人今晚走不远。"
    "科斯塔斯合上箭册，指头在封皮上停着，没放下。"
    $ fv_focus("syros", "neutral")
    syros "仓房的钥匙在柜里，没动过。"
    $ fv_focus("pyros", "neutral")
    pyros "那钥匙就有了两把。"
    "灯芯又结花，屋里暗了一半。"
    "尼基塔斯没掐灯花，只把身子挪开半步，让门缝的风进来。"
    "风里带一点仓房那头的味，陈粮，麻袋，还有一点生铁。"
    pyros "仓房今晚有人守着铁器。你数过仓里的箭簇吗。"
    $ fv_focus("syros", "neutral")
    syros "我算过。上月结清，四百二十，册上有数。"
    $ fv_focus("pyros", "neutral")
    pyros "那现在去数实物。册子对不上的时候，我信实物。"
    "科斯塔斯把两册账塞回柜里，锁上铜锁，钥匙揣进袖袋。"
    "他吹熄油灯，屋里只剩门缝一线街火。"
    "尼基塔斯先行半步，长尾在门槛上绕了一下，收进屋里。"
    "科斯塔斯抱紧契约匣，跟出去，反手带上门。"
    "后院没有灯，月光把水缸的沿照出一线白。"
    "仓房的木门在院子那头，门闩的位置比白天低了半指。"
    "科斯塔斯走到门前，手先摸闩，闩是虚挂的。"
    $ fv_focus("syros", "neutral")
    syros "我锁过。落了闩，压了石。"
    "尼基塔斯站在他侧后，鼻端朝门缝嗅了嗅。"
    $ fv_focus("pyros", "neutral")
    pyros "人在里头，呼吸很浅，憋着的。一个。"
    "科斯塔斯的手离开门闩，退了半步，声音压得更低。"
    $ fv_focus("syros", "neutral")
    syros "先别推。他要是换册的，屋里还有册。"
    "他绕到仓房侧墙，墙根堆着麻袋，从缝里能看见仓内地面。"
    "仓内一点火光，照见半张脸和一个开着的木箱。"
    "箱里码着箭簇，码法不对，上面一层是齐的，底下空的。"
    "科斯塔斯贴着麻袋数，数刀一样数，嘴里不出声。"
    "数到一半，火光在仓内晃了一下，那人吹熄了灯。"
    "仓里黑下来，脚步声朝后墙的小门去了。"
    syros "后门。他从后门走。"
    "尼基塔斯的长尾在月光下扫了个来回，竖瞳缩成一线。"
    $ fv_focus("pyros", "neutral")
    pyros "追人你来，我守箱。数完的数目，先记在墙上。"
    "科斯塔斯用炭条在麻袋面上划了一道，朝后墙小门快步过去。"
    "尼基塔斯推开仓门，火盆里的余烬还红着。"
    "他蹲在木箱前，爪拨开上层齐整的箭簇。"
    "下面垫着捆好的干草，草上盖一层真箭簇，薄薄一层。"
    pyros "四百二十，数不出二十。"
    "他抽出一支真箭簇，对着火盆的红光，看了刃口的旧磨痕。"
    pyros "刃是磨过的，城头用过的。有人在吃库存的旧账。"
    "后墙小门那头，脚步声停了一下，又响起来，越来越急。"
    "尼基塔斯把箭簇放回草捆上，原样盖好，起身立在门侧的暗处。"
    "科斯塔斯的脚步声从后墙绕回来，先停在小门外，喘了两口。"
    $ fv_focus("syros", "neutral")
    syros "人往水边去了，脚印是新的，往黑水陂那头。"
    "尼基塔斯从暗处走出来，爪里还捏着那半截炭条。"
    $ fv_focus("pyros", "neutral")
    pyros "先别追。册子两本，箭簇缺二十，钥匙多一把。"
    "他把炭条搁在木箱沿上，摆正。"
    pyros "三笔。记下来，天亮前要接得上。"
    "科斯塔斯接过炭条，就着火盆的红光，在箱板内侧划下第一道。"
    "火盆里的余烬塌下去一块，红光小了一圈。"
    $ fv_focus("syros", "serious")
    "黑水陂的水面映着半城灯火，一沉一浮。"
    "新脚印沿着水边走，泥上还带着水汽，没干。"
    "科斯塔斯蹲下，手背贴近泥面，又收回来。"
    $ fv_focus("syros", "neutral")
    syros "不到半个时辰。往渡口那头去了。"
    "尼基塔斯立在岸石上，袍角垂进水汽里，鼻端朝下游嗅。"
    $ fv_focus("pyros", "neutral")
    pyros "汗味，麻袋味，还有灯油。他挑着担子，不轻。"
    $ fv_focus("syros", "neutral")
    syros "挑着担子，那不止搬册。"
    $ fv_focus("pyros", "neutral")
    pyros "像搬一场搬家。连账带货，一起清出去。"
    "下游渡口没有灯，只有一条缆绳的影子斜在水面上。"
    "科斯塔斯抱紧契约匣，往下游走了两步，停下。"
    $ fv_focus("syros", "neutral")
    syros "渡口的船，入了夜要报船牌。他等的是私船。"
    "尼基塔斯的爪从袍袖里伸出来，指尖点在岸石上。"
    $ fv_focus("pyros", "neutral")
    pyros "那就在船到之前，先见一见他。"
    jump vn5_ch18

# ---------- Ch18 ----------
label vn5_ch18:
    $ fv_bgm("day")
    scene bg vn5_110
    # CG: cg_vn5_ch18_01
    $ fv_focus("syros", "neutral")
    "账房的窗纸透进灰黄的光，照在摊开的配给簿上。"
    call vn5_cg_mount_cg18  # CG 挂载: cg18
    "科斯塔斯把契约匣抱在胸前，左手压着簿页，右手数完最后一列数目。"
    "他蘸墨，在页脚按下一个墨点。"
    # 回读（场景级）：ch12 国库副本是否上架，龙巢瓶架格位在本章开场可见差别
    # ROUND3 recall-flag_ch12_A_提议把国库副
    if flag_ch12_A_提议把国库副:
        "当初提议把国库副本存进龙巢瓶架，此刻那格已摆进副本，封皮朝外压着第三道刻痕。"
    elif flag_ch12_C_默记瓶架排布:
        "当初只默记瓶架排布、副本没上架，此刻那格仍空着，格底只落一层薄灰。"
    syros "城仓存粮，结到这里，还接得上七日。"
    "他把簿子合上，又翻开，指尖停在那行数目上。"
    $ fv_focus("syros", "serious")
    syros "七日。我算过。"
    "契约匣在怀里硌着，他低头看匣上的铜锁，呵了口气，用袖口抹了抹锁面。"
    "锁面上映出他自己的脸，眼下两道纹比昨日又深了一线。"
    "井册上少记了三口，疫纹从鳞缝里往外发暗，疫气一股一股收进去。"
    "他盯着看了三息，把匣子抱得更紧。"
    $ fv_focus("syros", "serious")
    $ fv_focus("syros", "neutral")
    syros "召唤阵，第七刀接第九刀。"
    "他从匣里取出刻刀，在案角的木料上比了一下，收住手。"
    syros "数刀只数刀。"
    "刀尖悬在木料上，他的手停了。"
    "窗外传来后院水桶磕碰的声响，他的尾巴抖了一下，尾尖的白毛扫过案沿。"
    syros "阵眼在窖口，引线走东墙。"
    "他报出一串位置，声音压得很低。"
    $ fv_focus("syros", "sad")
    syros "然后……"
    "他话停住了。"
    "刀尖还悬着，他没有落下去。"
    $ fv_focus("syros", "neutral")
    syros "然后，我召它，是为了……"
    "他抬起头，左耳烧缺的半边在光里露出毛边。"
    syros "配给簿是七日，箭册是四百二十支，人是……"
    "他的手指在簿页上按了一下，纸面没有留下墨。"
    syros "我算过。我算过什么。"
    "他把簿子又合上，抱匣的手收紧，指节压着匣盖。"
    "门口的光暗了一截，有人站进来。"
    $ fv_focus("nestor", "neutral")
    $ fv_focus("syros", "serious")
    "尼科斯把肩上的包袱卸下，先解左肩的带子，放到案边。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯，科斯塔斯。"
    "科斯塔斯的耳朵抖了一下，他没有立刻回头。"
    $ fv_focus("syros", "neutral")
    syros "回来了。"
    $ fv_focus("nestor", "serious")
    nestor "龙在陂那边卧着，没动。"
    "尼科斯摸了一下胸前的狗牌，又把手放下。"
    $ fv_focus("nestor", "confident")
    nestor "你脸色不对。"
    "科斯塔斯低了低头，才敢出声。"
    $ fv_focus("syros", "neutral")
    syros "我在核账。"
    $ fv_focus("nestor", "neutral")
    nestor "核账不用抱匣子抱成这样。"
    "科斯塔斯低头，看见自己两条手臂都缠在匣上，指节泛白。"
    "他松开一点，又收紧。"
    $ fv_focus("syros", "neutral")
    syros "尼科斯。"
    $ fv_focus("nestor", "neutral")
    nestor "在。"
    $ fv_focus("syros", "neutral")
    syros "我召它的时候，报的数目是多少。"
    "尼科斯的耳朵立起来，又慢慢背过去。"
    $ fv_focus("nestor", "neutral")
    nestor "出关的旧事，我不记数目。"
    $ fv_focus("syros", "neutral")
    syros "你记得地方，我记得数目。"
    "尼科斯走近半步，在案边站定，重心压得很稳。"
    $ fv_focus("nestor", "neutral")
    nestor "你问的是哪一回。"
    "科斯塔斯张了张嘴，叫不出下文。"
    "他改口，声音更短。"
    $ fv_focus("syros", "neutral")
    syros "城仓七日，箭四百二十。"
    $ fv_focus("nestor", "neutral")
    nestor "这是围城的账。"
    $ fv_focus("syros", "neutral")
    syros "对。"
    syros "召它，是为了接上这七日。"
    "他自己说完，又摇头，尾巴垂下来。"
    syros "不对。七日接不上，我用粮食接。"
    syros "我召它，是为了别的数。"
    "尼科斯没有接话，只把桌上的刻刀往案心推了推，刀尖朝外。"
    $ fv_focus("nestor", "neutral")
    nestor "别刻了。"
    $ fv_focus("syros", "neutral")
    syros "阵要走线。"
    $ fv_focus("nestor", "neutral")
    nestor "阵眼在窖口，你刚才自己报的。"
    "科斯塔斯的手停在刻刀上方，指头悬着。"
    "他忽然笑了，笑声很短。"
    $ fv_focus("syros", "neutral")
    syros "我报过。"
    "他放下刻刀，把契约匣重新抱正，铜锁贴着胸口。"
    "他呵了口气，又用袖口抹了一遍锁面。"
    "锁面里还是他自己的脸，纹路比先前深。"
    syros "我算过的东西，都记在页脚。"
    "他翻遍案上三本簿册，每一页脚都有墨点。"
    "没有一本记着召唤的数目。"
    $ fv_focus("syros", "serious")
    $ fv_focus("syros", "neutral")
    syros "墨点是我按的。"
    $ fv_focus("nestor", "neutral")
    nestor "你按了多少个。"
    $ fv_focus("syros", "neutral")
    syros "我数不清了。"
    "尼科斯把包袱往肩上正了正，站在案边没动。"
    $ fv_focus("nestor", "neutral")
    nestor "那先吃点东西。"
    "他从包袱里摸出一把干豆，放在案角，压住了摊开的箭册一角。"
    "科斯塔斯盯着那把豆，忽然直起身。"
    $ fv_focus("syros", "neutral")
    syros "豆。"
    $ fv_focus("nestor", "neutral")
    nestor "嗯。"
    $ fv_focus("syros", "neutral")
    syros "豆子的账，我记过。"
    "他翻开私册，指尖停在半页的地方，眼神散了一下。"
    "他翻不认得那半页的字了。"
    "他把私册合上，抱匣的手又收紧。"
    "窗外的光又暗了一线，后院的水桶不响了。"
    "案角那把干豆滚下来一颗，落在契约匣边上。"
    "科斯塔斯伸手把豆捡回去，放回案角，手停在案上没有收。"
    syros "我召它，是为了什么。"
    "尼科斯把狗牌摸出来，攥在手心。"
    $ fv_focus("nestor", "neutral")
    nestor "想不起来，就先别说。"
    $ fv_focus("syros", "neutral")
    syros "账不能空着。"
    $ fv_focus("nestor", "neutral")
    nestor "那你先记一笔欠的。"
    "科斯塔斯看着他，停了一下，拿过笔。"
    "他在私册页脚按下一个新的墨点。"
    "墨点边上，他什么字也没有写。"
    "账房里只剩笔搁回笔山的轻响。"
    $ fv_focus("nestor", "neutral")
    nestor "吃豆。"
    "科斯塔斯捏起一颗干豆，放进嘴里，慢慢嚼着。"
    $ fv_focus("syros", "neutral")
    "嚼完，他把那本没有字的墨点页摊平，压在契约匣底下。"
    "两条手臂重新缠回匣上。"
    "灯芯结了个花，没人去剪。"
    "案角的干豆还剩九颗。"
    $ fv_focus("syros", "neutral")
    "灯芯的花结没剪，火光往东墙的铜镜上晃。"
    "科斯塔斯从匣底下抽出私册，翻回前几页。"
    $ fv_focus("nestor", "neutral")
    nestor "找什么。"
    $ fv_focus("syros", "neutral")
    syros "我记过一笔。"
    "他一页页往后翻，指腹压着纸边，压得很慢。"
    syros "配给簿对得上，箭册对得上。"
    syros "就这一笔，接不上。"
    "翻到某页他停了，纸角捏在指间，没有出声。"
    $ fv_focus("nestor", "neutral")
    nestor "哪一笔。"
    $ fv_focus("syros", "neutral")
    syros "三行。"
    "他把册子转过去，推到案沿，推到尼科斯跟前。"
    syros "这三行，你认得我的字吗。"
    $ fv_focus("nestor", "serious")
    "尼科斯低头，耳朵先立起来，又慢慢塌回一半。"
    $ fv_focus("nestor", "neutral")
    nestor "是你的字。"
    $ fv_focus("syros", "neutral")
    syros "写的什么。"
    "尼科斯盯着那三行，盯了很久，才抬眼。"
    $ fv_focus("nestor", "neutral")
    nestor "要救一个人。"
    "科斯塔斯把手收回来，缩在袖子里。"
    $ fv_focus("syros", "neutral")
    syros "哪个。"
    $ fv_focus("nestor", "neutral")
    nestor "没写。"
    $ fv_focus("syros", "serious")
    "科斯塔斯把册子抽回去，摊平，重读那三行。"
    "读到第二行，他的眼睛停住，指尖没有动。"
    $ fv_focus("syros", "neutral")
    syros "是我写的。"
    syros "我想不起来救的是谁。"
    "尼科斯伸手，把灯芯的花结剪了。"
    "火光直了，镜面亮出一块。"
    "科斯塔斯起身，走到铜镜前。"
    "他对着镜面呵了一口气。"
    "白雾糊了半面镜子，他抬起手背，慢慢抹开。"
    "镜里的脸露出来，眼下反噬纹爬到了颧骨边。"
    "影子在镜里自行涨大一圈，贴在玻璃上，比站着的人近了半分。"
    "左耳缺的半边也在，尾尖的白也认得。"
    "他站在镜子前，一动不动。"
    "案上烛花爆了一声，他还是没动。"
    $ fv_focus("nestor", "serious")
    "他往后退了半步，肩膀先退，人才跟着退。"
    $ fv_focus("syros", "neutral")
    syros "脸是我。"
    syros "动机不是。"
    "尼科斯走到他旁边，镜子里两个影子。"
    $ fv_focus("nestor", "neutral")
    nestor "字是你写的。"
    nestor "你当时知道要救谁。"
    $ fv_focus("syros", "neutral")
    syros "我算过。"
    syros "九年的账都结清了，就这一笔挂着。"
    "他转身回到案前，把私册合上。"
    "契约匣抱回胸前，两条手臂缠紧，下巴抵在匣盖上。"
    $ fv_focus("nestor", "neutral")
    nestor "找当时的家什。"
    $ fv_focus("syros", "neutral")
    syros "什么。"
    $ fv_focus("nestor", "neutral")
    nestor "写这三行那天，你身边有什么。"
    "科斯塔斯在袖子里数手指，数到一半，手停住。"
    $ fv_focus("syros", "neutral")
    syros "围城第二年。"
    syros "箭册换过两回，配给簿是我接的。"
    syros "就这些。"
    "尼科斯把案角最后一颗干豆推到他面前。"
    $ fv_focus("nestor", "neutral")
    nestor "先吃。"
    "科斯塔斯没接，眼睛还落在私册的封皮上。"
    $ fv_focus("syros", "neutral")
    syros "没写名。"
    syros "是我自己不肯写，还是写了又被抹了。"
    "尼科斯没答，把灯芯又拨短了一截。"
    "科斯塔斯把那颗干豆捏进掌心，捏着，没吃。"
    "契约匣的铜扣抵着他的胸口，随呼吸一起一伏。"
    "私册压在匣侧，那三行朝里扣着。"
    "灯芯烧到一半，结了个黑花。"
    "科斯塔斯捏着干豆，忽然张开手心看了一眼，又合上。"
    syros "豆子数目对不上。"
    $ fv_focus("nestor", "neutral")
    nestor "就一颗。"
    $ fv_focus("syros", "neutral")
    syros "一颗也是数。"
    "他把豆子放回案角原来的位置，指腹在案面按了一下。"
    "契约匣还在怀里，他腾出一只手去掀私册的封皮。"
    "纸页边角卷了，掀动时有一股旧灰味。"
    "前三页只有水渍，没有字。"
    syros "写过。"
    syros "纸背有笔痕，正面被刮掉了。"
    "尼科斯凑近半步，肩甲挡了半边灯光。"
    $ fv_focus("nestor", "neutral")
    nestor "刮得干净。"
    nestor "有人不让你留名。"
    "科斯塔斯没接话，把册子翻回那三行，朝里扣好。"
    "他的指尖在封皮上停了停，又缩回契约匣上。"
    $ fv_focus("syros", "neutral")
    syros "箭册第一回换，是在西墙塌了以后。"
    syros "旧册子送火里烧了。"
    syros "我记得数目，记不全。"
    "尼科斯在他对面坐下来，木凳响了一声。"
    $ fv_focus("nestor", "neutral")
    nestor "西墙塌的时候，你在墙里还是墙外。"
    $ fv_focus("syros", "neutral")
    syros "墙里。"
    syros "粮仓在地窖上面，地窖没塌。"
    "他说完，绷住脸，才继续。"
    syros "那天死的人，我一个名字都报不出来。"
    "尼科斯的耳朵压下去一点，又抬回来。"
    $ fv_focus("nestor", "neutral")
    nestor "报数目。"
    $ fv_focus("syros", "neutral")
    syros "四十七。"
    syros "配给簿上销了四十七笔。"
    "他翻开私册中段，指着一行墨点。"
    syros "每销一笔，我按一个点。"
    syros "数到第三十一个，手抖，按重了。"
    "尼科斯看着那枚洇开的墨点，没伸手碰纸。"
    $ fv_focus("nestor", "neutral")
    nestor "三十一。"
    nestor "是哪个名字。"
    "科斯塔斯的手指停在墨点上方，停了很久。"
    "窗纸外面有风过，灯焰歪了一下。"
    $ fv_focus("syros", "neutral")
    syros "我不记得。"
    syros "我记得按下去的时候，纸是潮的。"
    syros "名字在潮的那一面，刮掉了。"
    "尼科斯伸手，把案角的豆子又推近他半寸。"
    $ fv_focus("nestor", "neutral")
    nestor "先吃。吃完接着翻。"
    "科斯塔斯这次把豆子捏起来了。"
    "豆子很硬，他放进嘴里，咬了一口，慢慢嚼。"
    "嚼着嚼着，他忽然停下来。"
    $ fv_focus("syros", "neutral")
    syros "你昨天进来的时候，左肩的甲带松着。"
    $ fv_focus("nestor", "neutral")
    nestor "今天也松。"
    $ fv_focus("syros", "neutral")
    syros "你解甲还是先卸左肩。"
    $ fv_focus("nestor", "neutral")
    nestor "一直是。"
    "科斯塔斯点头，把剩下的半颗豆咽下去。"
    $ fv_focus("syros", "neutral")
    syros "我认人，是认物件的。"
    syros "围巾、肩、狗牌。"
    "他伸手去够案上的铜镜，呵了一口气，用袖口抹。"
    "镜面亮起来，映出他自己的脸。"
    "眼下那两道纹，比昨天深，尾梢发灰。"
    "他看了三息，把镜子扣回案上。"
    syros "昨天在门口，我认了你的围巾才敢开门。"
    syros "今天看你，先看见肩。"
    syros "再过几天，我怕只剩围巾。"
    $ fv_focus("nestor", "neutral")
    nestor "围巾不换。"
    nestor "我不换。"
    "科斯塔斯伸手把私册往灯下挪了挪。"
    $ fv_focus("syros", "neutral")
    syros "接着翻。"
    syros "翻到不认字为止。"
    "他掀开中段，一页一页往上看。"
    "翻页声压得低，纸脆，指头放得很慢。"
    "翻到第十几页，他的手停住了。"
    "页上有一行字，笔画他认得，连起来读不出。"
    syros "这是……"
    "他把册子转了个方向，又转回来。"
    "灯焰在纸上晃，那行字跟着晃。"
    "他抬头看尼科斯。"
    "尼科斯的嘴在动，声音传过来，隔了一层。"
    "他看见围巾的蓝，看见肩线的宽，看见耳廓的轮廓。"
    "轮廓在动，拼不出脸。"
    "他连尼科斯的脸都开始模糊。"
    "字出口的时候，他自己先愣了一下。"
    "能叫出来。"
    $ fv_focus("nestor", "neutral")
    nestor "我在。"
    "尼科斯往前挪了半步，椅子腿在地板上磨出一声。"
    nestor "册子先放下，科斯塔斯，先看我。"
    "科斯塔斯把册子放平，手还压在页角上。"
    "他盯着尼科斯，眼睛一眨一眨。"
    "轮廓一点一点收拢，耳、吻部、眉骨上那道脱了痂的疤。"
    "拼上了。"
    $ fv_focus("syros", "neutral")
    syros "刚才差点认不出你。"
    $ fv_focus("nestor", "neutral")
    nestor "我知道。"
    nestor "你叫我了，就没认错。"
    "科斯塔斯抿了下嘴，很短，才把下面的话接上。"
    $ fv_focus("syros", "neutral")
    syros "这一页的字，我认得笔画，读不成句。"
    $ fv_focus("nestor", "neutral")
    nestor "给我看。"
    "科斯塔斯把册子推过去。"
    "尼科斯低头看，看了很久，手指在那一行字底下划了一道。"
    nestor "字我认得几个。"
    nestor "合起来不行。"
    $ fv_focus("syros", "neutral")
    syros "那就是这页不能念。"
    "他把册子抽回来，抱进怀里，契约匣还在胸口压着，册子叠在匣上面。"
    $ fv_focus("nestor", "neutral")
    nestor "不能念的页，先折角。"
    "科斯塔斯折了角，指头把折痕压实。"
    "灯焰矮了一截。"
    "他伸手把灯芯拨长，拨完才把手收回来，指腹上沾了灯油。"
    $ fv_focus("syros", "neutral")
    syros "数目还没核完。"
    $ fv_focus("nestor", "neutral")
    nestor "核。"
    "他重新摊开册子，从折角那页往后翻。"
    "翻页的节奏比刚才慢，每翻一页，指头在页脚停一停。"
    "数到某一页，笔尖蘸墨，在页脚按了一个墨点。"
    $ fv_focus("syros", "neutral")
    syros "这页结清了。"
    $ fv_focus("nestor", "neutral")
    nestor "还有多少页。"
    $ fv_focus("syros", "neutral")
    syros "七页。"
    "他一页一页往下数，数刀的刀不数，数账的账一笔一笔过。"
    "尼科斯坐在对面没动，耳朵立着，随他的翻页声一点一点偏。"
    "翻到倒数第三页，科斯塔斯的手停了。"
    "页上画着一个阵，线条细，走笔很稳。"
    syros "这个我认。"
    $ fv_focus("nestor", "neutral")
    nestor "是什么。"
    $ fv_focus("syros", "neutral")
    syros "锁页面的阵。"
    syros "刻它的时候，我只能数刀，数别的手会停。"
    $ fv_focus("nestor", "neutral")
    nestor "那我现在不说话。"
    "尼科斯把嘴闭上，尾巴收拢到腿边。"
    "科斯塔斯数刀，一笔，两笔，数到第三笔，爪节紧了一下。"
    "数完，他在页脚按了墨点。"
    $ fv_focus("syros", "neutral")
    syros "结清。"
    "尼科斯的耳朵这才转回正面。"
    $ fv_focus("nestor", "neutral")
    nestor "剩下几页。"
    $ fv_focus("syros", "neutral")
    syros "两页。"
    syros "这两页不折角，也不按点。"
    $ fv_focus("nestor", "neutral")
    nestor "为什么。"
    $ fv_focus("syros", "neutral")
    syros "这两页要留到最后。"
    "他把册子合上，契约匣和册子一起抱紧，下巴抵在匣盖上。"
    "灯焰又晃了一下。"
    "他呵了一口气，抹了抹案角那面小铜镜，凑近看。"
    "镜里的眼下纹比入夜时深了一道。"
    "他把镜子扣回案上，镜面朝下。"
    $ fv_focus("nestor", "neutral")
    nestor "看到了什么。"
    $ fv_focus("syros", "neutral")
    syros "没变多少。"
    "尼科斯没接话，起身把门闩落下，又坐回椅子上。"
    $ fv_focus("nestor", "neutral")
    nestor "两页留到最后，那我们现在做什么。"
    $ fv_focus("syros", "neutral")
    syros "等天亮。"
    $ fv_focus("nestor", "neutral")
    nestor "等天亮之前，你先吃点东西。"
    "尼科斯从背包里摸出一块干饼，掰了一半，放在案上，推过去。"
    "科斯塔斯腾出一只手接住，没吃，先把干饼挪到铜镜旁边摆正。"
    $ fv_focus("syros", "neutral")
    syros "你吃你那半。"
    $ fv_focus("nestor", "neutral")
    nestor "我吃。"
    "屋里只剩咬饼的声音，和灯芯偶尔一响。"
    $ fv_focus("syros", "neutral")
    $ fv_focus("nestor", "neutral")
    "灯芯又响了一声，火苗矮下去半截。"
    "科斯塔斯把灯芯挑高，铜镜在案上反出一点光。"
    nestor "还有两页，看完就睡。"
    $ fv_focus("syros", "neutral")
    syros "看完不一定能睡。"
    $ fv_focus("nestor", "neutral")
    nestor "那也得躺下。"
    "科斯塔斯把剩下的两页从怀里抽出来，先在案上抹平折角。"
    "他翻页的时候手指停在页脚，那里有他自己的墨点。"
    $ fv_focus("syros", "neutral")
    syros "这页是箭册的存目，我核过，数目对得上。"
    $ fv_focus("nestor", "neutral")
    nestor "对得上就翻下一页。"
    $ fv_focus("syros", "neutral")
    syros "对得上，是跟账对得上。"
    "他把那页推到灯下，指腹压着一行小字。"
    syros "围城第九十天，仓里还有粗麦四百一十石。"
    $ fv_focus("nestor", "neutral")
    nestor "然后呢。"
    $ fv_focus("syros", "neutral")
    syros "账上写四百一十，实际我点过，是三百六。"
    $ fv_focus("nestor", "neutral")
    nestor "差的五十石去了哪。"
    $ fv_focus("syros", "neutral")
    syros "这页没写。"
    "尼科斯把最后一口饼咽下去，拍了拍手上的渣。"
    $ fv_focus("nestor", "neutral")
    nestor "下一页写了没。"
    "科斯塔斯没答，先把最后一页翻过来，正面朝下扣在案上。"
    "他的手压着纸背，压了很久，纸角从指缝里露出来。"
    nestor "科斯塔斯。"
    $ fv_focus("syros", "neutral")
    syros "……"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯，你手在抖。"
    nestor "算过什么。"
    $ fv_focus("syros", "neutral")
    syros "差的那五十石，领出去的签押，盖的是外人的印。"
    $ fv_focus("nestor", "serious")
    "尼科斯站起来，椅子腿在地上刮出一声。"
    $ fv_focus("nestor", "neutral")
    nestor "他什么时候。"
    $ fv_focus("syros", "neutral")
    syros "账期是第九十天，签押日子在第九十一天。"
    $ fv_focus("nestor", "neutral")
    nestor "账期在前，签押在后。"
    "尼科斯绕到案这一侧，没碰纸，先看科斯塔斯的手。"
    nestor "先松手。"
    "科斯塔斯松开，纸背上有几个汗指印。"
    "尼科斯把纸翻过来，凑到灯下。"
    "他认字慢，一行一行用指尖点着走。"
    nestor "这行，仓付，五十石。"
    $ fv_focus("syros", "neutral")
    syros "仓付这一栏，走的是明账。"
    $ fv_focus("nestor", "neutral")
    nestor "走明账，还倒填日子。"
    $ fv_focus("syros", "neutral")
    syros "倒填，是想让这笔先于账期落档。"
    $ fv_focus("nestor", "neutral")
    nestor "落档给谁看。"
    $ fv_focus("syros", "neutral")
    syros "给接簿的人看。"
    "屋里静了一下，灯芯爆出一点火星。"
    "科斯塔斯抿了下嘴，才接着出声。"
    syros "接簿的人是我。"
    $ fv_focus("nestor", "serious")
    "尼科斯耳朵背下去，又立起来。"
    $ fv_focus("nestor", "neutral")
    nestor "他想把缺粮记在你手上。"
    $ fv_focus("syros", "neutral")
    syros "我想过这个说法。"
    $ fv_focus("nestor", "neutral")
    nestor "还有别的说法没。"
    $ fv_focus("syros", "neutral")
    syros "有。"
    "科斯塔斯把两页纸摞齐，契约匣从膝上抱到胸前。"
    syros "另一种是，他提前知道仓要被点。"
    $ fv_focus("nestor", "neutral")
    nestor "谁点。"
    $ fv_focus("syros", "neutral")
    syros "不知道。"
    $ fv_focus("nestor", "neutral")
    nestor "城里还是城外。"
    $ fv_focus("syros", "neutral")
    syros "查不出这一层，两页纸说话不算数。"
    "尼科斯把干饼袋子卷起来，塞回背包，背包袱往肩上正了正。"
    $ fv_focus("nestor", "neutral")
    nestor "那就天亮去查。"
    $ fv_focus("syros", "neutral")
    syros "查哪里。"
    $ fv_focus("nestor", "neutral")
    nestor "签押要有存根。"
    $ fv_focus("syros", "neutral")
    syros "存根在故纸房。"
    $ fv_focus("nestor", "neutral")
    nestor "故纸房几点有人。"
    $ fv_focus("syros", "neutral")
    syros "辰时开门，管钥匙的是个老吏。"
    $ fv_focus("nestor", "neutral")
    nestor "老吏好说话没。"
    $ fv_focus("syros", "neutral")
    syros "看给他算不算得清。"
    "尼科斯哼了一声，坐回椅子，把椅子往案边拖近半尺。"
    $ fv_focus("nestor", "neutral")
    nestor "那就辰时。现在你把纸收好，匣子抱这么紧，纸会皱。"
    "科斯塔斯低头看了一眼，把匣子松开半指，又抱回原样。"
    $ fv_focus("syros", "neutral")
    syros "松了我会再抱紧。"
    "科斯塔斯把两页纸对折，塞进匣内夹层，扣上铜扣。"
    "他呵了一口气，抹了抹匣面的铜扣，再看，扣面上映出他自己半张脸。"
    syros "眼下的纹，比昨天深。"
    $ fv_focus("nestor", "neutral")
    nestor "我没看你的纹。"
    $ fv_focus("syros", "neutral")
    syros "那你看什么。"
    $ fv_focus("nestor", "neutral")
    nestor "看你扣扣子，扣反了。"
    "科斯塔斯低头，把铜扣拨正，重新扣上。"
    "灯油快见底，火苗贴着灯碗趴下去。"
    "尼科斯伸手把灯吹灭。"
    nestor "省点油。天亮前不点。"
    $ fv_focus("syros", "neutral")
    syros "黑着说话，可以。"
    $ fv_focus("nestor", "neutral")
    nestor "黑着睡觉，也可以。"
    "黑暗里传来甲带卸扣的响，先卸的是左肩。"
    "胸甲落在地上，一声闷响。"
    "科斯塔斯抱着匣子往墙角挪了挪，背靠墙坐下。"
    $ fv_focus("syros", "neutral")
    syros "你睡门边。"
    $ fv_focus("nestor", "neutral")
    nestor "门闩落了，睡哪边都一样。"
    $ fv_focus("syros", "neutral")
    syros "不一样。"
    $ fv_focus("nestor", "neutral")
    nestor "哪不一样。"
    $ fv_focus("syros", "neutral")
    syros "门边起身快。"
    "尼科斯没接话，摸到狗牌捏了一下，又放回围巾底下。"
    "黑里只剩两个人的呼吸，一深一浅。"
    "过了一阵，浅的那个先开口。"
    syros "要是存根上的名字不是我。"
    $ fv_focus("nestor", "neutral")
    nestor "是什么都行，先睡觉。"
    "墙角那边安静下来，匣子铜扣轻轻磕了一下木案。"
    "窗外天色从黑转成灰，长街上传来第一声门轴响。"
    jump vn5_ch19

# ---------- Ch19 ----------
label vn5_ch19:
    $ fv_bgm("memory")
    scene bg vn5_013
    # CG: cg_vn5_ch19_01
    $ fv_focus("syros", "neutral")
    "院里的石桌摆了一盏油灯，灯芯剪过，火苗只有指节高。"
    call vn5_cg_mount_cg19  # CG 挂载: cg19
    "腊月廿八的夜，霜落在石桌沿上，灯影把霜照出一层白壳。"
    "科斯塔斯站在桌边，左手抱着契约匣，右手按着袖底那册私账。"
    "私册末页那行字他上午又读过一遍，人：一个，前面的空格还是空的。"
    "檐口垂下来的冰凌有一指长，灯焰晃一下，冰尖就亮一下。"
    "他把呵出的气搓进掌心，先搓手，再摸匣面上的七道环。"
    "铜面发乌，环纹里嵌着经年的灰，指痕那一块比别处亮。"
    "院墙外有条犬在远处叫了两声，叫完就断了，霜夜里声音走得远。"
    "他从院门往灶屋走，没走几步，耳朵先接住霜粒落地的细响。"
    "这个时辰不该有客，客人也不会从正门进来还带着墨味。"
    $ fv_focus("milos", "neutral")
    "米海尔把契约副本摊在石桌上，放大镜先对准末行的小字。"
    "他走路没声音，霜地上没留下半个爪印，到了桌边尾巴才从袍角下抽出来。"
    milos "第十九行写着，回还之后，债主可取一物为偿。"
    "他的爪尖按住末行，没有挪开。"
    $ fv_focus("milos", "serious")
    milos "小字也誊了。誊得齐，墨色一致。"
    "灯焰在他镜片上映出两点白，他把镜片偏了偏，避开火光。"
    "墨笔搁在他指边，笔尖朝北，是文书行里留待续写的摆法。"
    "科斯塔斯朝那支笔看了一眼，笔杆是契约馆的制式，狼毫换了三次。"
    "换过三次毫的笔还留在指边，这支笔验过的契比人多。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯立在院门里侧，黑鳞肩背接住灯火的边，长尾拖在霜地上。"
    "他先朝空气里闻了一下，才开口。"
    pyros "墨是新磨的，皮是旧的。科斯塔斯，这院子里的味道，比账诚实。"
    "长尾在霜面上拖出一道浅痕，痕的尽头停在门槛内侧，没再往前。"
    $ fv_focus("syros", "neutral")
    syros "灶膛冷了半个月，屋里的味道只有灰。"
    "他答完，把私册往袖底又压了半寸，袖口朝下。"
    $ fv_focus("pyros", "serious")
    pyros "灰底下还压着一样东西。铜的，带指痕。"
    "科斯塔斯把契约匣往胸前收了收，锁扣缺铆钉的那一侧贴住小臂。"
    $ fv_focus("syros", "serious")
    syros "契上写的是债，不是匣。"
    "灯焰矮了一下，霜壳在桌沿上裂出一道细纹，声音很细。"
    $ fv_focus("nestor", "neutral")
    "尼科斯从正屋门口走过来，旧胸甲的肩缝随着步子响。"
    "蓝围巾围着颈子，褪色的那一段朝着火光，起球的位置磨得最旧。"
    "他在石桌和龙之间站定，重心压在前脚掌。"
    "他抽了一下鼻子，朝龙的方向闻了闻，耳朵背过去半圈，又转回来。"
    $ fv_focus("pyros", "confident")
    pyros "尼科斯，你的甲还系着，是打算在院里过夜。"
    $ fv_focus("nestor", "neutral")
    nestor "站着不冷。"
    "米海尔的放大镜从末行挪到第三行，停了一停。"
    $ fv_focus("milos", "neutral")
    milos "第十九行的取偿，以立契人首肯为限。这一行，副本和契皮一致。"
    "他爪尖在第三行下面点了两个点，点完把镜片举高半寸。"
    milos "一致，是指字一致。印的深浅，我另算。"
    $ fv_focus("pyros", "neutral")
    pyros "立契人首肯。"
    "竖瞳从副本上抬起来，转向石桌另一侧。"
    pyros "那么，算吏，你肯么。"
    "科斯塔斯抿了下嘴，才出声。"
    $ fv_focus("syros", "confident")
    syros "我算过。这债结不清，也销不了账。"
    $ fv_focus("syros", "neutral")
    syros "首肯，我给不了。"
    "龙停了两息，鼻端朝副本凑近，闻了一下。"
    "翼膜收在背后，暗红的那一面贴着鳞，灯光照不进去。"
    $ fv_focus("pyros", "neutral")
    pyros "墨是新的，指印是旧的。这契跟没腌透的肉一样。"
    $ fv_focus("milos", "neutral")
    milos "副本在此。第十九行誊录一致，我核过三遍。"
    "米海尔把副本往石桌中间推了半寸，推到灯光正底下。"
    "纸面在灯下泛出毛边，边角有被水汽洇过又干掉的波纹。"
    "科斯塔斯的视线跟着那道波纹走，走到末行才停。"
    "波纹起头的那一角，纸色比别处深半分，纸面有指头反复捻出的毛痕。"
    "尼科斯伸手，把副本拿了起来。"
    "他拿纸只用两根指头，捏住上沿，甲尖没碰到字。"
    $ fv_focus("nestor", "serious")
    nestor "龙要挑一物。"
    $ fv_focus("nestor", "confident")
    nestor "我把这个撕了，就没有第二份可挑的凭据。"
    $ fv_focus("pyros", "neutral")
    pyros "尼科斯，撕契是要付代价的。"
    $ fv_focus("nestor", "neutral")
    nestor "代价我来付。"
    "科斯塔斯的爪在匣面上收紧，七道环硌进掌垫，他没松。"
    "他想说算一算，话到嗓子眼变成了一个短音，又咽回去。"
    "尼科斯两只手捏住副本两端，立着耳，没有再看任何人。"
    "纸面绷紧，先裂开一道缝，然后整页从中断开。"
    "裂声在霜夜里很短，短得檐口的冰尖跟着颤了一下。"
    "半页落在石桌上，半页还捏在他手里。"
    "霜地上落了两点纸屑，灯影照着，谁也没去扫。"
    "科斯塔斯伸手把落在桌沿的碎纸一张张接住，指尖压平，纸上的金纹顺着碎边汇向池心。"
    "米海尔捧着墨池，守在石桌一侧，镜片面朝撕口。"
    "米海尔俯身，把石桌上的残片一片一片拾起来，袖进墨囊。"
    "他拾的时候按顺序摆，撕口对着撕口，拼回原来的整页形状。"
    $ fv_focus("milos", "neutral")
    milos "撕口我记下了。尼科斯，你撕的是誊本，不是契皮。"
    $ fv_focus("nestor", "neutral")
    nestor "誊本也少了一份。"
    "龙的竖瞳缩成一线，随即又缓开，只动了动眼角。"
    "长尾的梢在霜面上停了半息，又落回去，压住两点纸屑中的一个。"
    $ fv_focus("pyros", "neutral")
    pyros "好。那我从契皮上挑。"
    "科斯塔斯的呼吸快了，契约匣抱得更紧。"
    $ fv_focus("syros", "neutral")
    syros "契皮在匣里。匣在我怀里。"
    $ fv_focus("pyros", "neutral")
    pyros "我知道。"
    $ fv_focus("pyros", "serious")
    $ fv_focus("milos", "neutral")
    $ fv_focus("nestor", "serious")
    "龙的爪从袍袖里探出来，指节抵在石桌面上，敲了两下。"
    "霜壳在指节底下碎了，碎渣嵌进石纹里，灯影照着发亮。"
    $ fv_focus("pyros", "neutral")
    pyros "撕誊本不算清。撕契皮才算。尼科斯，你敢不敢把匣子从他怀里拿走。"
    "尼科斯的耳塌了半边，又立回来。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯，科斯塔斯在。我不动手。"
    "米海尔把墨囊口收紧，镜片朝桌上那半页纸偏了偏。"
    $ fv_focus("milos", "neutral")
    milos "第十七行写着，毁契需两造同署。龙，单方撕，不算毁。"
    $ fv_focus("pyros", "neutral")
    pyros "那就凑齐两造。"
    "契约匣往怀里又收了收，尾巴贴住腿。"
    "尾尖的白毛扫过袍角，霜气顺着袍摆爬上来，膝弯发凉。"
    $ fv_focus("syros", "neutral")
    syros "匣上的封是圣王印。谁碰，谁欠印债。我算过。"
    "龙的鼻端先朝匣子方向动了动，闻了一下空气。"
    $ fv_focus("pyros", "neutral")
    pyros "封皮底下有火漆味，混着仓里的潮气。科斯塔斯，你开过匣。"
    "科斯塔斯抿了下嘴，才开口。"
    $ fv_focus("syros", "neutral")
    syros "封没破。我隔着封数的页数。"
    $ fv_focus("pyros", "neutral")
    pyros "隔着封数页数。这一手，城里只有仓房的老吏会。"
    "灯焰又矮了半分，油面贴着灯碗的底，映出一圈黑边。"
    "尼科斯往前半步，站到匣子和龙中间，肩背横过来。"
    "胸甲的铁片在火光里泛旧，左肩的搭扣比右边多磨掉一道棱。"
    $ fv_focus("nestor", "neutral")
    nestor "龙。要撕，先从我身上过。"
    "龙的眼睛在两人之间移了一个来回，竖瞳又缩成一线。"
    $ fv_focus("pyros", "neutral")
    pyros "好。我不撕。我自己作废。"
    "龙的爪探进袍袖，抽出另一卷契皮，摊在石桌上，正是他自己的存底。"
    "契皮在灯下摊平，边角翘着，皮面上有旧折过的十字印。"
    $ fv_focus("milos", "neutral")
    milos "慢。我先读小字。"
    "米海尔的爪尖按住契皮末行，放大镜挪到第七行。"
    milos "第七行写着，债主作废须偿三倍。龙，你确定。"
    $ fv_focus("pyros", "neutral")
    pyros "我确定。"
    "龙的爪尖压住契皮上角，一撕。"
    "契皮从中断开，裂声闷，皮屑落进石桌缝里。"
    "撕到一半皮面回弹，爪尖补了一道力，第二声比第一声短。"
    "尼科斯看着那两片契皮，耳完全立直，尾巴没有动。"
    $ fv_focus("nestor", "neutral")
    nestor "龙。三倍的账，你认。"
    $ fv_focus("pyros", "neutral")
    pyros "我认。他认不认，另说。"
    "科斯塔斯抱匣的手指收紧，指节泛白，声音压着。"
    $ fv_focus("syros", "neutral")
    syros "作废了。作废了就销账。我算过。"
    "龙的竖瞳缓开，视线落到科斯塔斯脸上，停了三息。"
    "金眼里映着灯焰，焰尖在里面不动，跟外面的火对不上。"
    $ fv_focus("pyros", "neutral")
    pyros "销不了。誊本被尼科斯撕了一份，契皮被我撕了一份。原件还剩几份，科斯塔斯，你自己数过没有。"
    "科斯塔斯的呼吸快起来，句子更短。"
    $ fv_focus("syros", "neutral")
    syros "我算过。剩两份。都在。"
    $ fv_focus("pyros", "neutral")
    pyros "拿出来看看。"
    $ fv_focus("syros", "neutral")
    syros "封没破，我不开。"
    $ fv_focus("pyros", "neutral")
    pyros "封没破。那两份就都在封底下睡觉，睡到几时，我说了不算，你的手说了算。"
    "灶那边的正屋没有动静，门缝里透出的黑比院子还沉。"
    "龙的爪抬起来，落在科斯塔斯抱匣的手背上，没用力，只是搭着。"
    "鳞面是凉的，凉里带一点热铁味，压着腕骨。"
    "科斯塔斯僵在原地，耳朵贴到头皮。"
    "尼科斯一步跨过去，抓住龙的腕子，掌垫抵住鳞面。"
    $ fv_focus("nestor", "neutral")
    nestor "龙。手拿开。"
    "龙的爪没松，反过来一合，五指扣进尼科斯胸口的旧伤处，正是三指宽那道。"
    "尼科斯膝盖一软，撑住石桌才没跪下去，牙关咬紧，没出声。"
    "旧甲磨圆的那道痕在爪下裂开，血从甲缝里渗出来，滴在霜地上。"
    "霜面洇开一小片深色，灯影照着，一息一个点。"
    "第三滴落下去的时候，第一滴已经冻住，冻成一小片暗壳。"
    "龙的爪停在那里，只压了一下，收回去，拢进袍袖。"
    $ fv_focus("pyros", "neutral")
    pyros "上回这一处，是箭。这回，是提醒。尼科斯，别再挡我数数。"
    "尼科斯喘了两口气，直起身，手还按在胸口，指缝里全是血。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯，科斯塔斯没事。就行。"
    "他答完，先把按胸口的手往围巾底下塞，塞到血不再往外走。"
    "米海尔蹲下去，爪尖顺着甲缝往下摸，摸到渗血的口子停住。"
    "他的爪尖沾了血，血在爪垫的纹里干了半边，他没擦。"
    $ fv_focus("milos", "sad")
    milos "口子在旧伤正中间。旧裂没长死，这一下撕开了。尼科斯，别直腰。"
    "尼科斯没听，站直了，把血手往围巾上按了一下。"
    "蓝围巾起球的那一片，颜色沉下去一块。"
    "沉下去的那一块贴着旧伤的位置，压出一道浅痕。"
    "米海尔始终没再看两人，放大镜停在那两片契皮的撕口上。"
    "他把契皮举进灯焰里，眯眼看撕口的夹层。"
    "焰光贴着皮面走，皮边透出一层薄亮的影子，比皮本体薄一半。"
    $ fv_focus("milos", "neutral")
    milos "撕口不是一层。夹层里贴着第二层薄纸。"
    "龙的耳后一片鳞动了一下。"
    $ fv_focus("pyros", "neutral")
    pyros "书记官，看东西可以，说出口就不对了。"
    $ fv_focus("milos", "neutral")
    milos "第七行写着，契面所见为全部。夹层，不算契面。"
    "米海尔的爪尖探进撕口，沿着第二层薄纸的边缘慢慢揭。"
    "薄纸裂开一角，残片落进他的爪心。"
    "残片边缘的金纹顺着撕口汇向池心，细得是一根没断的线。"
    "他把残片对着灯焰照了一下，随即袖进墨囊，囊口收死。"
    "囊口的绳结打了两道，第二道压着第一道，是他归档的打法。"
    "尼科斯看着他的袖口，耳朵转了半圈。"
    $ fv_focus("nestor", "neutral")
    nestor "书记官。你拿了什么。"
    $ fv_focus("milos", "neutral")
    milos "一角小字。先读小字。"
    $ fv_focus("pyros", "neutral")
    pyros "读出来。"
    $ fv_focus("milos", "neutral")
    milos "没读全。残片上的墨，遇火会褪。我得阴干。"
    "龙的竖瞳缩成一线，笑没露齿，只动了眼角。"
    $ fv_focus("pyros", "neutral")
    pyros "书记官的手，比我想的快。"
    "米海尔把放大镜收进袍内，爪尖在石桌面上按了一下，按住一片没扫走的皮屑。"
    $ fv_focus("milos", "neutral")
    milos "撕口我记下了。皮屑我也留了。契皮作废的账，我另起一册。"
    "科斯塔斯盯着墨囊，句子短得几乎断。"
    $ fv_focus("syros", "neutral")
    syros "小字。写着什么。"
    $ fv_focus("milos", "neutral")
    milos "阴干之前，我不猜。"
    $ fv_focus("pyros", "neutral")
    pyros "那就别干等着。我等墨干，等得起。"
    "龙说完，尾巴从石桌脚边收回去，绕到门槛外，霜面上又添一道痕。"
    "尼科斯的手从胸口挪开，血在掌纹里干了一半。"
    $ fv_focus("nestor", "neutral")
    nestor "我守着科斯塔斯。墨干之前，谁也不开匣。"
    "龙的尾巴在霜地上拖了半寸，停在石桌脚边。"
    $ fv_focus("pyros", "neutral")
    pyros "好。守吧。数数的时候，我最不喜欢有人挡。"
    "灯油见了底，科斯塔斯把油壶挪近半寸，没添。"
    "添了油就得再守一个灯芯的时辰，他今晚守不了那么久。"
    $ fv_focus("pyros", "neutral")
    $ fv_focus("syros", "serious")
    "正屋里只点了灶膛口一撮火，火光照见半张桌和墙上挂的旧钥匙。"
    "旧钥匙挂了三把，最大的那把缠着布条，布条的颜色和灶灰一个色。"
    "科斯塔斯把契约匣放在桌上，又抱回怀里，换了个位置。"
    "他从袖底抽出白庭那纸赦免状，垫在桌角的账册底下，签名栏还空着。"
    "赦免状的纸比账册白，白得在灯下扎眼，边角压出了卷。"
    "他又摸出私册，翻开末页，火光把那行字照出来。"
    "动机：□。人：一个。方格还空着，墨点是旧年的。"
    "他看了两息，把私册合上，塞回袖底，塞得比来时深。"
    $ fv_focus("pyros", "neutral")
    pyros "血腥气没有，墨臭气倒是很足。科斯塔斯，你这三代账，第几行是借的。"
    $ fv_focus("syros", "neutral")
    syros "行里的账，我接手前就结清了。第几行，我算过。"
    "龙在桌对面站定，黑鳞沾了屋里的暖气，热铁味淡下去。"
    "长尾绕过桌腿，尾梢搭在地板缝上，压住一线霜水。"
    $ fv_focus("nestor", "serious")
    "尼科斯倚在门框上，按胸口的那只手没放下，血把旧胸甲的扣眼浸暗了。"
    "门框上有一道旧刻痕，齐他肩高，是他头一回归队那夜刻的记号。"
    $ fv_focus("nestor", "neutral")
    nestor "墨没干。说好谁也不开匣。"
    $ fv_focus("pyros", "neutral")
    pyros "我说等，没说不碰。"
    "爪从袍袖里探出来，搭上匣盖一角，指腹压着缺铆钉的锁扣，往下压。"
    "锁扣错开半分角度，扣鼻咬不住，爪尖顺着那半分滑了一下。"
    $ fv_focus("syros", "serious")
    "科斯塔斯的手先抢上去，扣住匣盖另一边，指节泛白。"
    $ fv_focus("syros", "neutral")
    syros "锁着。钥匙在别处。"
    $ fv_focus("pyros", "neutral")
    pyros "别处。这屋里挂了三把钥匙，没有一把开铜匣。钥匙在城仓，对不对。"
    "灶火塌了一下，一颗炭裂开，火星落进灰里，红了一下就没了。"
    $ fv_focus("milos", "neutral")
    "米海尔的爪尖停在账册末行，镜片后面眯成一线。"
    milos "第七行写着，验讫方可启封。龙，先读小字。"
    $ fv_focus("pyros", "neutral")
    "竖瞳缩成一线，尾梢从桌脚边抬起来，扫过半圈。"
    pyros "验讫。米海尔，你来验。验不过，匣子留给我。"
    "米海尔把墨笔搁在指边，放大镜先对准第七行的小字。"
    $ fv_focus("milos", "neutral")
    milos "墨色新，印泥旧。第七行的印，压在改笔上。"
    $ fv_focus("syros", "serious")
    "科斯塔斯抿了下嘴，声音压得很低。"
    $ fv_focus("syros", "neutral")
    syros "改笔是我改的。数目错了九贯，我按行规补录，页脚有墨点。"
    "龙的爪指停在锁扣上，鼻端凑近匣缝，闻了一下。"
    $ fv_focus("pyros", "neutral")
    pyros "九贯。科斯塔斯，你替谁补的这条。"
    $ fv_focus("syros", "neutral")
    syros "替行里。账上少九贯，接不上。"
    $ fv_focus("pyros", "neutral")
    pyros "接不上。行里的账接得上，接不上的，是你欠饷那本。"
    "科斯塔斯的手在袖口上停了半息，指头把袖边捻了一下，又放开。"
    $ fv_focus("nestor", "serious")
    "尼科斯的手按上桌面，胸甲肩缝里响了一声。"
    $ fv_focus("nestor", "neutral")
    nestor "数目接上了，就别动匣子。"
    "爪没有停。锁扣裂开的脆响很短，匣盖掀起一角。"
    "缝里透出一线气味，火漆混着旧皮，还有一股仓房的潮。"
    $ fv_focus("syros", "serious")
    "科斯塔斯整个人扑上去，用胸口压住匣盖。"
    "匣盖的棱硌进他的肋，他没挪，把匣抱回胸口，抱得比哪一回都紧。"
    $ fv_focus("pyros", "neutral")
    "龙的尾梢从侧面横扫过来，快得没有声音。"
    $ fv_focus("nestor", "serious")
    "尼科斯侧身挡在中间，左臂抬起，胸甲替科斯塔斯接了这一记。"
    "铁片凹进去的声音，和肋骨的声音，隔了半息才分出来。"
    "尼科斯撞在桌沿上，垫在账册底下的赦免状滑出半页，签名栏朝天。"
    $ fv_focus("nestor", "serious")
    "他撑了一下桌面，没撑起来，耳朵塌着，尾巴在地上拖了一下。"
    "地板上留下一道血痕，从桌腿到门框，半尺长，起头深，收尾浅。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯。匣子。压住。"
    $ fv_focus("syros", "serious")
    "科斯塔斯还压在匣盖上，嘴张了张，没能叫出那个名字。"
    "那两个字在舌根上滚了一圈，出来的只有一个气音。"
    "颈侧的反噬纹在灯影里发暗，比上回看又深了一层。"
    "他退开半步，改用手背压眼角，压了两息才放下。"
    $ fv_focus("milos", "neutral")
    "米海尔蹲下去，爪尖按住尼科斯左肩甲，顺着甲缝往下摸。"
    milos "左边，第三根。断了，没穿出来。尼科斯，别直起身。"
    $ fv_focus("pyros", "neutral")
    "龙把掀起的匣盖按回去，爪收进袍袖，尾巴拖回桌脚边。"
    pyros "他自己撞上来的。米海尔，接着验。验完了，才轮得到他躺。"
    $ fv_focus("nestor", "serious")
    "尼科斯摸出胸前的狗牌，攥在掌心里，喘一口，开口。"
    "牌面在掌心里硌出一圈印，他攥了两息才松开半分。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯，你数。数到墨干。"
    $ fv_focus("syros", "serious")
    "科斯塔斯把匣子拖回怀里，腾出一只手按在账册上。"
    $ fv_focus("syros", "neutral")
    syros "我算。一。"
    $ fv_focus("pyros", "neutral")
    "龙俯下身，鼻端停在尼科斯胸口渗血的口子上方，闻了一下空气。"
    "血气混着旧甲的铁锈味，龙闻完，鼻端偏开半寸。"
    pyros "三指宽，旧的。这一爪落得准。尼科斯，你这条命，抵得过几贯。"
    "金眼的竖瞳对着他看了很久，没有等他答。"
    "灶膛的火矮下去半截，桌角那半页赦免状还翘着。"
    $ fv_focus("milos", "neutral")
    "米海尔把放大镜举到账册上方，爪尖按住末行的墨点。"
    milos "墨干之前，这一页不算数。先读小字。"
    $ fv_focus("syros", "serious")
    "科斯塔斯的手指停在账册上，没抬。"
    $ fv_focus("syros", "neutral")
    syros "二。三。"
    $ fv_focus("nestor", "serious")
    "尼科斯的耳朵塌下去一点，狗牌又回到胸甲底下。"
    "他把左手先卸了护肩，甲片落进桌角，声音很闷。"
    "卸左肩的顺序没变，先解搭扣，再卸甲片，甲片立着靠墙。"
    $ fv_focus("nestor", "neutral")
    nestor "我站门口。有人进来，我先挡。"
    $ fv_focus("pyros", "neutral")
    "龙直起身，尾巴在地上拖出半圈，爪子收进袍袖。"
    pyros "尼科斯，你卸甲的样子，是要在这张桌前住到账清。"
    $ fv_focus("nestor", "neutral")
    nestor "住到账清。"
    $ fv_focus("syros", "serious")
    "科斯塔斯抬了一下眼，又低下去。"
    $ fv_focus("syros", "neutral")
    syros "四。五。"
    "米海尔的爪尖从末行挪开半寸，又按回去。"
    $ fv_focus("milos", "neutral")
    milos "第三行的折抵写法不对，翻私册的人会先挑这里。"
    $ fv_focus("syros", "neutral")
    syros "我知道。我算过，那一行留给他们挑。"
    $ fv_focus("milos", "neutral")
    "米海尔的眼睛眯成一条线，放大镜对着那行小字停了很久。"
    milos "留给他们挑。那行写着折抵，你没写折给谁。"
    $ fv_focus("syros", "neutral")
    syros "折给全城。他们读了会自己填。"
    $ fv_focus("pyros", "neutral")
    "龙从袍袖里抽出一只爪，指节在桌面上敲了两下。"
    pyros "填完之后呢。填完之后，他们合上册子，把册子和册子上的东西一起交还给谁。"
    "科斯塔斯的喉咙动了一下，笑声先出来，很短，压在嗓子眼里。"
    $ fv_focus("syros", "neutral")
    syros "还给我。我收。我收完就销。"
    $ fv_focus("nestor", "neutral")
    "尼科斯走回桌边，把卸下来的护肩扶正，没说话。"
    "他的尾巴动了一下，又停住。"
    nestor "科斯塔斯。数你的。别抬头。"
    $ fv_focus("syros", "neutral")
    syros "六。七。"
    $ fv_focus("pyros", "neutral")
    "龙偏过头，先闻了一下空气，才开口。"
    pyros "后门那边有汗味。两个人，站了一刻钟，没进来。"
    "尼科斯的耳朵立起来，重心压到前脚掌。"
    $ fv_focus("nestor", "neutral")
    nestor "我去。"
    $ fv_focus("pyros", "neutral")
    pyros "坐着。他们不敢进来，你就别去请。"
    $ fv_focus("syros", "serious")
    "科斯塔斯的手停在账册上，指节发白。"
    $ fv_focus("syros", "neutral")
    syros "八。九。十。"
    "他数完，把笔搁下，墨点按在页脚，按得很实。"
    "米海尔凑过去，放大镜对着墨点。"
    $ fv_focus("milos", "neutral")
    milos "墨没干透。你按早了。"
    $ fv_focus("syros", "neutral")
    syros "我早。我不等了。"
    $ fv_focus("pyros", "neutral")
    "龙低头，鼻端停在科斯塔斯的反噬纹上方，闻了一下，退开。"
    pyros "纹路又深了半指。这一笔利息，账上没记。"
    "科斯塔斯把匣子抱紧，下颌压在匣盖上。"
    $ fv_focus("syros", "neutral")
    syros "记在我头上。别的账都清了，就这笔不清。"
    $ fv_focus("nestor", "neutral")
    "尼科斯看了一眼龙，又看了一眼科斯塔斯。"
    "他把狗牌从胸甲底下摸出来，攥在掌心，这次没松开。"
    nestor "龙。我问你一件事。你答。"
    $ fv_focus("pyros", "neutral")
    pyros "问。"
    $ fv_focus("nestor", "neutral")
    nestor "城里的告示墙上，贴的是召厄者的罪状。念罪状的人念完，满街的人退三步走。"
    "龙的竖瞳对着他，没有缩，也没有动。"
    nestor "你救了这座城。他们退三步走。我以前也退过。"
    "灶膛的火苗晃了一下，又稳住。"
    "灰堆里最后一颗炭烧到中段，红心朝下塌。"
    $ fv_focus("pyros", "neutral")
    pyros "尼科斯，你这张牌，磨得只剩一层了。"
    $ fv_focus("nestor", "neutral")
    nestor "我攥了九年。磨没磨完，我自己的事。"
    $ fv_focus("milos", "neutral")
    "米海尔把放大镜搁下，墨笔拢到指边，没插话。"
    "他的尾巴从袍角底下抽出来，又压回袍角下面。"
    $ fv_focus("nestor", "neutral")
    nestor "白庭发过一张赦免状。签名栏空着，发状的人说，填名要等圣王亲笔。"
    nestor "救城的功，抵不过一栏没签的名。"
    "龙的尾巴在地上停住，爪子从袍袖里抽出来，停在桌沿上。"
    $ fv_focus("pyros", "neutral")
    pyros "这笔账，你算到教会上头去了。"
    $ fv_focus("nestor", "neutral")
    nestor "我没算。我就是记着。"
    "尼科斯把狗牌翻过来，背面朝上，拇指压着那行歪刻的字。"
    "刻痕歪而涩，拇指蹭过去，能摸出每一笔的深浅。"
    nestor "龙。你不能用一个怪物救一群把你当怪物的人。"
    "灶膛的火矮到只剩炭心，屋里暗下去一半。"
    "龙的爪尖在桌沿上敲了一下，两下，停住。"
    $ fv_focus("pyros", "neutral")
    pyros "尼科斯，你这句话的账，我记下了。"
    pyros "撕我的契，先问我的爪。"
    "他俯身，鼻端凑近桌上那盏油灯，慢慢闻过去。"
    pyros "灯油掺了水。这家主人的诚实，压得过了秤。"
    $ fv_focus("milos", "neutral")
    "米海尔把契皮残片从墨囊边上抽出来一角，举进灯焰。"
    milos "第十九行写着，召成之日，债以命抵。字口没磨过。"
    "他把放大镜对准残片边缘的小字，爪尖按住纸边不放。"
    $ fv_focus("nestor", "neutral")
    nestor "龙。九年前那个阵，缺一味引子。"
    $ fv_focus("pyros", "neutral")
    pyros "缺的不是引子，尼科斯。缺的是签字的人。"
    "尼科斯的耳朵塌下去，手伸进胸甲内衬，摸出那块狗牌。"
    "牌面磨得发亮，他拇指压着边角，来回蹭了两下。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯，科斯塔斯他签了。"
    $ fv_focus("pyros", "neutral")
    pyros "我闻得到他。这城里只有一个人身上的反噬纹是活的。"
    $ fv_focus("milos", "neutral")
    milos "先读小字。第二十一行，续契需原签者亲按血印。"
    $ fv_focus("nestor", "neutral")
    nestor "续契的人呢。"
    $ fv_focus("pyros", "neutral")
    pyros "在这儿。呼吸很浅，浅得压不住纹。"
    "尼科斯把狗牌塞回内衬，右肩的搭扣也解开，胸甲立起来靠住桌腿。"
    $ fv_focus("nestor", "neutral")
    nestor "我守门。墨干之前，谁也不进。"
    $ fv_focus("pyros", "neutral")
    pyros "尼科斯，坐下。账没算完，人不能先动。"
    $ fv_focus("milos", "neutral")
    "米海尔翻到契皮背面，眼睛眯成一条线。"
    milos "背面有补笔。墨色新，三天以内。"
    "他把残片摊在灯焰底下，撕口对着撕口。"
    milos "这份契，被人撕过一次，又粘回去。"
    "龙的竖瞳缩了缩，尾梢在地上划了半圈。"
    $ fv_focus("pyros", "neutral")
    pyros "科斯塔斯。科斯塔斯想替我把这一页撕掉。"
    $ fv_focus("nestor", "neutral")
    nestor "他一个人撕不动。九年了，撕不动。"
    "楼梯口有木梯响了一声，又停住。"
    "三对耳朵同时转向那个方向，龙的转向最快。"
    $ fv_focus("pyros", "neutral")
    pyros "他在听。"
    "尼科斯站起身，没穿甲，只把蓝围巾往肩上正了正。"
    $ fv_focus("nestor", "neutral")
    nestor "龙。你上去，还是我上去。"
    $ fv_focus("pyros", "neutral")
    pyros "我上去。他欠我的是账，不是拳头。"
    "米海尔用爪尖把补笔那一段描了一遍，墨笔搁在指边。"
    $ fv_focus("milos", "neutral")
    milos "我留在这里。撕口对上了，我要看着火。"
    "龙赤足走过地板，鳞片刮过门槛，出门时霜地上一声也没响。"
    "尼科斯跟到门边，手扶住门框，停在那里。"
    "桌上那盏油灯烧到底，焰光矮下去。"
    "米海尔把撕口残片压进契皮，取出墨笔，在页脚补了一个墨点。"
    milos "先读小字。剩下的小字，我读给他听。"
    "院里传来一声翅膀压开夜气的响，霜粒从檐口落下来，砸在石桌上。"
    "尼科斯扶着门框没动，血从胸口的口子又渗出一道，顺甲缝流到腰带上。"
    "腰带扣在血里滑了一下，他按住，没让它落。"
    "米海尔铺开一张粗纸，蘸墨，按着摸到的口子一行一行写。"
    "写到第三行他停笔蘸墨，蘸了两回，第二回只蘸了笔尖。"
    "科斯塔斯站在灶边看着那张纸，纸上的行数一行一行往下长。"
    "他数行数，数到第五行，翅膀的响声第二次压下来。"
    if wire_auto:
        $ flag_ch19_A_扑上去以身挡 = True
    else:
        menu:
            "扑上去以身挡":
                $ flag_ch19_A_扑上去以身挡 = True
                jump vn5_ch19_a
            "喝止尼基塔斯，以记忆瓶换命":
                $ flag_ch19_B_喝止尼基塔斯 = True
                jump vn5_ch19_b
            "站着没动，看米海尔收走残片":
                $ flag_ch19_C_站着没动看米 = True
                jump vn5_ch19_c
    jump vn5_ch20

label vn5_ch19_a:
    # ROUND3 vn5_ch19_a
    $ flag_ch19_A_扑上去以身挡 = True
    "翅膀响声第二次压下来，科斯塔斯扑上去以身挡在米海尔和残片前面。"
    "他爪扣住桌沿，肩头硬接了一下风压，腰带扣在血里滑了一下又按住。"
    "桌边几人抬眼，目光落在他按住纸片的手上。"
    "残片仍留在案上，没被袖走，他退后时把半片撕口纸片按住。"
    "米海尔抬头看了他一眼，墨囊停在半空，没再往袖里收。"
    "风过去之后他喘了一口气，爪垫在桌沿磨出一道浅痕。"
    jump vn5_ch20
label vn5_ch19_b:
    $ flag_ch19_B_喝止尼基塔斯 = True
    jump vn5_ch20

label vn5_ch19_c:
    # ROUND3 vn5_ch19_c
    $ flag_ch19_C_站着没动看米 = True
    "科斯塔斯站着没动，看着米海尔把残片收走，没有上前挡。"
    "米海尔把半片撕口残片袖进墨囊，案面上不留纸片，只余一点墨痕。"
    "他自己把爪从桌沿挪开半寸，掌心还留着桌沿的木棱。"
    "翅膀压过的风压贴着火灶，他侧身让开，没出声。"
    "残片随墨囊离开案面，案角只剩放大镜压过的印子。"
    "席散之前，谁都没把桌边这一下说出口。"
    jump vn5_ch20
label vn5_ch20:
    $ fv_bgm("standoff", fade=0.6)
    scene bg vn5_016
    # ROUND3 next-vn5_ch20
    if flag_ch19_A_扑上去以身挡:
        "米海尔对他留了半分余地，墨囊没再往袖里收，残片暂留案上。"
    elif flag_ch19_C_站着没动看米:
        "残片已入米海尔墨囊，案面无纸，两人之间那一夜的情分没有留下。"
    # CG: cg_vn5_ch20_01
    $ fv_focus("pyros", "neutral")
    "腊月廿八夜，西墙的垛口结了一层露水，风从北面压过来，带着灰的味道。"
    call vn5_cg_mount_cg20  # CG 挂载: cg20
    "尼基塔斯立在垛口边，黑鳞覆着肩背，鳞缝里那道疫纹比昨天更暗，暗得发青，还没有裂开。"
    "垛口阴影里立着一名披袍龙卫，不报名，只守在阶下，不凑近案前。"
    "他先闻空气。"
    "冷灰混热铁，是他自己的气味。气味底下压着一股别的东西，酸，潮，是捂了一冬没晒过的草料味。"
    $ fv_focus("syros", "serious")
    "科斯塔斯从马道上来，旧袍的下摆扫过砖面，契约匣抱在胸前。"
    "他腕上那枚契约环被袖口盖着，走近三步之内，环贴着腕骨发热。"
    $ fv_focus("syros", "neutral")
    syros "你上城头做什么。"
    $ fv_focus("pyros", "neutral")
    pyros "看我的城。"
    $ fv_focus("syros", "serious")
    syros "临终城不是我名下的账。"
    $ fv_focus("pyros", "serious")
    pyros "你签的契皮上写着，这座城归你救。"
    "科斯塔斯没接话。他把匣子抱得更紧，指腹压过匣面那七道相扣的环刻。"
    "翼影里站着灰猫，黑斗篷罩到爪尖，臂弯夹着簿册，捧一只空瓶。"
    "Asbolos不出声，站的位置正好在尼基塔斯翼膜垂下来的阴影里，看不出是守着谁。"
    "尼基塔斯收回目光，爪搭上垛口，掌垫压着湿砖，砖面的霜化了一小片。"
    "城下壕沟外一丈是敌营的篝火，火光隔着夜照上来，照不亮城墙根。"
    "那缕酸潮的气味又近了一分，从粮仓方向来。"
    "他数了数。粮仓在城东南，运粮道沿河铺到东门，今夜仓里堆着围城第十一年冬的最后一批冬麦。"
    "疫纹在鳞缝里烫了一下。"
    "不重，一根线那么细的烫，从左肩走到后颈。"
    $ fv_focus("syros", "serious")
    $ fv_focus("syros", "confident")
    syros "你的鳞。"
    $ fv_focus("pyros", "neutral")
    pyros "我的鳞归我管。"
    $ fv_focus("syros", "neutral")
    syros "我算过。腊月初五那夜你收了全城的疫气，白布逐条落下来，井册少了三口井。"
    syros "账没有平。那笔疫债记在谁的册上，如今要开了。"
    "尼基塔斯笑了一下，只动眼角，没露齿。"
    $ fv_focus("pyros", "neutral")
    pyros "科斯塔斯，你报账的调子，比城头更冷。"
    $ fv_focus("syros", "serious")
    "科斯塔斯把袖口往下拉了半寸，盖住契约环。环还在烫，隔着布料烫得出一道印。"
    $ fv_focus("syros", "neutral")
    syros "环烫了。"
    $ fv_focus("pyros", "neutral")
    pyros "环烫是它在记账。不碍事。"
    "不碍事这三个字出口，疫纹又烫了一线，这一线走得深，走到翼根。"
    "尼基塔斯垂下爪，爪尖收进袍袖。袍袖是黑金的，掩住爪，掩不住鳞缝里透出来的那点暗。"
    "Asbolos翻开簿册，爪尖在页脚点了一下，翻到下一页，又点了一下。"
    "簿上写什么，尼基塔斯不用看。瓶架三格，第一格满，第二格满，第三格空着。"
    "空瓶在他属下的臂弯里，瓶口用蜡封着，等的东西还没到。"
    "风换了向。"
    "这回那股酸潮味直冲上来，冲进鼻腔，尾音里带着铁锈的热。"
    "尼基塔斯的竖瞳收窄了一分。"
    "粮仓方向，城下的更鼓敲了三下，第三下拖了半拍，敲鼓的爪不稳。"
    $ fv_focus("syros", "neutral")
    syros "东门今晚换防了。粮车还在道上没卸完。"
    $ fv_focus("pyros", "neutral")
    pyros "卸到几车。"
    $ fv_focus("syros", "neutral")
    syros "十七。仓门关了一半。"
    $ fv_focus("pyros", "neutral")
    pyros "那还有半仓没关门。"
    "科斯塔斯抬眼看他。眼下那道反噬纹又深了一层，烛光照不出的暗里泛着青。"
    "尼基塔斯认得那道纹。第一层丢的是灶间莱奥斯的脸，汤味还记着。第二层丢的是疑犬藏牌。"
    "轮到第三层，丢的是召唤的动机。只留一句要救一个人，人名给不出。"
    "而第三层不归科斯塔斯。"
    "第三层落在他身上。龙记不住自己为什么被召。"
    "他把这条账在心里过了一遍，过完，疫纹的烫停在翼根，不动了。"
    pyros "离天亮还有两个时辰。"
    $ fv_focus("syros", "neutral")
    syros "你要做什么。"
    $ fv_focus("pyros", "neutral")
    pyros "等。"
    "科斯塔斯往他这边挪了半步，站进翼影的边缘，和Asbolos隔了一人宽。"
    $ fv_focus("syros", "neutral")
    syros "环在烫。一路都在烫。"
    $ fv_focus("pyros", "neutral")
    pyros "你腕骨细，环大半号，记账的时候自然觉得烫。"
    $ fv_focus("syros", "neutral")
    syros "尼基塔斯。"
    "科斯塔斯把名字咬得很平。"
    syros "初五那夜的账我翻过。你收疫气的时候没问价，收完就把鳞缝留给我看了一眼，看完就走了。"
    syros "今晚你先闻到的是疫气，不是风。"
    "尼基塔斯没答。"
    "他把爪从袍袖里抽出来，搭回垛口，掌垫贴砖，五指摊平。"
    "砖下的城在换防，脚步声从马道传上来，一批下去，一批上来，靴底砸砖的声音排得很密。"
    "酸潮的气味压过冷灰热铁，压到只剩一层底。"
    "竖瞳又收窄，收成比上一分更细的一道。"
    "Asbolos把空瓶换到另一只爪里，簿册压回臂弯，往翼影深处退了半步。"
    "退的位置，正好让翼膜张开时碰不到他。"
    $ fv_focus("syros", "serious")
    $ fv_focus("syros", "neutral")
    syros "瓶是空的。"
    $ fv_focus("pyros", "neutral")
    pyros "瓶空着等什么，不归你问。"
    $ fv_focus("syros", "neutral")
    syros "第三格。十二那天我上去看过，格位对着我站的方向，签栏空着。"
    syros "今晚你的猫抱着空瓶站在这儿。我算过，两件事接得上。"
    "尼基塔斯转过头。"
    "转头的动作慢，颈上的黑鳞一片压一片地响。"
    $ fv_focus("pyros", "neutral")
    pyros "你算过。"
    $ fv_focus("syros", "neutral")
    syros "我算过。"
    "疫纹在翼根烫出了第二条线。"
    "第二条线比第一条粗，往脊背走，走到一半停住，鳞缝边缘鼓起一粒极小的泡。"
    "尼基塔斯低头看自己的肩。"
    "看了一眼，再抬眼时，城下运粮道上一辆骡车翻了，麦袋滚进壕沟，火把围过去，火光里腾起一层麦壳的干香。"
    "干香底下，那股酸潮味涨起来，涨得比麦香高。"
    "他数麦袋。七袋滚落，第九袋卡在车辕上，第十袋没出来。"
    "数到第十袋，数别的念头断了。"
    $ fv_focus("pyros", "neutral")
    pyros "麦子洒了。"
    $ fv_focus("syros", "neutral")
    syros "洒了会有人捡。"
    $ fv_focus("pyros", "neutral")
    pyros "捡不干净。"
    "科斯塔斯的声音压着，压到只剩气音。"
    $ fv_focus("syros", "neutral")
    syros "环在烫。环烫的时候你要停下来。"
    $ fv_focus("pyros", "neutral")
    pyros "环记账，不传令。"
    $ fv_focus("syros", "neutral")
    syros "第四愿之后就没有愿了。环上每一条墨线我都看过，一共七道槽，现在浮出来三道。"
    syros "剩下的槽是空的。空槽里没有你的差事。"
    "尼基塔斯把这句听完。"
    "听完，竖瞳缩成一线。"
    "他抬起爪，按住左肩的鳞缝。"
    "掌垫贴上去，疫纹在鳞片底下跳了一下，跳得和城下更鼓的第三下一样拖了半拍。"
    "Asbolos从翼影里走出来两步，把空瓶举到齐胸的位置。"
    "瓶身对着尼基塔斯，蜡封的瓶口朝外。"
    "不递，不收，只是举着。"
    "尼基塔斯看着那只瓶。"
    "瓶是陶土烧的，壁厚，装进去的东西出不来。"
    "他认得瓶，认得瓶架，认得第三格的签栏空着。"
    "签栏上该写什么，他想了一想。"
    "想不出来。"
    "疫纹烫过第三条线。"
    "这一条不再停，从翼根直下脊背，鳞缝边缘的泡连成了排。"
    $ fv_focus("syros", "serious")
    $ fv_focus("syros", "neutral")
    syros "你的鳞在响。"
    $ fv_focus("pyros", "neutral")
    pyros "鳞响是鳞的事。"
    $ fv_focus("syros", "neutral")
    syros "环烫，鳞响，猫举瓶。三件事在同一刻。"
    "科斯塔斯把契约匣从怀里挪到臂弯，腾出的那只手按上腕上的环。"
    "环烫得贴不住，他按了两下，收回手，指腹上烙出一道红。"
    syros "烫穿了布。"
    $ fv_focus("pyros", "neutral")
    pyros "你的腕骨细。"
    "他说完这句，城下更鼓又敲。"
    "三下，第三下没落。"
    "敲鼓的爪停在一半，鼓面的余音散进风里。"
    "运粮道上的火把一批灭了。"
    "不是被风吹灭的。第三批火把是被吞掉的。"
    "光进了黑暗里，连响声都没留下。"
    "尼基塔斯先听见的是鳞。"
    "肩背的黑鳞一片压着一片，裂缝里渗出暗色，疫纹从脊线往两肋爬，爬过一片亮一片。"
    "冷灰混热铁的龙气变了味，灰里混进了烂谷仓的霉气。"
    pyros "科斯塔斯。"
    "他叫这个名字，叫出来的调子不对，尾音拖长了，压着一种讨食的调子。"
    "城南的粮仓先塌。"
    "塌的声音闷，一麻袋谷子砸在地上，放大了千倍。"
    "粮尘腾起来，黑压压一片，盖过城墙的垛口。"
    pyros "饿。"
    "这个字出口的时候，他的人形开始胀。"
    "袍子撑不开，顺着鳞缝裂开，黑鳞自肩背往下铺，铺过腰，铺过尾。"
    "尾先长，再是翼，翼膜在夜色里张开，暗红透一次光。"
    "他低头找自己的爪，爪已经不是爪，是能扣进城墙缝里的那种。"
    "龙气从口鼻里翻上来，压得城头的火把歪了一片。"
    "城头上，科斯塔斯扶住垛口。"
    "契约匣抱在胸前，抱得指节泛白。"
    "他往城南看，粮仓的方向只剩粮尘，火沿着运粮道爬，一节一节往王宫去。"
    "运粮道是石板路，火不沿石板爬，火沿着道边的草垛爬，草垛一垛接一垛。"
    $ fv_focus("syros", "neutral")
    syros "粮册上记着一万四千石。"
    syros "烧一路，少一路。"
    "他的声音压着，句子越说越短。"
    "腕上的环烫，他把手缩回袖里，又伸出来按住匣面。"
    "城南的黑暗动了一下。"
    "不是风，是那片粮尘底下有什么东西转了个身。"
    "转身带起的气浪掀掉半条街的屋顶，茅草飞上夜空，落进火里。"
    "尼基塔斯的竖瞳在黑暗里亮起来，两点金。"
    "瞳孔缩成线，又散开，又缩。"
    "他闻空气。"
    "先闻空气再下判断，这个动作还留着，只是判断下不来了。"
    "霉气、火气、疫气、城头那个抱着匣子的气味，四样搅在一起。"
    "他分不出哪样是粮，哪样是命令。"
    $ fv_focus("pyros", "neutral")
    pyros "第七愿。"
    "他自言自语，声音带着鳞磨鳞的沙响。"
    pyros "第七愿是什么。"
    "没有人答他。"
    "城下的更楼塌了，鼓滚在地上，滚了半条街。"
    "火爬过运粮道第三座石桥，桥栏烧起来，映得粮尘发红。"
    "科斯塔斯把匣子抱得更紧，翻过垛口，往城下的马道跑。"
    "跑过一层，又一层。"
    "腕上的环一路烫，他没停。"
    "黑暗里那两点金转过来，对准了城头。"
    "对准了那个抱着匣子往下跑的影子。"
    "翼膜收拢，龙气下沉，整条街的火被压低了半尺。"
    pyros "喂东西的。"
    "这三个字他咬得很准。"
    "别的名字，他咬不准了。"
    "马道尽头是半截烧塌的木棚。"
    "科斯塔斯从棚下钻出去，站到粮仓废墟的边上。"
    "火光从侧面照过来，把他半个身子染成红的。"
    "他把契约匣放在脚边的石墩上，腾出两只手。"
    $ fv_focus("syros", "neutral")
    syros "尼基塔斯。停下。"
    "他的声音在废墟上散开，被风带走一半。"
    "龙没有动。"
    "黑鳞上的旧裂纹里透出暗红的缝，一条一条，从肩背蔓到尾根。"
    "那些缝在渗光，渗出来的不是火色，是灰白。"
    "契约环在他腕上烫得发黑，环内的刻字硌进肉里。"
    "他抬起手，给龙看那个环。"
    syros "环在我这。账也在我这。你吃的每一口，我都替你记着。"
    "金色的眼睛缩过去。"
    "两点竖瞳压成两条线，线里映着火，映着他。"
    "龙的头低下来，低到与他平齐，鼻端离他不到一臂。"
    "冷灰混着热铁的气从那两道鼻孔里压出来，吹得他的袍角翻起来。"
    "龙的爪撑在他面前的断墙上，墙又塌下去半尺。"
    $ fv_focus("pyros", "neutral")
    pyros "主人。"
    "这两个字出口的调子不对。"
    "尾音往上挑，带着讨食的调子，檐下等食的调子。"
    "科斯塔斯的手在袖子里攥成拳，他没缩。"
    $ fv_focus("pyros", "sad")
    pyros "第七愿……是什么。"
    "龙这一问，一半是问他，一半是问自己。"
    "科斯塔斯张了张嘴，数目在他喉咙里排好了队，一愿压一壕火，二愿收全城疫气，三愿沉七舰。"
    "他一样一样报，报得很稳。"
    $ fv_focus("syros", "neutral")
    syros "一愿，壕外的火停了一丈。二愿，全城的疫气进了你的鳞缝。三愿，七舰沉在外海。"
    "龙听完，竖瞳没有松开。"
    $ fv_focus("pyros", "neutral")
    pyros "这些是你要的，还是我该做的。"
    "科斯塔斯的拳收紧了。"
    "他算过很多账，没有一笔账算过这一条。"
    "火在两人之间烧着，把这句话烧在中间。"
    $ fv_focus("syros", "neutral")
    syros "是账。记在环上的账。账没结完，你欠我一条街。"
    "龙的头偏过去，偏向他脚边的契约匣。"
    "匣面的七道环在火光里发乌，锁扣缺一枚铆钉，斜着半分角度。"
    "竖瞳在匣上停了一停，又转回来对准他的脸。"
    "转回来的时候慢了，对着一片灰。"
    "对了半刻。"
    "科斯塔斯站在原地不动，把脸迎着那两点金。"
    "这半刻里，龙在翻找什么，他看在眼里。"
    "翻到的东西不一定有他。"
    "龙的鼻端又凑近半寸，嗅他的领口，嗅他袖底的墨，嗅他怀里带出来的汤气。"
    "嗅到汤气那一瞬，竖瞳散开了一线。"
    $ fv_focus("pyros", "neutral")
    pyros "……科斯塔斯。"
    "名字咬得生，三个字里断了两处。"
    "科斯塔斯应了一声，声音压在喉咙里。"
    $ fv_focus("syros", "neutral")
    syros "在。账没结完，你走了我找谁收。"
    "龙的爪从断墙上收回去，墙没有再塌。"
    "尾巴拖在地上，扫出一道灰，火在那道灰边上停了停。"
    "契约环在他腕上烫出第一道泡。"
    "他没看环，他看着龙的竖瞳。"
    "竖瞳里的火光晃了晃，缩回去，又散开，散得比刚才宽。"
    "龙退了半步，头还是低着。"
    $ fv_focus("pyros", "neutral")
    pyros "喂东西的。主人。"
    "两个称呼连在一起报出来，报完他自己停住。"
    "停住的地方，正是该有一个名字的地方。"
    "科斯塔斯把名字递过去，一个字一个字地递。"
    $ fv_focus("syros", "neutral")
    syros "尼基塔斯。念一遍。念得出来，账就算接着记。"
    "龙的喉咙里滚了一下，滚出来的半个音被火声盖过去。"
    "他再滚一遍。"
    "第二遍，三个字连上了。"
    "连上的那一瞬，运粮道上的火矮下去一截。"
    "科斯塔斯抬起腕子，环上的烫泡贴着袖口，一动就疼。"
    "他把环举到火光里，给龙看，也给自己看。"
    syros "接着记。第七愿现在没有。没立的愿，不欠。"
    "龙盯着那只环，盯了很久。"
    "然后他的目光越过环，落在环后面那只手上。"
    "手指上沾着墨，是方才按账页的墨。"
    "龙的竖瞳又缩了。"
    "缩得比刚才细。"
    "科斯塔斯往石墩那边挪了半步，把契约匣拿起来，抱回胸前。"
    "抱得很紧。"
    syros "看这儿。看匣。匣上有你的账。"
    "龙的头跟着匣转。"
    "火光把匣面的七道环照出来，一道扣一道。"
    "龙看了很久，喉咙里又滚了一遍那个名字。"
    "这一遍念得比前一遍齐。"
    "科斯塔斯没敢松手，也没敢松眼。"
    "散开的竖瞳随时会再缩回去；缩回去的地方没有账，没有名字。"
    "只有饿。"
    "科斯塔斯开口报账。"
    "他把匣子举到火光里，指着匣面第一道环。"
    syros "第一愿，西墙外三条壕沟，火线停在沟外一丈。你付的，我记得。"
    "龙的头偏了偏。"
    "尾巴在地上拖了半圈，拖出两道深沟。"
    syros "第二笔，腊月初五，全城的疫气，你收进自己鳞缝里。收完那晚你趴在井边，鳞缝发暗，三日没动。"
    "火光顺着龙的背脊往上爬。"
    "爬过那些旧裂纹，裂纹里现出几道发黑的细线，线在鳞缝深处一跳一跳。"
    syros "第三笔，外海七舰。你沉了船，环上第三条墨线是那晚浮出来的，我看着它浮的。"
    "龙的喉咙里滚出一个音。"
    "音是「科」字，滚到一半就散了，散成一声气。"
    "科斯塔斯把匣子又往前递了半寸。"
    syros "第三笔。你听着。外海，雾面，七艘船，金秤独浮。这条墨线现在还在你腕上，你可以低头看。"
    "龙低头。"
    "他看那只环，看了很久，环上的墨线在火光里发亮。"
    "竖瞳在细与宽之间来回摆，摆到宽的时候，眼里的东西又变了，变回一片不认人的亮。"
    "科斯塔斯的声音压得更低。"
    syros "第四笔还没记。第四笔是今夜。你现在吞下去的每一口，都要从环上过账。城仓的账我接得上，你吞的账我接不上。"
    "龙的吻部张了一线。"
    "气从那道线里漏出来，冷灰混着热铁，再混进一点甜腐。"
    "那丝甜腐是疫气，从鳞缝的黑线里渗的。"
    syros "尼基塔斯。全名。三个字，一个字一个字念。你签过我的名籍，三代二十七口，都在你的册上。念全名，账就接得上。"
    "龙的嘴动了三下。"
    "第一音是「科」，第二音还是「科」，第三下他停住了，竖瞳缩回一线。"
    "翼影里走出一点脚步声。"
    "落地没有声，是Asbolos。"
    "他臂弯里夹着簿册，另一只爪捧着一只新瓶。"
    "瓶是空的，瓶壁在火光里泛冷青。"
    "他一步一步绕到龙巢瓶架前，步幅压到最短，尾巴垂着不动。"
    "龙的头没有转。"
    "龙的竖瞳对着科斯塔斯，尾巴却横过来一截，横在Asbolos和瓶架之间。"
    "Asbolos停了。"
    "他把瓶举到那一截尾巴的高度，停了两拍，尾巴沉回地面。"
    "他走到第三格前，把空瓶摆进去，瓶身对正格沿。"
    "摆完他没有退，从臂弯里抽出簿册，翻开，爪尖蘸了随身的墨。"
    "瓶面上还没有字。"
    "他的爪尖悬在瓶壁上方，悬着，没有落。"
    "龙的喉咙里又滚了一声。"
    "这一声不是名字，是「主」字。"
    "尾音往上挑，挑成讨食的调子。"
    "科斯塔斯的指节在匣面上收紧，铜皮被他抠出一道白痕。"
    syros "不叫这个。叫全名。科斯塔斯。三个字。"
    "龙盯着他。"
    "竖瞳缩到最细。"
    "缩到最细的那一眼，龙看了他半刻，忽然整个头颅偏过来，鼻端几乎抵到匣面。"
    "火光照不进那双眼里，那双眼里只有饿。"
    "饿的底下压着一层别的，压得很浅，浅得一线火光就能盖过去。"
    "科斯塔斯抱着匣子没有退。"
    "他的手腕在袖子里翻了一下，契约环贴上腕骨的那一面开始发烫。"
    "烫得他指尖发麻。"
    "他没缩手。"
    syros "第四笔要记了。你欠的账我都背得出，我的账你一笔没忘过。现在换你背。背我。"
    "龙的尾尖在石板上敲了一下。"
    "又敲一下。"
    "第三下敲完，他喉咙里的气声断了，断成一段一段的，一段一个字的形状。"
    pyros "科……斯……"
    "第二个字始终没有出来。"
    "第三格里那只空瓶立在瓶架上，瓶面无字。"
    "Asbolos的爪尖仍悬着，墨在爪尖凝成一点，没有落。"
    "火从运粮道那头又翻上来一坡，翻过矮墙，把龙的翼膜照透一角。"
    "暗红的膜色亮了一瞬。"
    "龙的头随着那片火转过去半分，鼻孔张了张。"
    "科斯塔斯往前踏了半步，把匣子举得更高，挡进那半分视线里。"
    "铜匣的七道环对着龙的眼。"
    syros "看匣。火不是你的账。我是。"
    "龙的目光从火那边挪回来，落回匣面。"
    "挪得很慢。"
    "慢到一半，他的爪在地上一撑，石板裂了一道缝。"
    "整条尾巴绷直了。"
    "竖瞳又开始缩。"
    "科斯塔斯盯着那道竖瞳，环在腕骨上烫出一片红，他数着自己的呼吸，一个字一个字往下报。"
    syros "三代名籍，二十七口，页脚都按了你的墨线。你的册上没有第四笔空栏。要吞，先念全名。"
    "龙的吻部抵着匣面，热气把铜皮熏出一层雾。"
    "雾里他动了嘴。"
    pyros "……科。"
    "后面又断了。"
    "第三格那只空瓶在架上一动不动，等着一个签。"
    "Asbolos垂下眼，翻过簿册一页。"
    "龙的竖瞳缩到只剩一条线。"
    "线里映着火，映着塌了半边的粮仓，映不出别的。"
    "他撑着石板站起来，翼膜在夜风里张开，压塌了半架瓶。"
    "空的那一格露出来，格底落了一层阵灰。"
    pyros "主人。"
    "他先开了口。"
    "声音从喉咙深处滚出来，尾音拖着讨食的调子。"
    pyros "第七愿。是什么。"
    "科斯塔斯的牙关咬紧了，下颌的毛竖起来一撮。"
    "环在腕骨上又烫深一层，皮肉的味道混进灰气里。"
    "他没低头看环。"
    syros "你册上没有第七愿。"
    "龙的爪抬起来，指了指自己的眼睛。"
    pyros "我忘了一个人。"
    "爪停在半空，五指张开，掌垫朝天。"
    pyros "守门的那个。胸口有旧伤的那个。他叫什么。"
    "科斯塔斯的手按上匣面，铜皮烫手，他没缩。"
    syros "你没忘。"
    pyros "我忘了。"
    "龙的声音沉下去，鳞缝里的疫纹一根根裂开，暗色从缝里渗出来。"
    pyros "脸也想不起来。只剩一个牌。铁的。背面有字。"
    "火沿运粮道又爬上一截，把半条街的檐木烧穿。"
    "他侧过头去看火，看了一眼，又转回来。"
    pyros "主人。告诉我。"
    "科斯塔斯从怀里摸出那张验伤单，纸角烧卷了，字还在。"
    "他念。"
    syros "尼科斯。胸口旧裂，添新创。医：难。"
    "龙的竖瞳颤了一下。"
    "颤完，那条线又直回去。"
    pyros "尼科……"
    "后面接不上。"
    "雾里他的吻部张了张，合上。"
    "Asbolos 从翼影里走出来，臂弯抱着一只新瓶。"
    "灰陶的瓶，塞子是软木，瓶身无字。"
    "他走到塌剩的瓶架前，把第三格里那只空瓶取出来，搁在簿册上。"
    "又把新瓶放进格里，对正格沿。"
    "然后他翻开簿册，抽出炭笔。"
    "炭笔在纸上走了七画。"
    "他撕下页脚一条，压进格口的铁签槽里。"
    "签上一行字。"
    "第三格：尼科斯的脸。源：龙。"
    "字是爪签的，收笔处拖了一道炭痕。"
    "科斯塔斯看见了那条签。"
    "他的手在匣面上按实，指痕压进磨亮的两块凹里。"
    "腕上的环嗡了一声。"
    "环内第三道墨线从刻痕里浮出来，湿的，顺着环面爬了半圈才停。"
    "第一愿的线早干成黑色。"
    "这道是新的，墨色亮，刚落上不久。"
    "他终于低头看了一眼环。"
    "看完，他把袖口扯下来盖住它。"
    syros "记下了。"
    "龙听见这三个字，爪在石板上磨了一下。"
    "磨出五道白痕。"
    pyros "谁的脸。"
    "Asbolos垂着眼，把簿册合上，压回臂弯。"
    "他没接话。"
    "按流程，签落了，瓶进了格，这一笔就算收讫。"
    "科斯塔斯抬起头，迎着那双竖瞳。"
    syros "尼科斯的脸。"
    syros "你要忘，就忘这一张。别的账我替你念。"
    "龙的尾巴扫过塌墙，碎砖滚了一地。"
    "他朝着火走回去，走了三步，停住。"
    "背对着科斯塔斯，肩上的黑鳞在火光里泛出暗红。"
    pyros "主人。"
    pyros "汤。我想起来一点。"
    pyros "不是脸。是汤的味道。"
    "科斯塔斯把契约匣抱得更紧，铜匣硌着胸骨。"
    pyros "那是我的。不是他的。"
    "龙的尾尖在地上敲了一下，两下。"
    "第三步没再迈出去。"
    "签槽里那条纸在风里掀了个角，又贴回去。"
    "灰从半空落下来，落在龙的翼膜上，落一层，积一层。"
    "粮仓只剩半面墙，墙洞里还往外淌着粮尘，混着火星，一路铺到王宫方向的运粮道。"
    "火在道面上爬得不快，每一步都舔掉一段夯土的边。"
    "龙的竖瞳缩成一条线，线里映着那道火。"
    "他数不清自己吞了几条街，鳞缝里的疫纹裂着，灰气从缝里往外冒。"
    "粮尘呛进吻部，他打了个喷嚏，喷出来的是黑灰。"
    "他的声音从城头压下来，压过火响。"
    "龙回头。"
    "城头站着那只狐狸，腕骨上的契约环烧得发红，环内的墨线烫出第七道，烫进了肉里。"
    "龙盯了半刻。"
    "那张脸在灰里忽远忽近；要救一个人，汤的味道，账上第三笔的名字，都在脑子里。"
    "他不记得这张脸属于哪一笔。"
    $ fv_focus("pyros", "neutral")
    pyros "主人。第七愿……是什么？"
    "科斯塔斯没答。"
    "他把契约匣往怀里拢了拢，匣面的铜被环的热气燎出一道浅痕。"
    $ fv_focus("syros", "neutral")
    syros "账我替你记着。你先落下来。"
    "龙的尾巴扫过一段塌墙，墙灰腾起来，又落下去。"
    "翼影盖住半条街，盖住火，盖住墙根下没抢出来的粮袋。"
    syros "火还在往王宫爬。运粮道第三段。我算过，两刻钟就接上柴垛。"
    "竖瞳里的线松了半分。"
    "龙低头看自己的爪，爪缝里嵌着粮粒，粮粒还在冒烟。"
    "他把爪翻过来，又翻回去，粮粒簌簌往下掉。"
    $ fv_focus("pyros", "neutral")
    pyros "我分不清。"
    pyros "愿望和命令，在这条缝里，是同一种味道。"
    "疫纹又裂开一线，灰气涌出来，涌到翼影边缘就散了。"
    "城头的狐狸把契约环往袖口里转了半圈，烫红的那截皮肤压进布料。"
    $ fv_focus("syros", "neutral")
    syros "那听账。账是命令，也是愿望。"
    "翼影里多了一道没有脚步声的影子。"
    "Asbolos捧着一只瓶站在龙的爪边，瓶口空着，瓶面无字。"
    "簿册压在他臂弯，翻开的那页折了一角。"
    "龙嗅到瓶口的冷，冷灰混着热铁的气味从自己身上散出去，撞在瓶壁上，又弹回来。"
    "他认得这个瓶。"
    "上一只装的是一张脸，签是他自己的爪。"
    "这一只还空着，等他要忘掉的东西。"
    $ fv_focus("pyros", "neutral")
    pyros "又要收走一样。"
    pyros "这一次，我连要收什么都数不出来。"
    "Asbolos不接话，把瓶举高了半寸，举到龙的下颌旁边。"
    "翼影里的灰猫看着一人一龙之间隔着半条街的灰。"
    $ fv_focus("syros", "neutral")
    syros "瓶先收着。人先落下来。"
    "龙的爪在碎砖上按了一下，按出一道白印。"
    "火在他翼膜底下还亮着，把暗红的膜照透了一角。"
    "他抬起头，竖瞳里的线又松了一分，落在城头那张脸上。"
    "落住的时候，那张脸还没认全。"
    "认不全的脸，声音是熟的。"
    "他顺着声音的方向，把翼收拢了半幅。"
    "灰从翼尖滑下来，落成一小堆。"
    "Asbolos臂弯里的瓶口朝上，接了一片落灰。"
    "城头传来第二声。"
    syros "尼基塔斯。落下来，我念账给你听。"
    "龙的尾巴在砖石上拖出一道长痕，拖到运粮道边上，停住。"
    "火在道面上烧到第三段的岔口，岔口立着一根拴马桩，桩头烧黑了，还立着。"
    "他盯着那根桩看了半刻。"
    "桩是死的。火是活的。账是死的。命令是活的。"
    "他把这几样在竖瞳里排了一遍，没排出来。"
    "爪又收进了袍袖。"
    "袍袖上落满粮尘，风一掀，尘往瓶口那边飘。"
    "火沿运粮道又爬过一道门。"
    "尼基塔斯站在原地，尾巴压着碎砖，不动。"
    "天边泛出灰白，黎明前最冷的那一阵。"
    "科斯塔斯没有再逼近，只把契约环从腕上转了半圈。"
    "环内三条墨线在火光里深浅不一。"
    "Asbolos从翼影里走出来，捧着第三格那只新瓶。"
    "他把瓶摆在龙脚边三步远的石板上，摆正，退开。"
    "瓶面无字，签槽里那条纸压着瓶口。"
    "龙低头看了那只瓶一眼，竖瞳在瓶身上停了一息。"
    fv_spk_002 "收讫。"
    "Asbolos翻出簿册，用爪尖蘸墨，在末页写下一行。"
    "他写得很慢，写完把簿册转向龙，举着。"
    "纸上只有一行字。"
    "龙念完，尾尖从石板上收回来，盘在自己脚边。"
    "科斯塔斯站在城头的风里，没接话。"
    "龙气从塌墙那边飘过来，冷灰混着热铁，压在运粮道上空。"
    "火还在爬，但慢了。"
    "龙抬起爪，按住自己肩上一道裂开的鳞缝。"
    "缝里的疫纹暗得发黑，火光照不亮它。"
    pyros "主人。"
    pyros "这半城，算哪一笔。"
    "科斯塔斯把匣扣按上，扣鼻错半分才合拢。"
    syros "算我欠你的。"
    syros "账我接。你停。"
    "龙盯着他看了很久，久到火光换了两轮明暗。"
    "然后他弯下颈，把那只无字瓶从石板上衔起来。"
    "Asbolos上前一步，双手接过，捧稳。"
    "火在第三道门那里矮下去，缩成几条细线，熄在湿砖上。"
    "谁也没说话。"
    "科斯塔斯松开匣扣，翻出袖底的欠饷册。"
    "他一页一页念，西墙的火线，七舰的沉海，疫气的收走。"
    "念到第三页，龙的竖瞳缩成一条线。"
    "念完最后一笔，龙转过身，朝龙巢的方向走。"
    "科斯塔斯朝着火光喊出那个名字，喊了三遍。"
    "龙停在碎砖中间，尾巴垂着，没有回头。"
    "他张了张口，吐出来的只有灰气。"
    "那只新瓶在Asbolos臂弯里，空的。"
    "科斯塔斯抬手指向那道裂开的鳞缝。"
    "龙低头看自己的肩，爪在疫纹上按了一下。"
    "黑鳞一片一片收拢，把火光压进缝里。"
    "灰气从他吻部散出来，散尽之后，火停了。"
    if wire_auto:
        $ flag_ch20_A = True
        $ flag_trust_dragon = True
    else:
        menu:
            "报出他已付的全部账目，压他清醒。":
                $ flag_ch20_A = True
                $ flag_trust_dragon = True
                jump vn5_ch20_a
            "喊尼科斯的名字，唤他的记性。":
                $ flag_ch20_B = True
                jump vn5_ch20_b
            "引他吞疫纹自压。":
                $ flag_ch20_C = True
                $ flag_backlash = True
                jump vn5_ch20_c
    jump vn5_ch21

label vn5_ch20_a:
    $ flag_ch20_A = True
    $ flag_trust_dragon = True
    # 新写，待审（ch20 甲落点；原文不可考，按现行冷句法补，待负责人复核，不作原稿）
    "他把欠饷册按回袖底，匣面七道环对着火光，一道扣一道。"
    syros "一笔一笔，环上记着。"
    jump vn5_ch21

label vn5_ch20_b:
    $ flag_ch20_B = True
    jump vn5_ch21

label vn5_ch20_c:
    $ flag_ch20_C = True
    $ flag_backlash = True
    # 新写，待审（ch20 丙落点；原文不可考，按现行冷句法补，待负责人复核，不作原稿）
    "他收回指向鳞缝的爪，袍袖压回腕上，疫纹那一线暗回缝里。"
    "碎砖上留着一道爪压的白印，火在印边熄尽。"
    jump vn5_ch21

# ---------- Ch21 ----------
label vn5_ch21:
    $ fv_bgm("dread")
    scene bg vn5_017
    # CG: cg_vn5_ch21_01
    $ fv_focus("milos", "neutral")
    "酒窖里点着七盏酒灯，焰光贴着石壁晃。"
    call vn5_cg_mount_cg21  # CG 挂载: cg21
    "长案尽头立着一名披灰袍的教会书记，垂手不语，不入席位。"
    "米海尔把契皮举进焰光，眼镜片上浮起两行倒影。"
    "他的爪尖按住末行，半天没有挪开。"
    milos "第十七行你自己看：替契这一笔，由受契方接走，同队异种一样接。"
    "帕夫洛斯坐在炭盆边，空袖搭在膝上，闭着眼听。"
    $ fv_focus("dorus", "neutral")
    dorus "那时候的规矩是，先讲代价，再讲条款。"
    "米海尔放下契皮，从墨囊里拾出一角撕口残片，对着灯照了照。"
    $ fv_focus("milos", "serious")
    milos "这残片的纤维，与契皮第二层一致。"
    "他说完把残片收回墨囊，尾巴压住袍角。"
    $ fv_focus("syros", "serious")
    "科斯塔斯站在台阶下，契约匣抱在胸前，指腹摩着匣扣。"
    $ fv_focus("syros", "neutral")
    syros "我算过，城中还剩的口粮，接得上九日。"
    $ fv_focus("syros", "serious")
    syros "九日之后，接不上。"
    "米海尔眯起眼，看契约的小字，放大镜先对准页脚的墨点。"
    $ fv_focus("milos", "confident")
    milos "墨点是核账的记号，与代偿条款无关。"
    "科斯塔斯抿了下嘴，才开口。"
    $ fv_focus("syros", "neutral")
    syros "书记官想说什么，直说。"
    "米海尔合上放大镜，把墨笔搁在指边，摆正。"
    $ fv_focus("milos", "neutral")
    milos "第七行写着，宴召厄至。"
    milos "我提议，行召厄之宴。"
    "炭盆里一块炭裂开，火星跳起又落下去。"
    "帕夫洛斯睁开那只琥珀色的眼，先看了契皮，再看科斯塔斯。"
    $ fv_focus("dorus", "serious")
    dorus "这宴的代价，我记得。"
    $ fv_focus("dorus", "confident")
    dorus "要一个名字，刻进契皮，从此销不得账。"
    "科斯塔斯的指节在匣盖上收紧，匣子抱得更紧了。"
    $ fv_focus("syros", "neutral")
    syros "名字，谁的。"
    $ fv_focus("milos", "neutral")
    milos "契约没有写明。"
    milos "只写，赴宴者各呈一名。"
    "石壁上的焰影拉长，七盏灯的火苗齐齐矮了半寸。"
    "米海尔把契皮重新举进焰光，指给科斯塔斯看第七行。"
    milos "先读小字。"
    "小字里有一处补注，墨色比正文新，笔锋更细。"
    "科斯塔斯凑近看，呼吸压得很低。"
    $ fv_focus("syros", "neutral")
    syros "这补注，不是原契的字。"
    "米海尔的爪尖停在那行补注上，没有接话。"
    "帕夫洛斯拿起木杖，挑开桌角的炭，添了一块。"
    $ fv_focus("dorus", "neutral")
    dorus "宴期定在哪一日，你们定。"
    dorus "名字，到了席上再呈。"
    "科斯塔斯低头，呵气抹了抹匣盖的铜扣，再看。"
    $ fv_focus("syros", "neutral")
    syros "我算过。"
    syros "赴宴的，数来数去，只有我们三个。"
    "米海尔收起契皮，袖进袍中，眼镜片上映着灯焰。"
    $ fv_focus("milos", "neutral")
    milos "三个人，三个名字。"
    milos "先读小字，再报名字。"
    "第七盏灯的油快尽了，焰光缩成一粒豆。"
    "科斯塔斯在页脚按下一个墨点，按得很重。"
    $ fv_focus("milos", "neutral")
    "灯换了新油，焰光重新亮起来。"
    "米海尔把七张契皮裁成同样宽窄，一张一张铺开。"
    "笔尖蘸墨，第一份席帖落下三个字。"
    milos "写七份，钉在门背。"
    "帕夫洛斯闭着眼，木杖横在膝上。"
    $ fv_focus("dorus", "neutral")
    dorus "那时候的规矩是，帖要贴在门内，来客自己掀开看。"
    "米海尔写完第二份，吹干墨迹，压进袍袖。"
    "第三份写到半途，爪尖蘸墨太多，他停笔，等墨滴回砚。"
    "七份写完，天窗透进来一线灰白。"
    "他把席帖摞齐，走到门背，逐一用钉钉上。"
    "第七钉落槌没响，门板只颤了一下。"
    $ fv_focus("syros", "neutral")
    "科斯塔斯抱着契约匣进来，站在长桌另一端。"
    "长案两侧摆着七把空椅，北端一席虚待，椅面没人敢坐。"
    "虚待那席的扶手上留着一道旧指痕，木纹被压得发亮，早先有人按住扶手等过一轮。"
    "他解开匣扣，先把汤勺取出来，摆在长桌正中。"
    syros "汤勺，第一样。"
    syros "缺口在勺沿，七处阵纹断在第七刀。"
    "他再取出狗牌，铜面朝上，压着汤勺旁边。"
    syros "狗牌，第二样。"
    syros "牌背刻的是尼科斯，回家，第十九围城年才铸的。"
    "最后是那张字条，他从袖里摸出来，摊平在牌侧。"
    syros "字条，第三样。"
    "他伸手抹平纸角，指腹压了一遍又一遍。"
    $ fv_focus("milos", "neutral")
    milos "第几行写给谁的。"
    $ fv_focus("syros", "neutral")
    syros "末行。"
    syros "末行只有一个字，我没认出来。"
    "米海尔凑近，眯起眼，先对准末行的小字。"
    "爪尖按住纸边，不放。"
    $ fv_focus("milos", "neutral")
    milos "墨色发暗，写的人手上沾过别的墨。"
    "科斯塔斯把汤勺往怀里收了半寸，又停住，放回原位。"
    "门背的七份席帖在穿堂风里一齐轻响。"
    "帕夫洛斯睁开那只琥珀色的眼。"
    $ fv_focus("dorus", "neutral")
    "他把左臂空袖抬起来，搭上椅背。"
    "断口的烙印对着灯焰，边缘的旧疤泛出暗色。"
    dorus "席上会有七位来客。"
    dorus "债权人，教会的人，王室的使者。"
    dorus "龙也会来。"
    "科斯塔斯抿了下嘴，才敢出声。"
    $ fv_focus("syros", "neutral")
    syros "龙来，坐哪一席。"
    $ fv_focus("dorus", "neutral")
    dorus "龙不坐席。"
    dorus "龙站着听。"
    "帕夫洛斯闭回那只浑浊的眼，木杖在膝上转了半圈。"
    dorus "开席之前，三样东西要核对完。"
    dorus "谁的名字对不上，就别上桌。"
    "米海尔从门背走回长桌，把字条举进灯焰的光里。"
    "纸背透出另一层笔画，淡得几乎看不见。"
    $ fv_focus("milos", "neutral")
    milos "纸有背书。"
    milos "背面写过字，又被刮掉。"
    "科斯塔斯的爪按住匣扣，抱得更紧了。"
    $ fv_focus("syros", "neutral")
    syros "刮掉的，是名字。"
    "炭盆里的火塌了一角，帕夫洛斯起身添炭。"
    "灰落在盆沿，他用手背抹掉。"
    $ fv_focus("dorus", "neutral")
    dorus "天亮之前，核完。"
    "门背的席帖又响了一声，第七份翻起一角，贴回门板。"
    "科斯塔斯在字条页脚按下第二个墨点。"
    $ fv_focus("milos", "neutral")
    "米海尔把七份席帖在长桌上排成一列，爪尖压住第一份的末行。"
    milos "第 三 行写着座次，末行写着名字。"
    "他用放大镜对准刮痕，眯起眼，镜片离纸不到一指。"
    milos "刮口是新的，纸毛还翘着。"
    $ fv_focus("dorus", "neutral")
    "帕夫洛斯闭了一下眼，空袖搭上桌沿。"
    dorus "那时候的规矩是，改名字要连帖一起换。"
    dorus "刮名留帖，等于没请。"
    $ fv_focus("syros", "serious")
    $ fv_focus("syros", "neutral")
    syros "帖是今早才发的。"
    syros "我算过，七份，墨色一致，出处只有一处。"
    "米海尔把第二份帖翻到背面，举进灯焰的光里。"
    $ fv_focus("milos", "neutral")
    milos "这份没刮，但背面有一行压痕。"
    milos "压痕写着另一个名字。"
    "科斯塔斯先把匣子抱得更紧。"
    $ fv_focus("syros", "neutral")
    syros "压痕的字，和匣里底簿的字，对得上。"
    syros "刮掉的那个，对不上。"
    "炭盆的火稳住了，帕夫洛斯坐回椅上，杖头点着桌面。"
    $ fv_focus("dorus", "neutral")
    dorus "对不上的那位，就别让他上桌。"
    $ fv_focus("milos", "neutral")
    milos "我拾走第三份的撕口残片。"
    "他把一片薄纸残角从指边收进墨囊，封口压实。"
    milos "残片上有半个名字，回头可与底簿并字核对。"
    "科斯塔斯翻开私册，爪尖沾墨，在页脚按下第三个墨点。"
    $ fv_focus("syros", "neutral")
    syros "七份里，三份对不上。"
    syros "四份能上桌。"
    "帕夫洛斯用木杖挑开匣扣，只看第一行，就把匣盖合上。"
    $ fv_focus("dorus", "neutral")
    dorus "底簿的头一行是谁的名字。"
    "科斯塔斯的爪停在页脚，没立刻答。"
    $ fv_focus("syros", "neutral")
    syros "底簿头一行，是刮掉的那个名字。"
    $ fv_focus("dorus", "neutral")
    dorus "那就先从这一行算起。"
    "米海尔把七份帖收拢对齐，纸边在桌面磕平。"
    $ fv_focus("milos", "neutral")
    milos "名字要一个一个对，帖不能离桌。"
    "门外的走廊没声，风把席帖吹起一角又落下。"
    "门口多了一道影子，灰猫捧着簿册站在翼影里，步幅轻得没落地音。"
    "他不走近，只把臂弯的簿册翻开一页，朝桌上递了半寸。"
    "科斯塔斯看了一眼页上的行数，把匣子放低到桌沿。"
    $ fv_focus("syros", "neutral")
    syros "数目接得上。"
    syros "就按这一页，从底簿头一行核起。"
    "帕夫洛斯闭眼再开口。"
    $ fv_focus("dorus", "neutral")
    dorus "核完一个，喝一杯。"
    dorus "每人一杯酒，核完之前谁也不许添。"
    "米海尔把墨笔搁在指边，放大镜对准底簿头一行。"
    "酒坛从架下拖出来，七只杯在长桌一字排开，坛口的泥封裂开第一道。"
    "科斯塔斯往头一只杯里倒酒，酒线贴着杯壁，没溅出一滴。"
    $ fv_focus("syros", "neutral")
    syros "第一杯，记在底簿头一行的名下。"
    "爪尖按住那行字，墨点落在页脚，第四个。"
    $ fv_focus("milos", "neutral")
    "米海尔的放大镜在小字上停了很久，爪尖没离开那行名姓。"
    milos "第三行写着，饮者以酒代偿，一盏抵一夜。"
    milos "先读小字，这一条压在骑缝下方，比条款还细。"
    "科斯塔斯的爪在页脚停住，墨点悬在半空没落下去。"
    $ fv_focus("syros", "neutral")
    syros "一盏抵一夜。"
    syros "我算过，底簿上还剩二十一个名字。"
    "帕夫洛斯把空袖搭上桌沿，闭了眼。"
    $ fv_focus("dorus", "neutral")
    dorus "那时候的规矩是，酒倒进杯里，契据就认了。"
    dorus "喝下去的人替名字熬夜，熬到名字从簿上销掉。"
    "科斯塔斯抿了下嘴，才敢出声。"
    $ fv_focus("syros", "neutral")
    syros "熬夜。"
    syros "二十一夜，分给七个人，一人三夜。"
    syros "这笔账接得上接不上，得看酒认不认。"
    "米海尔把契皮从匣里取出来，举进七盏酒的焰光中间。"
    "火光透过契皮，背面浮出一列细密的水纹，随酒气晃动。"
    $ fv_focus("milos", "neutral")
    milos "纹路动了。"
    milos "第一盏倒满的时候，它就动了。"
    "帕夫洛斯睁眼，琥珀色的那只盯着契皮，浑浊的那只对着酒。"
    $ fv_focus("dorus", "neutral")
    dorus "水纹是记数用的。"
    dorus "一盏酒下去，纹里少一道，名字那边就少熬一夜。"
    dorus "代价不在纸上，在喝的人身上。"
    "科斯塔斯把契约匣抱得更紧，指节压着匣角的铜包。"
    $ fv_focus("syros", "neutral")
    syros "喝的人熬什么。"
    "帕夫洛斯没接话，给炭盆添了炭。"
    $ fv_focus("dorus", "neutral")
    dorus "熬名字本该熬的那一夜。"
    dorus "梦里走那人在围城里走过的路，替他把没喝完的水喝完。"
    dorus "醒来记不得，只是累。"
    "米海尔把放大镜从契皮上移开，先对准了杯里酒面。"
    $ fv_focus("milos", "neutral")
    milos "第一杯的酒面，比倒进去的时候浅了半线。"
    milos "书记官只记录，不推断。"
    "科斯塔斯低头看自己的杯，杯壁挂着的酒痕停在半途。"
    $ fv_focus("syros", "neutral")
    syros "我这杯也浅了。"
    syros "倒的时候我数过，七分满，现在六分半。"
    "他呵了口气，用袖口抹了杯壁，再看。"
    syros "不是看错。"
    "角落里脚步落得没声，灰猫捧着一只空瓶走近长桌。"
    "Asbolos把瓶摆进桌沿的木格，瓶口对着契皮的方向，退回翼影里。"
    "米海尔看了一眼瓶身的标签，爪尖点了点桌面。"
    $ fv_focus("milos", "neutral")
    milos "龙侍的瓶子空着。"
    milos "瓶格对着契皮，是等纹路里的水汽。"
    "帕夫洛斯用木杖挑开匣底另一层扣，只看了第一行就合上。"
    $ fv_focus("dorus", "neutral")
    dorus "旧契也是这样收水的。"
    dorus "喝多少，收多少，收满一瓶，一夜就过去了。"
    dorus "谁也别问梦里的事，问了就作废，得重喝。"
    "科斯塔斯的爪在页脚终于落下，第五个墨点。"
    $ fv_focus("syros", "neutral")
    syros "规矩记下。不问，不添，不剩。"
    syros "核完一个喝一杯，喝完的杯子倒扣。"
    "他把头一杯推到长桌正中，杯底压着底簿头一行那页的折角。"
    syros "第一个名字，我的。"
    syros "我签的配给簿，头一夜该我熬。"
    "米海尔的爪尖按住末行不放，眼睛眯成一条线。"
    $ fv_focus("milos", "neutral")
    milos "第末行写着，代偿人自认，签押为准。"
    milos "你还没签。"
    "科斯塔斯抿了下嘴，从怀里摸出自己那支刻账的笔。"
    $ fv_focus("syros", "neutral")
    syros "现在签。"
    "笔尖在末行落下去，酒面又浅了一线，契皮上的水纹少了一道。"
    "帕夫洛斯把断口的烙印凑近烛火，照了一下，又收回来。"
    $ fv_focus("dorus", "neutral")
    dorus "喝吧。"
    dorus "喝完这一杯，夜里的事，醒了别讲。"
    $ fv_focus("syros", "neutral")
    "科斯塔斯端起杯子，指节在杯壁上停了停。"
    syros "七盏酒，契上七笔，一盏一笔，接得上。"
    "米海尔把放大镜从末行挪开，先对准签押旁的小字。"
    $ fv_focus("milos", "neutral")
    milos "第末行小字写着，酒尽即眠，眠中代偿。"
    "帕夫洛斯闭眼，隔了两息才开口。"
    $ fv_focus("dorus", "neutral")
    dorus "那时候的规矩是，签了名，梦里走的路要自己认。"
    dorus "醒了别讲，讲一句，签押那笔就重新来一遍。"
    "科斯塔斯抿了下嘴，把杯里的酒一口喝完。"
    $ fv_focus("syros", "neutral")
    syros "结清一盏。"
    "他把空杯倒扣在桌上，页脚按了一个墨点。"
    "米海尔的爪尖离开契皮，撕口残片被拾起，袖进墨囊。"
    $ fv_focus("milos", "neutral")
    milos "残片归档，签押存证。"
    milos "夜里的事，我不记簿。"
    "帕夫洛斯的空袖搭上桌沿，另一只手给炭盆添了一块炭。"
    $ fv_focus("dorus", "neutral")
    dorus "书记官，你那条尾巴，压好袍角。"
    "米海尔停下，尾巴果然扫到了袍角，他把它压了回去。"
    $ fv_focus("milos", "neutral")
    milos "多谢提醒。"
    "科斯塔斯把契约匣抱回胸前，抱得比先前紧。"
    $ fv_focus("syros", "neutral")
    syros "尼基塔斯那边，接得上接不上。"
    "话没说完，他自己先把声音压了下去。"
    "门外传来脚步声，落得没有一点响。"
    "灰猫捧着记忆瓶进来，黑斗篷垂到地面，簿册压在臂弯。"
    "Asbolos把新瓶摆上第二格，摆正，退回翼影里。"
    "科斯塔斯盯着那只瓶看了很久。"
    $ fv_focus("syros", "sad")
    syros "那里面记的是……"
    "帕夫洛斯闭眼，没接话，只把断口的烙印又对了一次烛火。"
    "烙印在火光里泛了一下暗红，又冷下去。"
    $ fv_focus("dorus", "neutral")
    dorus "别问了。"
    dorus "代价先讲完了，条款才轮得到。"
    "科斯塔斯摸出汤勺，抢回怀里，勺柄上还留着他的掌印。"
    $ fv_focus("syros", "neutral")
    syros "……我算过。"
    syros "九年的账，一晚走不完。"
    "米海尔把墨笔搁在指边，簿册翻开到空白页。"
    $ fv_focus("milos", "neutral")
    milos "我不记。"
    milos "但残片的撕口，我量过了。"
    milos "第末行的撕口宽度，与契皮上的缺角，对得上。"
    "帕夫洛斯睁眼，琥珀色的那只先看向米海尔，再转向科斯塔斯。"
    $ fv_focus("dorus", "neutral")
    dorus "书记官。"
    dorus "有些账，算清了反而走不动。"
    "科斯塔斯的尾尖在桌腿上停住了。"
    $ fv_focus("syros", "neutral")
    syros "所以我没算完。"
    "他把汤勺连同契约匣一起压在臂弯里。"
    syros "夜里那头，有人替我接着算。"
    "Asbolos在翼影里翻开了龙巢簿，笔尖悬着，没有落下。"
    "烛火晃了一下，炭盆里的新炭没烧透，还冒着青烟。"
    "科斯塔斯伸手把炭盆往自己这边拖了半寸。"
    syros "剩六盏。"
    syros "喝完，睡。"
    "帕夫洛斯把第二盏酒推过桌面，推到科斯塔斯手边。"
    $ fv_focus("dorus", "neutral")
    dorus "第二笔，记在梦里。"
    "科斯塔斯接过来，杯壁上的水汽在他掌垫上留了一圈印。"
    "米海尔的爪尖按住契皮第二行，放大镜对准了那一行的墨色。"
    jump vn5_ch22

# ---------- Ch22 ----------
label vn5_ch22:
    $ fv_bgm("day")
    scene bg vn5_017
    # CG: cg_vn5_ch22_01
    $ fv_focus("syros", "neutral")
    "黄昏的旧宴厅开着半扇正门，穿堂风从门背那七份席帖上扫过。"
    call vn5_cg_mount_cg22  # CG 挂载: cg22
    "帖角被风掀了一整日，掀起的折痕压在木纹上，颜色比帖面深一层。"
    "科斯塔斯进门先停在门槛外，把契约匣从怀里挪到左手，腾出右手数灯。"
    "长案上一排七盏油灯，灯芯全剪短了，光只压在案面三尺之内。"
    syros "七盏。"
    "他数完，翻开门房的簿子，在昨夜那页的页脚按下一个墨点。"
    "昨日那页记着：席帖钉门背，七份，米海尔手书。"
    "墨点按得很正，正对着那一行的行尾。"
    "灶间在厅后，飘来一点油腥，混着陶碗磕碰的响，间隔很匀。"
    "他顺着那声响在门内站了一息，才把脚放进去。"
    "厅里比他上回来时空，旧宴厅的横梁上挂着三钩，钩上什么都没有。"
    "梁下的灰积得厚，只有长案两侧扫出两条道，扫痕还是新的。"
    "他掐了一指灰的厚度，又把手在袍角上擦净。"
    "席帖的次序他早背下了，此刻又从北端数到南端，数了两遍。"
    $ fv_focus("milos", "neutral")
    "米海尔从侧门进来，尾巴压着袍角，指腹顺着案沿一路摸过去。"
    milos "第七行写着，席帖由我手书，七份，无副本。"
    $ fv_focus("syros", "serious")
    syros "无副本，帖丢了怎么办。"
    $ fv_focus("milos", "serious")
    milos "帖丢了，行还在这儿，案沿刻了次序线。"
    "他把七只刻环酒盏挨个挪正，盏口对齐案边那道旧刻线。"
    $ fv_focus("milos", "confident")
    milos "刻环酒盏七只，各刻一环，七方的次序不能错。"
    $ fv_focus("syros", "confident")
    syros "谁刻的。"
    $ fv_focus("milos", "neutral")
    milos "我刻的，刻坏一只就要补一只，环数错一只，席上就少一方。"
    "他说话时指行说话，爪尖一直搭在案沿的刻线上没离开。"
    milos "盏次从北端起，圣王第一，龙第二，债主第三。"
    $ fv_focus("syros", "neutral")
    syros "佣兵第四，狼犬第五，你第六。"
    $ fv_focus("milos", "neutral")
    milos "第七空着，帖上写的是虚待。"
    "他从袖里抽出一份副帖，指腹在末行压了压，又收回袖中。"
    "副帖的袖口沾了一点墨，墨迹未干，蹭在了袍角上。"
    $ fv_focus("syros", "neutral")
    syros "袖里有墨囊。"
    $ fv_focus("milos", "neutral")
    milos "先读小字，墨囊跟着小字走。"
    "科斯塔斯的视线在那只袖口停了一息，没追问。"
    "米海尔把话岔开，转去查长案北端的灯座，灯座里灯油添到八分。"
    milos "油添到八分，烧到子时不换芯。"
    $ fv_focus("syros", "neutral")
    syros "子时以后呢。"
    $ fv_focus("milos", "neutral")
    milos "子时以后是第二十三席的事，不是帖上的事。"
    $ fv_focus("nereus", "neutral")
    "迪米特里从侧门进来，怀里抱着七页账册，页脚用麻绳捆了两道。"
    "他解绳只用爪尖，绳头绕回原处收好，塞进腰袋。"
    nereus "原账沉了海，底档在港上重抄，一笔未增。"
    $ fv_focus("syros", "neutral")
    syros "重抄的账，海国认。"
    $ fv_focus("nereus", "serious")
    nereus "海国只认我抄的，放到秤上。"
    "他把金秤摆上主案，秤砣的空口朝天，秤杆拨正。"
    "秤砣入手时晃了一下，他反着掂了掂，空口里的水声漏出来半滴。"
    $ fv_focus("syros", "neutral")
    syros "秤砣是空的。"
    $ fv_focus("nereus", "confident")
    nereus "空砣配活账，实砣配死账。"
    $ fv_focus("nereus", "neutral")
    nereus "今晚菜即账，吃了就算认。"
    "他把七页账册平摊在侧案上，页页分开，纸背朝上晾着。"
    $ fv_focus("syros", "neutral")
    syros "沉海的原账，也算数。"
    $ fv_focus("nereus", "neutral")
    nereus "沉了的账不催命，重抄的账催。"
    "他用爪尖把秤杆又拨了一下，秤杆左右摆了三摆，停住。"
    nereus "秤停得正，今晚的账就正。"
    "科斯塔斯凑近看那杆秤，秤星的刻度磨平了两颗。"
    $ fv_focus("syros", "neutral")
    syros "第二颗星磨平了。"
    $ fv_focus("nereus", "neutral")
    nereus "磨平的那颗，量的是狐国的息。"
    $ fv_focus("syros", "neutral")
    syros "磨平的星还量得准吗。"
    $ fv_focus("nereus", "neutral")
    nereus "量不准的星，今晚不上秤。"
    $ fv_focus("thrax", "neutral")
    "马科斯从门侧进来，肩先转，两只匕首卸在门边木架上。"
    "他卸第二只时先收了半寸再落，架上的木槽正好卡住鞘口。"
    thrax "雇主开价的席，我带筷子来。"
    "他摸了摸匕首架上空出来的位置，退开半步，找了个靠墙的位子站定。"
    $ fv_focus("syros", "neutral")
    syros "佣兵这一页，写的是哪一笔。"
    $ fv_focus("thrax", "serious")
    thrax "围城十年，我进出三回，粮册在债主手里。"
    $ fv_focus("thrax", "confident")
    thrax "今晚我只管一件事，谁付得起价，谁吃哪一页。"
    "他伸爪在侧案账册上方虚按了一下，没碰纸面。"
    "爪收回时带起一点风，账页的纸角掀了掀，又落回去。"
    $ fv_focus("thrax", "neutral")
    thrax "纸薄，字多，一口吃不下一页。"
    $ fv_focus("nereus", "neutral")
    nereus "一口吃不下，分七口。"
    $ fv_focus("thrax", "neutral")
    thrax "七口吃完，我的佣金在几口。"
    $ fv_focus("nereus", "neutral")
    nereus "在你的那一口，第几口看你自己的座次。"
    $ fv_focus("dorus", "neutral")
    "帕夫洛斯最后进来，木杖点地的声音在空厅里数得清。"
    "他左臂的空袖搭在杖头，进门先把杖靠在东侧墙根。"
    dorus "那时候的规矩是，入席前把兵器交出去。"
    $ fv_focus("thrax", "neutral")
    thrax "我交了，你的杖也是兵器。"
    $ fv_focus("dorus", "serious")
    dorus "杖不伤人，断臂的人才伤人。"
    "他说完闭了嘴，用右手把杖往墙根再推了半寸。"
    "空袖的断口在灯下翻了一下，收进杖头的影子里。"
    "断口的布边缝过两层，线脚一新一旧。"
    "科斯塔斯的视线在那两层线脚上停了半息。"
    "帕夫洛斯察觉了，用右手把空袖拢进袍内。"
    $ fv_focus("dorus", "confident")
    dorus "线脚的事，别在席上问。"
    $ fv_focus("syros", "neutral")
    syros "不问，我记账。"
    $ fv_focus("dorus", "neutral")
    dorus "记吧，账上多一笔不多。"
    $ fv_focus("orion", "neutral")
    "塞奥多罗斯到时，门背的席帖被风掀起一角。"
    "他站在门口，先把绶带的褶一道一道抚平，才迈进来。"
    "随行的礼仪司停在门外，没人跟进来。"
    orion "灯少了，黑处多。"
    $ fv_focus("syros", "neutral")
    syros "黑处留给帐外人，帐内只点七盏。"
    $ fv_focus("orion", "serious")
    orion "七盏灯下，本王的绶带是什么颜色。"
    $ fv_focus("syros", "neutral")
    syros "圣王的绶带不靠灯认。"
    "圣王没接话，走向长案北端第一位的椅子。"
    "他落座前把椅面抹了一遍，抹完才把袍摆压好。"
    "椅腿在石地上挪了一寸，挪出的划痕压着旧的划痕。"
    $ fv_focus("orion", "confident")
    orion "这张椅子坐过前任。"
    $ fv_focus("milos", "neutral")
    milos "第七行以外，第十一行写着，椅随席转，不随人记。"
    $ fv_focus("orion", "neutral")
    orion "那就让椅忘事。"
    $ fv_focus("nestor", "neutral")
    "尼科斯卸甲进来，先卸左肩，甲叶落进臂弯里抱住。"
    "卸甲时他侧了半个身，左胸那片甲叶最后才解，解得比别处慢。"
    "甲叶离身的一瞬，他按了按胸口，旧伤的位置，指垫压着不放了两息。"
    nestor "科斯塔斯，科斯塔斯，第七把椅子怎么没人坐。"
    $ fv_focus("syros", "neutral")
    syros "谁坐谁记名。"
    $ fv_focus("nestor", "serious")
    nestor "记名就记名，我坐。"
    $ fv_focus("syros", "neutral")
    syros "不行。"
    "尼科斯站住了，抱着甲没再往那把椅子挪。"
    "他把甲放在墙根，甲叶摞得整齐，跟马科斯的匕首隔了一步远。"
    $ fv_focus("nestor", "confident")
    nestor "那我站着吃。"
    $ fv_focus("syros", "neutral")
    syros "站着也是入席，站到第六位后头去。"
    $ fv_focus("nestor", "neutral")
    nestor "第六位是书记官的，我站他后头，他指行我看着。"
    "米海尔的尾巴在袍角下动了一下，没回头。"
    $ fv_focus("milos", "neutral")
    milos "尼科斯站着，字都写不利索。"
    $ fv_focus("nestor", "neutral")
    nestor "我坐着，你写字，我不出声。"
    "帕夫洛斯从南端开口，声音压在杖头那一头。"
    $ fv_focus("dorus", "neutral")
    dorus "那时候的规矩是，尼科斯站着，是替主人守席。"
    $ fv_focus("nestor", "neutral")
    nestor "我守的席是空的。"
    $ fv_focus("dorus", "neutral")
    dorus "空的席更得有人站着。"
    $ fv_focus("pyros", "serious")
    "尼基塔斯最后到，进门的脚步没有声音，冷灰混热铁的气味先到。"
    "他把翼收拢在身后，站在长案南端，竖瞳把七盏灯各扫了一遍。"
    $ fv_focus("pyros", "neutral")
    pyros "科斯塔斯，灯留三尺，够看清彼此的爪，不够看清彼此的账。"
    $ fv_focus("syros", "neutral")
    syros "今晚先看清爪。"
    $ fv_focus("pyros", "serious")
    pyros "那我先验资。"
    "他俯身看了看主案上的金秤，秤砣的空口正对着他的方向。"
    $ fv_focus("pyros", "confident")
    pyros "空口的秤砣，压不住任何一头。"
    $ fv_focus("nereus", "neutral")
    nereus "压不压得住，吃了才算。"
    $ fv_focus("pyros", "neutral")
    pyros "吃了赖账的席，龙巢里有过一桌。"
    "他直起身，翼尖在背后收了半寸。"
    pyros "那一桌的客人，名字刻在瓶架上，没人认领。"
    "迪米特里的爪尖在案沿停了停，没接这句。"
    "尼基塔斯的竖瞳又转了一圈，从秤砣转到那七只酒盏。"
    pyros "盏是新的，环是旧的，刻环的手认过我。"
    $ fv_focus("milos", "neutral")
    milos "刻环的手只认次序，不认人。"
    $ fv_focus("pyros", "neutral")
    pyros "不认人的次序，刻得倒稳。"
    "七方各归各席，从北端起：圣王第一，尼基塔斯第二，迪米特里第三。"
    "第四位马科斯，第五位帕夫洛斯，第六位米海尔，第七位空着。"
    "第七把椅子的椅背靠板上有半个刻痕，刻了一半的狐字停在一撇。"
    "刻痕里积了灰，灰比厅里的薄，是近几日才落进去的。"
    "尼科斯的视线在那半个字上停了停，把自己的甲放在脚边，人站到了椅子侧后。"
    "他站的位置挡住了半个字的一半，另一半留在灯下。"
    $ fv_focus("syros", "serious")
    "科斯塔斯站在主案旁，把契约匣抱回胸前，匣扣缺铆钉的那半分角度错开才合上。"
    "合扣的响很轻，厅里六方都听见了，没人说话。"
    $ fv_focus("syros", "neutral")
    syros "入席前先读帖。"
    $ fv_focus("milos", "neutral")
    milos "帖上写齐了，第七席留给狐国本身，无人入座。"
    $ fv_focus("orion", "neutral")
    orion "无人入座，何以为席。"
    $ fv_focus("syros", "neutral")
    syros "席在，狐国就在。"
    "圣王的爪指在案沿上敲了一下，没再问。"
    "灶间的伙役进来一趟，往侧案添了七只陶碗，退出去时把门带上。"
    "第七只碗单独放在侧案最里侧，碗底压着一页空白纸。"
    "科斯塔斯走过去掀了那页纸，两面都没字。"
    syros "这只碗垫的是白纸。"
    $ fv_focus("nereus", "neutral")
    nereus "白纸配空席，第七页还没到你手上。"
    $ fv_focus("syros", "neutral")
    syros "到了我也不垫。"
    $ fv_focus("nereus", "neutral")
    nereus "不垫的碗，今晚也得端上桌。"
    "迪米特里起身，从侧案取过账册第一页，当着七方的面撕下来。"
    "撕口从页眉走到页脚，走得很慢，纸的毛边在灯下拉出一线。"
    nereus "第一页，围城第十一年起，海国垫付的粮船底金。"
    "他把撕下的纸页折成四折，塞进侧案的第一个陶碗底下。"
    "伙役端着那碗上来，纸页垫在碗底，碗面是一盘煎鱼，鱼皮朝上。"
    nereus "第一道，鱼。"
    "他把盘子放上长案，推向圣王面前。"
    nereus "吃了这一页，十一年垫付的底金算你认了半数。"
    "圣王的筷子抬到半空，停在鱼皮上方一指处。"
    $ fv_focus("orion", "serious")
    $ fv_focus("orion", "neutral")
    orion "半数之外呢。"
    $ fv_focus("nereus", "neutral")
    nereus "半数之外，第六页，吃到那儿再说。"
    "米海尔抽出副帖，指行从上往下压。"
    $ fv_focus("milos", "neutral")
    milos "第三行写着，垫付之金，认食即认数。"
    $ fv_focus("orion", "neutral")
    orion "本王看鱼，不看行。"
    "他把鱼皮翻过来，看了看底下垫着的折纸边角。"
    "折纸的边角露在盘底外一寸，油渍浸了半指。"
    "各家的筷子都悬在半空，谁也没落第一筷，只等页脚那行字认完。"
    orion "油渍浸了纸，字还认得出吗。"
    $ fv_focus("milos", "neutral")
    milos "油渍浸的是页脚，页脚的字不入账。"
    "圣王这才下筷，夹了鱼腹的一块，嚼完把筷子横在盏沿。"
    $ fv_focus("orion", "neutral")
    orion "半数，本王认食。"
    $ fv_focus("nereus", "neutral")
    nereus "认食两字落簿，第一页销了。"
    "迪米特里在簿上划了一道，揭起碗底那页折纸，抖了抖油。"
    "科斯塔斯往前一步，把一卷条文摊开在主案上，压了镇纸。"
    $ fv_focus("syros", "neutral")
    syros "保国条款，凡入此约者，货路共保。"
    syros "刀兵共御，损益共摊，不得独走私路。"
    "他念完，桌上的筷子一齐停了。"
    "帕夫洛斯的右手停在酒盏沿上，马科斯的筷子悬在半空没落。"
    "迪米特里的爪停在簿页上，墨迹洇了一点。"
    $ fv_focus("thrax", "neutral")
    thrax "第三遍了。"
    $ fv_focus("syros", "neutral")
    syros "第三遍还停筷子，前两遍算白念。"
    $ fv_focus("thrax", "neutral")
    thrax "没白念，是账目对不上。"
    "他把筷子放下，肩先转了一下，才转回来。"
    thrax "损益共摊，摊多少，秤上见。"
    $ fv_focus("nereus", "neutral")
    nereus "秤在这儿，吃一页上一回秤。"
    $ fv_focus("syros", "neutral")
    syros "秤上见之前，条款先立住。"
    $ fv_focus("thrax", "neutral")
    thrax "条款立住，价目也得立住，两样缺一样，筷子不动。"
    "他把筷子重新拿起，悬在原处，没落。"
    $ fv_focus("dorus", "neutral")
    dorus "那时候的规矩是，条款念三遍，摆碗的人先摆。"
    $ fv_focus("syros", "neutral")
    syros "前辈替我证，念满三遍了。"
    $ fv_focus("dorus", "neutral")
    dorus "证是证了，认不认在各位的嘴。"
    "圣王把横着的筷子拿起来，又放下，来回两次。"
    $ fv_focus("orion", "neutral")
    orion "教会认条款，不认页脚的油渍。"
    $ fv_focus("syros", "neutral")
    syros "油渍不入账，条款入。"
    "尼基塔斯在南端开了口，慢的，先比了一个碗的比方。"
    $ fv_focus("pyros", "neutral")
    pyros "条款是一只空碗，谁先盛第一勺，谁定味道。"
    $ fv_focus("syros", "neutral")
    syros "第一勺我盛。"
    $ fv_focus("pyros", "neutral")
    pyros "你盛的勺，第三页上见。"
    "迪米特里撕下第二页，折好，塞进第二个陶碗底下。"
    "第二道上来是一碟蒸肉，热气在灯下散开，肉上撒了一层盐粒。"
    "他把碟子推到尼基塔斯面前。"
    $ fv_focus("nereus", "neutral")
    nereus "龙一头，围城十年，佣兵粮道过境三回，账在这儿。"
    $ fv_focus("pyros", "neutral")
    pyros "三回，我记两回。"
    $ fv_focus("nereus", "neutral")
    nereus "第三回走的雾岭下道，你们龙的账房漏记了。"
    $ fv_focus("pyros", "neutral")
    pyros "漏记的那回，米海尔念小字。"
    "米海尔把帖文抽出来，指行从上往下压。"
    $ fv_focus("milos", "neutral")
    milos "第十一行写着，雾岭下道过境，佣兵自行开价，不由海国垫付。"
    $ fv_focus("nereus", "neutral")
    nereus "不由垫付，不等于不记账。"
    $ fv_focus("milos", "neutral")
    milos "第八行写着，凡不由垫付者，不入海国账。"
    "迪米特里的爪尖在案面上敲了两下，把第二碟推回去半寸。"
    $ fv_focus("nereus", "neutral")
    nereus "那就吃第八行。"
    "尼基塔斯揭了碟盖，用爪尖撕了一角肉，嚼得很慢。"
    $ fv_focus("pyros", "neutral")
    pyros "盐重了，海国的账和海国的盐一样，都压秤。"
    "他咽下去，把碟盖重新扣上。"
    pyros "这一页我认一半，另一半记在龙的账上，我认。"
    $ fv_focus("nereus", "neutral")
    nereus "龙自认的那一半，簿上两行。"
    $ fv_focus("pyros", "neutral")
    pyros "两行就两行，一行也别并。"
    "迪米特里在案边的簿子上划了一道，划完把笔搁在砚沿。"
    $ fv_focus("syros", "serious")
    "科斯塔斯把第三页从迪米特里手边抽出来，翻到页脚。"
    "页脚一行小字，墨色比正文淡，是后补的。"
    $ fv_focus("syros", "neutral")
    syros "第三页页脚，谁补的行。"
    $ fv_focus("nereus", "neutral")
    nereus "港上抄账时补的，原账里这行被水洇了。"
    $ fv_focus("syros", "neutral")
    syros "洇掉的字不算数。"
    $ fv_focus("nereus", "neutral")
    nereus "洇掉的字，海国底档里有留底。"
    "米海尔凑过去，尾巴压住袍角，眯眼看那行淡墨。"
    $ fv_focus("milos", "neutral")
    milos "这行写着，第三愿墨线当日，七舰沉海，船账对销。"
    $ fv_focus("syros", "neutral")
    syros "对销两个字，划掉。"
    $ fv_focus("nereus", "neutral")
    nereus "划掉可以，第七页留个位置，补回来。"
    $ fv_focus("syros", "neutral")
    syros "第七页是我的，位置不给。"
    $ fv_focus("nereus", "neutral")
    nereus "不给位置，这一笔挂账。"
    $ fv_focus("syros", "neutral")
    syros "挂账就挂账，我算过，挂得住。"
    "科斯塔斯把那行字用笔圈了，圈完把页放回迪米特里手边。"
    "圈墨未干，他把页角翻起压了一下，指垫上沾了半点。"
    "迪米特里把第三页折好，塞进第三个陶碗底下，伙役端上来一碟腌菜。"
    $ fv_focus("nereus", "neutral")
    nereus "第三道，腌菜，压鱼的腥。"
    "腌菜推到米海尔面前，他没动筷，先把碟沿转正。"
    $ fv_focus("milos", "neutral")
    milos "先读小字，再动筷。"
    "他借着灯把垫纸的边角看了一遍，看完才夹了一筷子。"
    milos "第三页有补行，记账留痕，书记官认这一笔。"
    $ fv_focus("syros", "neutral")
    syros "你认的是行，不是对销。"
    $ fv_focus("milos", "neutral")
    milos "对销两个字被你圈掉了，我认圈。"
    "他把腌菜咽下去，把碟子推回案心。"
    "第四页撕下来的时候，麻绳另一道扣松了，迪米特里顺手把它紧了紧。"
    "第四道是一屉面，屉布掀开，热气糊了半案灯。"
    $ fv_focus("nereus", "neutral")
    nereus "第四页，佣兵粮册。"
    "他把屉推到马科斯面前，屉底垫着折成四折的第四页。"
    $ fv_focus("thrax", "neutral")
    thrax "粮册上的价，我认三成。"
    $ fv_focus("nereus", "neutral")
    nereus "三成，剩下七成呢。"
    $ fv_focus("thrax", "neutral")
    thrax "剩下七成，另有两份雇佣契抵着，雇主开价的那些。"
    $ fv_focus("nereus", "neutral")
    nereus "雇佣契的雇主，名字空着。"
    $ fv_focus("thrax", "neutral")
    thrax "空着的名字，付账的时候会填。"
    "马科斯揭了一角面，蘸了碟里的醋，吃完把筷子搁在屉沿。"
    thrax "面是我吃的，价是我认的，账别记到别人头上。"
    "迪米特里在簿上划一道，比前两道都短。"
    $ fv_focus("nereus", "neutral")
    nereus "短的那道，认三成的记号。"
    $ fv_focus("thrax", "neutral")
    thrax "记号短，钱不少，三成归三成。"
    $ fv_focus("syros", "neutral")
    syros "雇佣契的事，谁的账。"
    $ fv_focus("thrax", "neutral")
    thrax "谁的账都行，反正不是席上这七方的。"
    "科斯塔斯没再问，把那三个字记进了自己袖底的册页。"
    "第五页撕下来之前，帕夫洛斯伸手拦了一下。"
    "他的右爪按在页角，按了一息，收回去了。"
    $ fv_focus("dorus", "neutral")
    dorus "这一页，先念再撕。"
    $ fv_focus("nereus", "neutral")
    nereus "狼犬的旧例，念了撕得慢些。"
    $ fv_focus("dorus", "neutral")
    dorus "那时候的规矩是，账吃到第三页，就该让客人看看主人的家底。"
    $ fv_focus("syros", "neutral")
    syros "家底在第七席。"
    $ fv_focus("dorus", "neutral")
    dorus "第七席空着，家底就只有一句话。"
    "他闭眼，停了很久才开口。"
    dorus "每个召唤者都以为自己例外。"
    "科斯塔斯把契约匣抱得更紧，匣面七道环硌着小臂。"
    $ fv_focus("syros", "neutral")
    syros "前辈的臂，就是例外的价钱。"
    $ fv_focus("dorus", "neutral")
    dorus "价钱我自己付的，你付不付，第七页见。"
    "他把盏环转回来，盏里没倒酒，空盏在灯下泛着刻痕的边。"
    dorus "那时候的规矩还有一条，空盏不敬人。"
    $ fv_focus("syros", "neutral")
    syros "今晚七盏里，先空一盏。"
    $ fv_focus("dorus", "neutral")
    dorus "空给谁。"
    $ fv_focus("syros", "neutral")
    syros "空给席。"
    "帕夫洛斯没再问，把空盏往案心挪了半寸。"
    "第五页折好，塞进第五个陶碗底下，端上来一盘豆，浇了一勺肉汁，汁凉了结了皮。"
    $ fv_focus("nereus", "neutral")
    nereus "第五道，豆，压秤的菜。"
    "他把盘推到帕夫洛斯面前。"
    nereus "狼犬那一头，记的是旧例的账。"
    $ fv_focus("dorus", "neutral")
    dorus "旧例的账，教会替我付过一半。"
    $ fv_focus("orion", "neutral")
    orion "本王付的是抚恤，不是账。"
    $ fv_focus("dorus", "neutral")
    dorus "抚恤落进册子，就算作账上的一笔。"
    "圣王的爪停在筷子上，绶带的褶又起了一道。"
    "他抬手把那道褶抚平，才重新拿筷。"
    $ fv_focus("orion", "neutral")
    orion "这一页，本王代吃。"
    "圣王夹了一颗豆，放进盏里，嚼得很慢，把筷子横在盏沿。"
    $ fv_focus("nereus", "neutral")
    nereus "代吃认代付，狼犬的旧例记教会一半。"
    "帕夫洛斯没拦，把盏往圣王那边挪了半寸。"
    $ fv_focus("dorus", "neutral")
    dorus "那时候的规矩是，代付要当席说清。"
    $ fv_focus("orion", "neutral")
    orion "说清了，本王说了。"
    "迪米特里在簿上划了一道，这一道划到一半停了笔。"
    $ fv_focus("nereus", "neutral")
    nereus "第六页之前，把秤摆正。"
    "他起身把金秤往案心挪了挪，秤砣的空口转回朝天的方向。"
    $ fv_focus("milos", "neutral")
    "米海尔把七份席帖的副帖收拢，按席次排齐，压在案角。"
    milos "第六页是最后一页，吃之前，把规矩重读一遍。"
    milos "第十四行写着，一席虚待，虚待之席不得易主。"
    $ fv_focus("nereus", "neutral")
    nereus "不得易主，没说不得换息。"
    $ fv_focus("milos", "neutral")
    milos "第十六行写着，换息以自愿为限。"
    $ fv_focus("nereus", "neutral")
    nereus "那就问自愿的人。"
    "他撕下第六页，折好，塞进第六个陶碗底下。"
    "第六道上来是一只烤禽，皮色发亮，禽腹里塞了一把谷。"
    "他把盘推到长案中间，转了半圈，让禽头对着第七席。"
    nereus "第六道，禽。六页吃齐，只剩第七。"
    "尼基塔斯用爪尖把禽头拨回原向，拨得很轻。"
    $ fv_focus("pyros", "neutral")
    pyros "禽头不对客。"
    $ fv_focus("nereus", "neutral")
    nereus "对的是空席，不是客。"
    $ fv_focus("pyros", "neutral")
    pyros "空席也不是菜。"
    "他没动筷，竖瞳在秤砣上停了一息。"
    pyros "第六页写的是谁。"
    $ fv_focus("nereus", "neutral")
    nereus "写的是龙。"
    $ fv_focus("pyros", "neutral")
    pyros "龙自家的账，龙自认。"
    "他揭下一块禽皮，放进盏里，吃完把盖回上。"
    pyros "吃是吃，认是认，两样分开。"
    $ fv_focus("nereus", "neutral")
    nereus "分开记，簿上两行。"
    "他在簿上并排划了两道，一道长一道短。"
    "尼科斯站在第六位后头，从案侧看过去，胸口那片旧伤挨着案沿压了一下。"
    "他往后退了半步，退出的空当正好让开米海尔的尾巴。"
    $ fv_focus("nestor", "neutral")
    nestor "书记官，第六页有没有我的行。"
    $ fv_focus("milos", "neutral")
    milos "没有，你的账在第十九夜，不在今晚。"
    $ fv_focus("nestor", "neutral")
    nestor "第十九夜的账，撕过一回。"
    "米海尔的爪在副帖上停了一息，袖口往案沿压低了一寸。"
    $ fv_focus("milos", "neutral")
    milos "撕过的，帖上不记。"
    $ fv_focus("nestor", "neutral")
    nestor "撕过的纸，总有一角没烧净。"
    $ fv_focus("milos", "neutral")
    milos "尼科斯的记性，比纸结实。"
    "科斯塔斯的视线落在那只压低的袖口上，落了两息，移开。"
    "迪米特里的视线转过来，落在科斯塔斯身上。"
    $ fv_focus("nereus", "neutral")
    nereus "狐国算吏，第七席空着，空一晚是一晚的利息。"
    nereus "把席让给我，减三成息。"
    "长案上安静下来，七盏灯的火苗一齐立直了。"
    "尼科斯的爪按在第七把椅子的椅背上，半个狐字在他掌垫底下。"
    $ fv_focus("nestor", "neutral")
    nestor "这席谁也不许坐。"
    $ fv_focus("nereus", "neutral")
    nereus "尼科斯的嘴快过他的剑。"
    $ fv_focus("pyros", "neutral")
    pyros "债主的话慢过他的秤。"
    "迪米特里把金秤往科斯塔斯面前推了半掌。"
    $ fv_focus("nereus", "neutral")
    nereus "减三成，秤上见字。"
    $ fv_focus("thrax", "neutral")
    thrax "三成息，按围城的粮价折，是一季的口粮。"
    $ fv_focus("syros", "neutral")
    syros "口粮折得出来，席折不出来。"
    $ fv_focus("thrax", "neutral")
    thrax "那我就没话了，筷子等你。"
    "他把筷子重新拿起来，悬着。"
    "帕夫洛斯的空袖在案沿搭着，搭的位置正对着秤。"
    $ fv_focus("dorus", "neutral")
    dorus "空椅换息，那时候也有过一回。"
    dorus "换的那一城，后来连名字都换了。"
    $ fv_focus("nereus", "neutral")
    nereus "旧例进不了今晚的账。"
    $ fv_focus("dorus", "neutral")
    dorus "今晚的账，是旧例填的。"
    "塞奥多罗斯在北端开了口，一句一句走仪式腔。"
    $ fv_focus("orion", "neutral")
    orion "虚待之席，教会不置可否。"
    $ fv_focus("milos", "neutral")
    milos "可否写进帖，不写进嘴。"
    "圣王的爪指在案沿敲了一下，没再开口。"
    "科斯塔斯的爪按在契约匣的扣上，扣鼻内侧两块磨出的指痕贴着掌垫。"
    # 回读：ch19 挡身 / 未动的反应在此被席间人记起（两条路径可见不同一句）
    # ROUND3 recall-flag_ch19_A_扑上去以身挡
    if flag_ch19_A_扑上去以身挡:
        "那一夜他扑上去挡过，席间有人往他这边看了一眼，记得这一桩。"
    elif flag_ch19_C_站着没动看米:
        "那一夜他站着没动，席间没人提，他自己把爪从匣扣上挪开半寸。"
    # 回读（场景级）：ch19 撕约当夜残片的去向，案面与手中物可见差别
    if flag_ch19_B_喝止尼基塔斯:
        "那半片撕口残片另封在小纸袋里，搁在案角，袋口压着放大镜。"
    elif flag_ch19_C_站着没动看米:
        "残片已被米海尔袖进墨囊，案面上不留纸片，只余一点墨痕。"
    if wire_auto:
        $ flag_ch22_A_当席重申保国 = True
    else:
        menu:
            "当席重申保国优先":
                $ flag_ch22_A_当席重申保国 = True
                jump vn5_ch22_a
            "把空席让给债主换减息":
                $ flag_ch22_B_把空席让给债 = True
                jump vn5_ch22_b
            "敬龙头一盏":
                $ flag_ch22_C_敬龙头一盏 = True
                jump vn5_ch22_c
    jump vn5_ch23

label vn5_ch22_a:
    $ flag_ch22_A_当席重申保国 = True
    # 草稿旧句法转写回填（r2/A/ch22.md · 甲）：原意与原物象保留，事件未改
    syros "狐国这席，谁也不许坐。"
    syros "息一分不减，账一分不添。"
    "他把契约匣从怀里放到主案上，匣面七道环朝外。"
    syros "我算过，三成息换一面椅背，不划算。"
    nereus "不划算的账，海国见过。"
    nereus "那第七页照原数，吃到最后一笔。"
    syros "照原数，我接着。"
    "他把匣扣错开半分角度，重新合上，抱回怀里。"
    "尼基塔斯的竖瞳从秤上移开，落到匣面的七道环上。"
    pyros "环朝外，是把账亮给人看。"
    syros "账不怕看，席不怕空。"
    "尼科斯的爪从椅背上收回来，在科斯塔斯肩上按了一下。"
    nestor "科斯塔斯，说得好。"
    "马科斯把悬着的筷子放下了，横在屉沿上。"
    thrax "价谈崩了，面还热着，我先吃。"
    "他揭了半块面吃完，把屉布重新盖好。"
    "迪米特里在簿上把最后一道划完，簿上六道齐了。"
    nereus "保国的字，帖上没这一条。"
    syros "帖上没有的，我口中落了三遍，三遍就是条款。"
    milos "第六行以外，口头的行，不入帖。"
    syros "不入帖，入席。今晚在座的都听了，听了就算证。"
    "帕夫洛斯把空盏往案心又挪了半寸，挪完点了头。"
    dorus "证，我算一份。"
    jump vn5_ch23

label vn5_ch22_b:
    $ flag_ch22_B_把空席让给债 = True
    jump vn5_ch23

label vn5_ch22_c:
    $ flag_ch22_C_敬龙头一盏 = True
    # 草稿旧句法转写回填（r2/A/ch22.md · 丙）：原意与原物象保留，事件未改
    "科斯塔斯取过刻环酒盏，从坛里舀了一盏酒，绕到长案南端。"
    syros "龙头，一盏。"
    "尼基塔斯接盏，竖瞳缩了一下，把酒转了半圈才饮。"
    pyros "盏环朝我，这盏算敬。"
    syros "算敬，不算账。"
    pyros "不算账的酒，龙巢里存了三代没人敬过。"
    "他把空盏放回案上，盏环对着科斯塔斯的方向。"
    pyros "第七页我替你压秤。"
    syros "压秤的话，落字才算。"
    pyros "龙的话就是字，落不落纸一样。"
    "迪米特里的爪尖在簿子上点了点。"
    nereus "敬酒入不入账。"
    pyros "不入账的，才轮到你急。"
    "圣王在北端看着那盏酒的位置，绶带的褶没再动。"
    orion "盏环有七，敬了一盏，剩六盏。"
    syros "剩六盏，等席散再论。"
    "马科斯把悬着的筷子放下了，肩转回原位。"
    thrax "酒过三巡的话我没听过，酒过一巡的话我听见了。"
    "尼科斯在第六位后头站直了，掌垫离开椅背。"
    nestor "科斯塔斯，这盏我看着你敬的。"
    "尼基塔斯把翼收拢半寸，冷灰混热铁的气味往南端沉了沉。"
    jump vn5_ch23

# ---------- Ch23 ----------
label vn5_ch23:
    $ fv_bgm("investigate")
    scene bg vn5_014
    # CG: cg_vn5_ch23_01
    $ fv_focus("syros", "neutral")
    "旧宴厅的七盏壁灯只点了靠门的两盏，长案横在厅心，案面留着白日宴席的油痕。"
    call vn5_cg_mount_cg23  # CG 挂载: cg23
    "案角立着一块菜牌，上头一行字：七道。第七道：无。"
    "厅侧的檐柜算半个账房，油灯压到半亮，灯芯结了个黑花。"
    "科斯塔斯坐在檐柜后，把契约匣抱在胸前，指尖搭在匣盖的铜扣上。"
    "檐外更梆敲过二更，街面上的水洼映着灯，一条一条晃。"
    "门帘掀开，夜风先进来，灯焰伏低了一息。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯赤足踏过门槛，长尾扫过地面，鳞缘蹭起一点灰。"
    "他在檐柜三步外停住，鼻端先动了动，才抬眼。"
    "厅柱的暗影里斜靠着一根木杖，杖头有一段燎黑的旧痕，他进门时视线在那上头停了半息。"
    pyros "灯油换了，掺了松脂，你们城里近来连油都省。"
    "科斯塔斯把匣子又拢紧半寸，尾巴垂着，尾尖白毛扫到柜腿。"
    $ fv_focus("syros", "neutral")
    syros "账还没核完，你这个时候来，接不上。"
    $ fv_focus("pyros", "serious")
    pyros "我不看账，我只看你。"
    "尼基塔斯把爪收进袍袖，慢慢踱近，金眼在灯下压成两道竖线。"
    "他停在一臂之外，视线落在科斯塔斯左耳那半边烧缺上。"
    $ fv_focus("pyros", "confident")
    pyros "眼下这几道纹，比前夜深了一线，是账上利滚利的记号。"
    $ fv_focus("syros", "serious")
    syros "我算过，还接得住。"
    "科斯塔斯说完抿了下嘴，才把声音续上。"
    $ fv_focus("syros", "neutral")
    syros "契约的期限、反噬的折算、城仓三本的尾数，我都排好了。"
    "尼基塔斯不接话，凑近檐柜，鼻端悬在那把旧木勺上方。"
    "勺柄磨得发亮，勺心里还留着半干的药渣气味。"
    $ fv_focus("pyros", "neutral")
    pyros "药是苦的，熬药的人手抖，勺沿磕了三处。"
    "科斯塔斯伸手把木勺抢回怀里，和匣子叠在一起抱着。"
    $ fv_focus("syros", "neutral")
    syros "那是我的东西。"
    $ fv_focus("pyros", "neutral")
    pyros "我知道是你的，所以我要谈的也是你的。"
    "门帘又动了一下，沉重的脚步声压进来。"
    $ fv_focus("orion", "neutral")
    "塞奥多罗斯立在帘侧，白金圣甲映着灯，绶带垂得笔直。"
    "他的权杖点在门槛内侧，没有再进一步。"
    orion "深夜到账房来，龙，教会需要知道你的来意。"
    "尼基塔斯没有回头，尾巴尖在地面划了半圈。"
    $ fv_focus("pyros", "neutral")
    pyros "圣王来得巧，我正要说给召唤者听，你可以一起记档。"
    "他转回科斯塔斯，放慢了每个字。"
    pyros "我带你走，出这座城，出这道契约的管界。"
    $ fv_focus("syros", "serious")
    "科斯塔斯抱匣的爪收紧，指节下的毛压出一圈白痕。"
    $ fv_focus("syros", "neutral")
    syros "带我去哪，代价记在谁的账上。"
    $ fv_focus("pyros", "neutral")
    pyros "记在我账上，只此一笔，三代以内不向你追偿。"
    $ fv_focus("syros", "neutral")
    syros "你从不做亏本的生意。"
    $ fv_focus("pyros", "neutral")
    pyros "我做的生意里，这一笔最便宜。"
    $ fv_focus("syros", "neutral")
    syros "便宜的价，我在簿子上见得多。簿子后头附的那一页，从来另算。"
    $ fv_focus("pyros", "neutral")
    pyros "科斯塔斯，这次没有附页。条件只有一条，狐国灭籍，你随我走。"
    "科斯塔斯抱着匣子退了半步，椅腿在石地上刮出一道短响。"
    $ fv_focus("syros", "neutral")
    syros "吃完这一个国，就没有我的来处了。"
    syros "户册头一页写着旧册第一人的名字，粮册第一笔记着上代人领的种。"
    syros "名籍烧了，我算出来的每一个数，都成了没有出处的数。"
    "尼基塔斯的竖瞳在灯下放宽了一线，又收回去。"
    $ fv_focus("pyros", "neutral")
    pyros "来处是可以誊的。我巢里的架子上，空格比你城里的户册还多。"
    "塞奥多罗斯把权杖挪到身前，横在两人之间的高度。"
    $ fv_focus("orion", "serious")
    orion "召唤者是教会册上的人，册未销，人不归你。"
    $ fv_focus("orion", "confident")
    orion "若龙执意索人，教会可以作保，以圣印担保算吏留城。"
    "迪米特里的声音从帘外递进来，慢，字字落得实。"
    $ fv_focus("nereus", "neutral")
    "迪米特里掀帘而入，金链碰着甲片响了一声。"
    nereus "海国也可以作保。保单落我账上，利钱另起一行。"
    "尼基塔斯这才侧过脸，金眼先落在塞奥多罗斯的权杖，再落到迪米特里的秤。"
    $ fv_focus("pyros", "neutral")
    pyros "两份保单，一份压着圣印，一份压着利钱。都不如我这一份干净。"
    pyros "兑付期，在他出城那一步，落到我爪里就算交割。"
    "科斯塔斯把木勺和匣子一起抱得更紧，下巴压在匣盖上。"
    $ fv_focus("syros", "neutral")
    syros "城仓的账没销，配给簿今晚还有一批要点。"
    syros "我走了，明早领粮的人站在这柜前，谁来报数。"
    $ fv_focus("pyros", "neutral")
    pyros "科斯塔斯，我在问的不是仓。"
    "灯焰又被风压低，科斯塔斯眼下那几道纹在半亮里显出深浅。"
    "他把页脚的墨点按下去，才抬起眼。"
    $ fv_focus("syros", "neutral")
    syros "给我到天亮，我把三本账核完，销了尾数，再答你。"
    "尼基塔斯看着那枚墨点，慢慢把爪从袖里收回袍侧。"
    $ fv_focus("pyros", "neutral")
    pyros "天亮，我等到梆子响第五下。"
    "迪米特里把金秤往檐柜正中挪了半掌，秤砣对着科斯塔斯。"
    "塞奥多罗斯抚平绶带上一道褶，权杖退回身侧，立在原地没有走。"
    "科斯塔斯重新摊开账册，蘸墨，笔尖悬在页脚上方没有落下。"
    $ fv_focus("syros", "neutral")
    "核账挪到了长案上，四把椅子只坐了三个人，靠北那一把空着。"
    "空椅的椅背有一道新刻的字，刻到一半停了笔，只留半个起笔的刻口。"
    "灯芯结了花，科斯塔斯用指甲掐掉，火苗重新立直。"
    "他翻到配给簿最末一页，页脚留着三个空格。"
    syros "箭册的尾数我记在另外一册，你们谁也别动这张桌子。"
    $ fv_focus("nereus", "neutral")
    "迪米特里用爪尖把账本掀过一页，页面上没有沾一点墨。"
    $ fv_focus("nereus", "serious")
    nereus "尾数放到秤上，我认。空格放到秤上，我也得认。"
    $ fv_focus("syros", "neutral")
    syros "空格是留给天亮的，债主先生。"
    "迪米特里笑了一下，唇先动，眼后动。"
    $ fv_focus("nereus", "confident")
    nereus "狐国算吏连留白都算成账，难怪撑到第九年。"
    $ fv_focus("orion", "neutral")
    "塞奥多罗斯的手指按在圣徽上，没有按下去。"
    orion "教会需要的是一个数目，不是一个天亮。"
    "科斯塔斯把契约匣往怀里收紧了半寸，匣角压着配给簿的边。"
    $ fv_focus("syros", "neutral")
    syros "数目接得上接不上，得先核完。核不完的数目，签了也是废纸。"
    "他低头核箭册，笔尖从上到下走了一遍，在两个数之间停住。"
    syros "南墙那批，账上是四百二十支，簿上是四百一十七。"
    "他翻回前一页，又翻回来，手指压着那行字。"
    syros "差三支。我算过，那三支折在换防那夜，签收的人死了。"
    "案沿靠门那一侧有一块旧烙印，颜色比木头深，是一个空袖常年搭在案上留下的。"
    "科斯塔斯的笔绕开那块印走，没有看第二眼。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯先闻了闻空气，才开口，声音压得很慢。"
    pyros "死了的人不认账，活着的账房替他认，这像一锅回炉的冷粥，热是热了，米还是那年的米。"
    $ fv_focus("syros", "neutral")
    syros "冷粥也是粥，喝下去能活人。"
    "科斯塔斯在页脚按了一个墨点，接着核下一行。"
    "桌上摊着一张国境图，边角卷起，压在迪米特里的账本底下。"
    "图角有一处焦痕，去年冬天被灶膛的火星燎的。"
    "尼基塔斯的爪尖把账本挪开半寸，图从底下露出大半。"
    "爪尖落在图最北的一道山口上，顺着墨线往南走。"
    "走得极慢，鳞甲的旧裂纹在灯下随着爪移动一节一节亮。"
    "第一道河，爪尖停了半息。"
    "第二道河，科斯塔斯的笔停了，墨在纸上洇开一个小点。"
    "爪尖继续往南，过仓城，过盐道，过围城那九年的粮线。"
    "科斯塔斯的尾巴垂着，尾尖那点白压在椅子腿上，一动不动。"
    "爪尖走到图最南边的海角，停住，抬起来。"
    "尼基塔斯抬眼，金瞳竖着，看着科斯塔斯。"
    $ fv_focus("pyros", "neutral")
    pyros "科斯塔斯，这条线，我从北划到南，没有一处要你点头。"
    "科斯塔斯抿了下嘴，才出声。"
    $ fv_focus("syros", "neutral")
    syros "我知道。"
    "他放下笔，把配给簿合上，压在箭册上，两册对齐。"
    syros "销账要有凭据，划线也要有。你的凭据不在纸上，在我答不答。"
    $ fv_focus("nereus", "neutral")
    "迪米特里的爪尖停在账本上，没有翻页。"
    nereus "这话放到秤上，一头是龙，一头是狐国最后一位算吏。"
    $ fv_focus("orion", "neutral")
    "塞奥多罗斯把权杖往身侧收了半寸，白鬃纹丝不动。"
    orion "本王在等一个答复，教会也在此线以南。"
    "科斯塔斯伸手，把国境图从桌角整张抽走。"
    "他把图铺在契约匣盖上，对折，再对折，折痕压得很实。"
    "折好的图塞进契约匣侧层的缝里，匣盖合上，锁扣按下去。"
    "他把匣子重新抱回胸前，双臂环着，指节抵在锁扣上。"
    $ fv_focus("syros", "neutral")
    syros "图在我匣里。梆子第五下之前，谁也别想再摊开它。"
    "灯焰直了一直，尼基塔斯的竖瞳缩成一线，又慢慢放宽。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯把爪收进袍袖，尾尖在地板上拖过半圈。"
    pyros "折图的手很稳，可惜纸味已经散出来了，烧过一角的纸。"
    "科斯塔斯的下巴压低了一寸，匣子往怀里又收紧半分。"
    $ fv_focus("syros", "neutral")
    syros "纸是城仓的旧图，烧角是去年冬天燎的，与你无关。"
    $ fv_focus("pyros", "neutral")
    pyros "无关的东西，你不会抱着不撒手。"
    "迪米特里把金秤往长案正中推了推，秤砣转向科斯塔斯一侧。"
    $ fv_focus("nereus", "neutral")
    nereus "狐国算吏，放到秤上称一称。图值多少，人值多少，分开放。"
    $ fv_focus("syros", "neutral")
    syros "匣子不称。我算过，匣里的东西折成现银，接不上你开的价。"
    $ fv_focus("nereus", "neutral")
    nereus "接不上，就分期。先付图，人留下押三年。"
    "科斯塔斯抿了下嘴，才开口。"
    $ fv_focus("syros", "neutral")
    syros "人押给海国，城仓的账明年春天对不上，教会的赦令也接不上。"
    "他的手指按在圣徽上，声音压得很低。"
    $ fv_focus("orion", "neutral")
    orion "教会需要配给簿继续翻页，不需要算吏被押去海边。"
    $ fv_focus("nereus", "neutral")
    nereus "圣王，页数是您的需求，价是我的。秤上只认一个砝码。"
    "尼基塔斯凑近长案，鼻端悬在折起的匣盖上停了一息。"
    $ fv_focus("pyros", "neutral")
    pyros "闻得到墨，闻得到锁扣的铜，还闻到一点烟。城里昨夜烧过粮册。"
    "科斯塔斯的耳朵贴向脑后，左耳缺角处露出皮肉的颜色。"
    $ fv_focus("syros", "neutral")
    syros "烧的是错页。数目我抄了双份，一份在我脑子里。"
    $ fv_focus("pyros", "neutral")
    pyros "脑子会死，纸会烧，我两样都见过。"
    "迪米特里用爪尖翻开自己的账本第一页，页页不沾墨。"
    $ fv_focus("nereus", "neutral")
    nereus "龙，你的债在这册第三行，九年的利还没结。别添乱。"
    $ fv_focus("pyros", "neutral")
    pyros "我知道我欠多少。我更知道这城里欠我多少。"
    "他把袍袖里的爪抽出来，指节抵着案沿，慢慢敲了两下。"
    pyros "科斯塔斯，旧册上承下来的账我也记着。旧册第一人借的，上代人续的。"
    $ fv_focus("syros", "neutral")
    syros "我接的账我认，销账的日子我记在本子上。"
    $ fv_focus("pyros", "neutral")
    pyros "本子在匣里，匣在你怀里，你把自己也锁进去了。"
    "灯焰又晃了一下，科斯塔斯的反噬纹在眼下颜色深了一层。"
    $ fv_focus("syros", "neutral")
    syros "锁着总比摊开强。摊开你们三个就要分。"
    "塞奥多罗斯抚平绶带的褶，权杖在身侧立直。"
    $ fv_focus("orion", "neutral")
    orion "教会所要的，只有配给簿的空白页，用来誊录赦免名录。"
    $ fv_focus("nereus", "neutral")
    nereus "空白页归您，铜锁和匣底归我，这叫分。"
    $ fv_focus("pyros", "neutral")
    pyros "你们分得很快，快得像没腌透的肉就急着下刀。"
    "迪米特里笑了一下，唇先动，眼后动，秤星落向左盘。"
    $ fv_focus("nereus", "neutral")
    nereus "龙，先报你的价，再挑拣。秤上没有第三个人的位置。"
    "尼基塔斯的竖瞳放宽，金色的眼底映着灯焰，不映任何人的脸。"
    $ fv_focus("pyros", "neutral")
    pyros "我早报过了，在你们进门之前就报过。"
    "他把尾尖从案边收回，绕过契约匣落地的那条线，慢了一拍又停住。"
    pyros "折痕压得太实的地方，往往就是最不想让人看的那一行。"
    "科斯塔斯的指节抵在锁扣上，指腹把铜扣的凉意焐热了。"
    $ fv_focus("syros", "neutral")
    syros "梆子还没敲第五下。你要看，就等第五下之后。"
    $ fv_focus("pyros", "neutral")
    pyros "我不看图。图上的国界一年一改，我记的东西不变。"
    "塞奥多罗斯抬手，止住迪米特里正要翻页的爪。"
    $ fv_focus("orion", "neutral")
    orion "本王在此线以南，龙，你的答复呢。"
    $ fv_focus("pyros", "neutral")
    pyros "我的答复从第一年起就没改过口。"
    "竖瞳缩成一线，再一点点放宽，腹甲的金色在袍襟下压着不动。"
    pyros "我可以只吃这一个国家。"
    $ fv_focus("pyros", "neutral")
    $ fv_focus("syros", "serious")
    $ fv_focus("orion", "neutral")
    $ fv_focus("nereus", "neutral")
    "长案上的烛火矮了半截，灯芯结出一粒黑花，没人去剪。"
    "迪米特里把金秤往案心推了半寸，秤砣正对着尼基塔斯的爪尖。"
    nereus "只吃一个国。这话放到秤上，是七成债勾三成债。"
    nereus "我要剩下三成，龙一。粮船、盐引、港税，一样不能少。"
    "尼基塔斯垂眼看秤星，尾巴尖在袍摆下慢慢扫过地面。"
    $ fv_focus("pyros", "neutral")
    pyros "港税压秤，粮船浮水。你这一秤，星位摆错了。"
    "迪米特里唇先动了，眼后动，爪尖捻起账册新的一页。"
    $ fv_focus("nereus", "neutral")
    nereus "那我换个摆法。围城九年的利息，单算一笔。"
    "科斯塔斯把契约匣抱得更紧，指节压在匣面刻纹上，一下一下摩。"
    $ fv_focus("syros", "neutral")
    syros "利息有簿可查。九年配给簿、箭册、仓耗，都在这匣里。"
    syros "仓耗那三页折过角，你要看，先看仓耗。"
    "匣子推到案心，铜锁扣磕在木面上，没磕出响。"
    "尼基塔斯没有立刻去碰匣子，先凑近，鼻端在旧木勺柄上停了一息。"
    $ fv_focus("pyros", "neutral")
    pyros "勺柄上有仓灰的味道。存粮见底，比你的簿子诚实。"
    "科斯塔斯抿了下嘴，才出声。"
    $ fv_focus("syros", "neutral")
    syros "存粮见底，我核过。第九年冬的粮，只够吃四十一天。"
    syros "四十一天后开城。开城不算降，是把账结清。"
    "塞奥多罗斯的手指按在胸前的圣徽上，绶带垂得笔直，没有一道褶。"
    $ fv_focus("orion", "neutral")
    orion "结清二字，本王不许你替全城说出口。"
    orion "教会需要的是封圣，不是清账。"
    "尼基塔斯翻匣中册子，先抽最上面那本最容易造假的仓簿，爪尖掀页。"
    "页脚一枚墨点，又一枚，第三页缺了墨点。"
    $ fv_focus("pyros", "neutral")
    pyros "第三页没按墨。狐国算吏，你的手停在哪一夜。"
    "科斯塔斯的耳朵烧缺的那半边动了动，尾尖白毛扫到自己脚背。"
    $ fv_focus("syros", "neutral")
    syros "第三夜。梆子敲到第四下，仓门那边有人换班。"
    syros "我没数完，就不按。账没核完的页，不能当核完的账。"
    $ fv_focus("pyros", "neutral")
    pyros "好。缺的那一夜，我替你补数。"
    "竖瞳在烛光里放宽，爪指把那一页抚平，裂了纹的鳞片贴着纸面。"
    pyros "利息照迪米特里的账，仓耗照你的簿，封圣这一项，我不接。"
    "塞奥多罗斯的声音压低了半度，权杖在身侧石地上磕了一下。"
    $ fv_focus("orion", "neutral")
    orion "本王召你来，不是为了听你挑拣。"
    "迪米特里抬爪，掌垫朝外，压住案上的账册。"
    $ fv_focus("nereus", "neutral")
    nereus "圣王，先别判。他挑剩的，才是能落秤的。"
    "迪米特里笑只动唇，秤砣转了个方向，对着科斯塔斯。"
    nereus "狐国算吏。四十一天之后的城门，钥匙握在谁手里。"
    "科斯塔斯看了一眼契约匣的锁扣，又看了一眼案心那杆秤。"
    $ fv_focus("syros", "neutral")
    syros "钥匙没有。锁是我配的。"
    syros "配锁的人死在第八年。这城门现在只认我这一把。"
    "尼基塔斯的爪收回袍袖，袍角底下尾巴摆住了。"
    $ fv_focus("pyros", "neutral")
    pyros "那么秤上还缺一个砝码。塞奥多罗斯，你的圣印借我一用。"
    "权杖的尖在石地上又压下去半寸，烛火晃了一晃。"
    $ fv_focus("orion", "neutral")
    orion "圣印不外借。教会需要的东西，从不出门。"
    $ fv_focus("pyros", "neutral")
    pyros "那就换个吃法。我吃这一个国家，圣印留给你，门锁留给算吏。"
    pyros "我只添一条。九年里替这座城垫进去的，我一分不少地收回来。"
    "科斯塔斯的手指停在墨点旁边，指腹把最后一枚已经干透的墨按实了一分。"
    $ fv_focus("syros", "neutral")
    syros "收回来的数目，得按我的簿算。"
    syros "不许按你记的。你的记法太旧，接不上。"
    "尼基塔斯看着那枚墨点，看了很久，尾巴尖停在袍摆下不再动。"
    $ fv_focus("pyros", "neutral")
    pyros "那就把梆子敲到第五下。第五下之前，我一步不出这道门。"
    "案角的灯芯爆了一下，黑花掉在账册边上，迪米特里用爪尖把它拨开了。"
    "科斯塔斯把契约匣往怀里拉回半寸，锁扣朝上，摆正。"
    $ fv_focus("syros", "neutral")
    syros "第五下还早。先核仓耗第四页。"
    "他的爪在页脚停住，墨点还没落下去。"
    syros "第四页，折角在左下。你自己翻。"
    "尼基塔斯的爪尖落回纸面，掀起了那个折角。"
    "折角下面那行数被虫蛀去半边，只剩一个零头。"
    $ fv_focus("pyros", "neutral")
    pyros "耗到蛀纸上去，这笔算谁的。"
    $ fv_focus("syros", "neutral")
    syros "算我的。页脚有我按的墨点，数目我背得出。"
    "科斯塔斯报了一遍，声音放得很平，报到零头时停了半息。"
    syros "零头是四斗七升。蛀掉的是石数。"
    "尼基塔斯没有立刻接话，先凑近纸面，鼻端离纸一寸，闻了闻。"
    $ fv_focus("pyros", "neutral")
    pyros "墨是新的，比这页其余的墨新。你补过这一行。"
    $ fv_focus("syros", "neutral")
    syros "我补过。原册那半页在围城第二年烧了，我用底簿誊的。"
    "迪米特里的爪尖停在自己账本上，没有翻页。"
    $ fv_focus("nereus", "neutral")
    nereus "誊录记原册毁因，注明年份，放在秤上是能落定的东西。"
    "塞奥多罗斯坐在长案另一端，手指按着胸前的圣徽，没有出声。"
    "灯芯又短了一截，科斯塔斯伸手把它往上挑了挑。"
    $ fv_focus("syros", "neutral")
    syros "仓耗第四页到这里结清。下一项是配给簿，人头的。"
    $ fv_focus("pyros", "neutral")
    pyros "人头册最容易做假，先看它。"
    "科斯塔斯的爪在契约匣上按了一下，才把配给簿推过案面。"
    $ fv_focus("syros", "neutral")
    syros "我算过三遍。城里一口人一天六合，围城最后四十天降到四合。"
    "尼基塔斯翻开配给簿，从最末一页往前翻，反着看的。"
    "他翻到中间某页，竖瞳收窄，把整本转了个方向，推回科斯塔斯面前。"
    $ fv_focus("pyros", "neutral")
    pyros "这一页抄过。别的页墨色沉，这一页浮。"
    "科斯塔斯低头看，尾巴垂下去，尾尖压住了自己的脚。"
    $ fv_focus("syros", "sad")
    syros "……名字没错。数目也没错。是纸换了。"
    $ fv_focus("pyros", "neutral")
    pyros "纸为什么换。"
    $ fv_focus("syros", "neutral")
    syros "原来那页浸了汤。有人把汤碗扣在册子上，我不记得是谁。"
    $ fv_focus("nereus", "neutral")
    nereus "汤碗扣在官册上，这笔糊涂账海国不接。"
    "尼基塔斯把那一页对着灯举起来，纸背透出一圈干掉的汤渍印。"
    $ fv_focus("pyros", "neutral")
    pyros "汤渍的形状我记得，圆的，碗沿有一道豁口。"
    $ fv_focus("syros", "neutral")
    syros "豁口那把碗，早碎了。你也别再记它。"
    $ fv_focus("pyros", "neutral")
    pyros "我记的东西不碎。科斯塔斯，翻页。"
    "科斯塔斯把那一页抚平，接着往下核。核到最后一行，笔停了。"
    $ fv_focus("syros", "neutral")
    syros "人头册总数，对不上户册。差七口。"
    $ fv_focus("orion", "neutral")
    orion "七口人，教会名册上有记录：三口进了施粥册，四口殁在城里。"
    $ fv_focus("nereus", "neutral")
    nereus "殁的四口，抚恤该记谁的账。"
    $ fv_focus("syros", "neutral")
    syros "记我的。配给簿是我签的，少一口，我都签过字。"
    "尼基塔斯合上配给簿，掌垫压在封皮上，压了半息才收回。"
    $ fv_focus("pyros", "neutral")
    pyros "账核到这一步，剩下的话可以说了。"
    "他把契约匣从案心推回科斯塔斯面前，推得很慢，匣底擦着案面响了一路。"
    pyros "科斯塔斯，城是账，国也是账。账可以烧，人不行。"
    pyros "跟我走。狐国入我的籍，你不必再向任何人报数。"
    "科斯塔斯抱着匣子，指节在锁扣上停了很久。"
    $ fv_focus("syros", "neutral")
    syros "你说这话之前，先把图上那条线划完了。"
    $ fv_focus("pyros", "neutral")
    pyros "线是划给你看的。划完了，我才开口。"
    "塞奥多罗斯起身，权杖点地，声音压在教义的下沿。"
    $ fv_focus("orion", "neutral")
    orion "龙索一国之籍，教会不签。本王给召唤者一夜，明早审判厅见。"
    "迪米特里收秤入怀，账本七页叠齐，夹在臂弯里。"
    $ fv_focus("nereus", "neutral")
    nereus "秤我带走，星位留着。天亮前谁改主意，放到秤上再称。"
    "两人先后出门，帘子落下，厅里只剩科斯塔斯和尼基塔斯。"
    $ fv_focus("syros", "serious")
    $ fv_focus("pyros", "neutral")
    "檐外的更梆敲了三下，声音隔着雨后的湿气，闷。"
    pyros "还有两下。你答我之前，我不催。"
    $ fv_focus("syros", "neutral")
    syros "图在我匣里，国在我图里，我也在国里。三样锁在一起。"
    $ fv_focus("pyros", "neutral")
    pyros "那就开一个锁。开哪一个，你挑。"
    "科斯塔斯低头，把契约匣的铜扣按了一下，又松开。"
    if wire_auto:
        $ flag_ch23_A_议狐国改称龙 = True
    else:
        menu:
            "议\\\"狐国改称龙土\\\"":
                $ flag_ch23_A_议狐国改称龙 = True
                jump vn5_ch23_a
            "拒":
                $ flag_ch23_B_拒 = True
                jump vn5_ch23_b
            "拖到明日再议":
                $ flag_ch23_C_拖到明日再议 = True
                jump vn5_ch23_c
    jump vn5_ch24

label vn5_ch23_a:
    # ROUND3 vn5_ch23_a
    $ flag_ch23_A_议狐国改称龙 = True
    "科斯塔斯开了口，议狐国改称龙土，图与国、人三样锁在一起，先开一个锁。"
    "尼基塔斯听见改称的旧议，竖瞳松了一线，尾尖搭回案腿。"
    "他把改称的口径一条条说清，名与图对应，不绕弯子。"
    "旧议这话留在席上，尼基塔斯尾尖在案腿上压了一压。"
    "灯影落在契约匣铜扣上，他按了一下，又松开。"
    "更梆敲到第三下，尼基塔斯说还有两下，等他答完这一桩。"
    jump vn5_ch24
label vn5_ch23_b:
    # ROUND3 vn5_ch23_b
    $ flag_ch23_B_拒 = True
    "科斯塔斯只回了一个拒字，没有把改称的话接下去。"
    "尼基塔斯扫了他一眼，把这句回绝记进旧账，尾尖收了回去。"
    "图仍在匣里，国仍在图里，锁一个都没开。"
    "他把铜扣按死，指节压着，没改口。"
    "席间没人接改称的话，灯芯爆了一声，两人都没出声。"
    "回绝这一句落下，龙的竖瞳停在他脸上，没挪开。"
    jump vn5_ch24
label vn5_ch23_c:
    $ flag_ch23_C_拖到明日再议 = True
    jump vn5_ch24

# ---------- Ch24 ----------
label vn5_ch24:
    $ fv_bgm("memory")
    scene bg vn5_018
    # ROUND3 next-vn5_ch24
    if flag_ch23_A_议狐国改称龙:
        "尼基塔斯对他语气松动，尾尖搭回案腿，改称旧议被记在同一份册上。"
    elif flag_ch23_B_拒:
        "尼基塔斯把回绝记进旧账，尾尖收进灯影，两人之间留着一道没开的锁。"
    $ fv_focus("syros", "neutral")
    "账房里只剩一盏油灯，灯芯结了花。"
    "科斯塔斯把契约匣搁在桌上，掀开匣盖，点上灯。"
    call vn5_cg_mount_cg24  # CG 挂载: cg24
    "他想起上一席席间的站位。"
    "席间狮主教持勺擦过名牌，白狼护卫侧立，龙侍捧匣在后，尼基塔斯探手拦在勺前。"
    "念头收回，账房的油灯还亮着。"
    "他数完今天入账的铜钱，在页脚按了一个墨点。"
    $ fv_focus("pyros", "neutral")
    "门没响，龙已经在门槛里了。"
    "尼基塔斯先侧头闻了闻，尾尖从门缝拖进来，扫过地上的灰。"
    pyros "第九年的灯油，比第八年薄了一半。"
    $ fv_focus("pyros", "serious")
    pyros "像要破产的席面，最后端上来的汤。"
    $ fv_focus("syros", "serious")
    $ fv_focus("syros", "neutral")
    syros "油钱记在杂项第三页，我算过。"
    "科斯塔斯说完把匣子抱回怀里。"
    "尼基塔斯赤足走过地板，爪收进袍袖，停在桌旁。"
    "他伸出爪尖，翻开的正是那本杂项册。"
    $ fv_focus("pyros", "confident")
    pyros "最先造假的，从来是这本。"
    $ fv_focus("syros", "serious")
    syros "页脚的墨点是我按的，一页一个。"
    $ fv_focus("pyros", "neutral")
    pyros "墨点颜色深浅不齐。"
    pyros "前四十页深，后二十页，你按的时候手在抖。"
    "科斯塔斯把手压在册页上，压住了后半本。"
    $ fv_focus("syros", "confident")
    syros "城仓的数目接得上，你查过三次。"
    $ fv_focus("pyros", "neutral")
    pyros "仓里的接得上。"
    pyros "仓外那条街上的，我只查到一半。"
    "灯花爆了一声，科斯塔斯的耳朵压低，烧缺的左耳贴向头侧。"
    $ fv_focus("syros", "neutral")
    syros "哪一半。"
    $ fv_focus("pyros", "neutral")
    pyros "从城仓到配给点，中间要过一座桥。"
    pyros "桥上抬出去的人，册上写的是病死。"
    pyros "病死的数目，和桥板上新换的木料对不上。"
    $ fv_focus("syros", "serious")
    "科斯塔斯呵了口气，抹了抹袖口的铜镜，又看了一眼。"
    $ fv_focus("syros", "neutral")
    syros "桥板换料，是围城后期的事。"
    syros "箭册上记了工料，记我名下。"
    $ fv_focus("pyros", "neutral")
    pyros "我知道。"
    pyros "我要听你说，料从哪个库里出的。"
    "科斯塔斯没答，先把桌上的铜钱重新拢成两堆。"
    "尼基塔斯等他数完，竖瞳在灯下收细。"
    pyros "科斯塔斯。"
    $ fv_focus("syros", "neutral")
    syros "料是从箭册备用的那一库出的，我签的条。"
    syros "签条的时候，城里每天抬出去十一个人。"
    "他把最后三枚铜钱按进第二堆，指尖停在钱上没抬起来。"
    syros "我算过，不签那条，抬出去的是十七个。"
    $ fv_focus("pyros", "neutral")
    pyros "所以这笔账，你记在自己名下。"
    $ fv_focus("syros", "neutral")
    syros "记我名下，销得掉。"
    "尼基塔斯把杂项册合上，推回桌角，动作很慢。"
    $ fv_focus("pyros", "neutral")
    pyros "第九年的账，我今夜就收。"
    $ fv_focus("syros", "serious")
    "科斯塔斯抱紧匣子，抿了下嘴，才把声音压出来。"
    $ fv_focus("syros", "neutral")
    syros "收账之后呢。"
    $ fv_focus("pyros", "neutral")
    pyros "契约走完，我离开这座城。"
    $ fv_focus("syros", "neutral")
    syros "离开以后，城里的账没人对。"
    $ fv_focus("pyros", "neutral")
    pyros "城里的账不归我。"
    "科斯塔斯把匣子往怀里又拢了拢，指节抵着匣盖。"
    $ fv_focus("syros", "neutral")
    syros "那我跟你走。"
    "灯芯又结了一朵花，屋里静了一会儿。"
    "尼基塔斯的尾尖停在半空，没有落回地面。"
    $ fv_focus("pyros", "neutral")
    $ fv_focus("syros", "serious")
    "尼基塔斯的尾尖落回地面，在木板上蹭出一道轻响。"
    $ fv_focus("pyros", "neutral")
    pyros "跟我走，账怎么算。"
    $ fv_focus("syros", "neutral")
    syros "我从第九年的工钱里扣。"
    $ fv_focus("pyros", "neutral")
    pyros "你的工钱抵不了那顿饭。"
    $ fv_focus("syros", "neutral")
    syros "饭钱我另记。"
    "科斯塔斯说得很慢，每个字都从配给簿上抠出来。"
    "他把契约匣从怀里松开一只手，又立刻收回去。"
    syros "我算过。"
    $ fv_focus("pyros", "neutral")
    pyros "你算过什么。"
    $ fv_focus("syros", "neutral")
    syros "路上要吃的东西，接得上接不上。"
    "尼基塔斯凑近半步，鼻端朝科斯塔斯怀里的匣子闻了闻。"
    $ fv_focus("pyros", "neutral")
    pyros "这里面装的不是干粮。"
    $ fv_focus("syros", "neutral")
    syros "是契约。"
    "灯花爆了一下，两个人的影子在墙上叠了又分开。"
    "尼基塔斯退回桌边，用爪尖把桌角的一盏油灯拨正。"
    $ fv_focus("pyros", "neutral")
    pyros "带上它，别的什么都不带。"
    "科斯塔斯的手指在匣盖上停住，指腹压着木纹。"
    $ fv_focus("syros", "neutral")
    syros "册子呢。"
    $ fv_focus("pyros", "neutral")
    pyros "纸留在这座城，账你已经背下来了。"
    $ fv_focus("syros", "neutral")
    syros "背下来的东西会错。"
    $ fv_focus("pyros", "neutral")
    pyros "错的账我认。"
    "科斯塔斯先绷住脸，才敢抬头看那双金眼。"
    $ fv_focus("syros", "neutral")
    syros "你认的账我还没见你赖过。"
    $ fv_focus("pyros", "neutral")
    pyros "所以只带匣子。"
    "契约匣被推过桌角，木头与木板摩擦，声音很长。"
    "匣子在桌沿停住，一角悬空。"
    $ fv_focus("syros", "neutral")
    "科斯塔斯伸手按住悬空的那一角，掌心盖住匣盖。"
    syros "汤勺在里面。"
    syros "勺子不占地方。"
    $ fv_focus("pyros", "neutral")
    pyros "匣扣没扣紧，勺柄露在缝里。"
    "科斯塔斯低头看，木勺的柄确实从匣缝里顶出来半寸。"
    "他伸手去按，勺柄一滑，从缝里整个滑脱出来。"
    "尼基塔斯的长尾在桌腿边绕了半圈，没有出声。"
    "勺子落在桌面上，滚了半圈，停在灯影里。"
    "科斯塔斯把它捡起来，先凑到鼻端闻了闻旧木头的味道，再往怀里塞。"
    "尼基塔斯的爪从袍袖里伸出来，托住他的手腕。"
    "龙爪在勺边挡了一下，勺沿蹭落一角旧漆，漆片落在桌面上。"
    pyros "放回匣子里，扣好。"
    "科斯塔斯的爪垫压着勺柄，停了两息。"
    $ fv_focus("syros", "neutral")
    syros "路上没得吃的时候呢。"
    $ fv_focus("pyros", "neutral")
    pyros "路上我捕。"
    $ fv_focus("syros", "neutral")
    syros "你捕的东西分我一半。"
    $ fv_focus("pyros", "neutral")
    pyros "账目均分，写进契约里。"
    "科斯塔斯把汤勺放回匣缝，勺柄朝里，塞到底。"
    "他扣上匣扣，扣了两下才咬合。"
    "尼基塔斯把汤勺从匣缝抽出来，放回他掌心，品评的腔调收了，只动了眼角，没笑出声。"
    "尼基塔斯的爪收回袍袖，指尖在袖口停了一停。"
    pyros "扣好了。"
    $ fv_focus("syros", "neutral")
    syros "扣好了。"
    "匣子重新抱回科斯塔斯胸前，比先前松了些。"
    "匣底夹格压着那枚狗牌，牌面磨得发暖。"
    "米海尔那只放大镜搁在匣角，柄上先读小字四个字，今晚用不上。"
    "蓝围巾叠在门边甲片上，灰蓝色从灯下褪成旧白。"
    "油灯的火苗直了，屋里只剩灯芯的一点响。"
    "灯芯烧到了根，火苗矮下去。"
    "科斯塔斯伸手拢了拢灯罩，火还是灭了。"
    "屋里黑下来，只剩门缝透进来的一条昏黄。"
    "黑暗里先响的是科斯塔斯的抽气声，很短。"
    syros "灯油见底了。"
    $ fv_focus("pyros", "neutral")
    pyros "别急。"
    "黑暗里有袍料擦过木器的声音，很慢。"
    "科斯塔斯把匣子抱得更紧，尾尖扫到了凳腿。"
    $ fv_focus("syros", "neutral")
    syros "我在找火折子。"
    $ fv_focus("pyros", "neutral")
    pyros "先别找。"
    $ fv_focus("syros", "neutral")
    syros "黑着算什么。"
    $ fv_focus("pyros", "neutral")
    pyros "黑着听。"
    "科斯塔斯不说话了，左耳那半缺口朝着门缝的方向。"
    "过了几息，尼基塔斯的声音从屋子另一头过来。"
    pyros "墙根第三块砖后面有响动。"
    $ fv_focus("syros", "neutral")
    syros "老鼠。"
    $ fv_focus("pyros", "neutral")
    pyros "两只，一只走得不匀，腿上有伤。"
    "科斯塔斯在黑暗里按住匣扣，指腹压着铜面。"
    $ fv_focus("syros", "neutral")
    syros "你连这个都记。"
    $ fv_focus("pyros", "neutral")
    pyros "我记听得见的东西。账目要落在实处。"
    "门缝那条昏黄里，浮起一点尘。"
    "科斯塔斯的呼吸放缓了些，怀里的匣子随呼吸起落。"
    $ fv_focus("syros", "neutral")
    syros "灯没了，账怎么看。"
    $ fv_focus("pyros", "neutral")
    pyros "册子在匣里，匣在你怀里。"
    pyros "你怕的是黑，还是怕我看不见你的册子。"
    "科斯塔斯把匣子往胸前又收了半寸。"
    $ fv_focus("syros", "neutral")
    syros "我算过，账目对得上。"
    $ fv_focus("pyros", "neutral")
    pyros "对得上的账不怕黑。"
    "黑暗里，尼基塔斯赤足的爪踩上木地板，声音几乎听不见。"
    "科斯塔斯的尾毛炸开了一瞬，又压平。"
    "一只带热气的爪停在他肩侧的墙面上，没有碰他。"
    pyros "窗棂左上角，刻痕还在。"
    $ fv_focus("syros", "neutral")
    syros "什么刻痕。"
    $ fv_focus("pyros", "neutral")
    pyros "旧年封城时，守夜人刻的记号。"
    "科斯塔斯顺着那爪指的方向望过去，黑暗里什么也看不见。"
    $ fv_focus("syros", "neutral")
    syros "你看得到。"
    $ fv_focus("pyros", "neutral")
    pyros "我看得到。"
    "科斯塔斯停了两息，喉咙里滚出一声短笑。"
    $ fv_focus("syros", "neutral")
    syros "黑屋里跟我讲守夜人的刻痕。"
    $ fv_focus("pyros", "neutral")
    pyros "黑屋里讲得最清。"
    "爪从墙面上收回去，袍袖垂落的声音贴着地板。"
    "科斯塔斯摸到桌沿，指腹沿木纹一路刮过去，找到火折子的陶罐。"
    "他掀盖，抖出火折，吹了两口，一点红亮起来。"
    "红光照见尼基塔斯的脸，金眼竖瞳在暗处张得很开，此刻一点点收窄。"
    pyros "火折要省着用。"
    $ fv_focus("syros", "neutral")
    syros "省到什么时候。"
    $ fv_focus("pyros", "neutral")
    pyros "省到天亮。"
    "科斯塔斯把火折插回陶罐，罐子推到桌角。"
    "他借着那点红，掀开匣盖看了一眼，又合上。"
    $ fv_focus("syros", "neutral")
    syros "勺子还在。"
    "科斯塔斯抬头。"
    syros "你没看。"
    $ fv_focus("pyros", "neutral")
    pyros "我闻见了。"
    "红光晃了一下，科斯塔斯把匣子重新抱正。"
    "墙根第三块砖后面又响了一声，随即静了。"
    "火折的红从陶罐盖缝里漏出一线，落在桌角。"
    "偏室没有灯。"
    $ fv_focus("syros", "serious")
    "陶罐盖缝里的红光又矮了半分。"
    "科斯塔斯把契约匣往怀里挪了挪，左耳朝着墙根。"
    $ fv_focus("syros", "neutral")
    syros "砖后面那个不动了。"
    $ fv_focus("pyros", "neutral")
    pyros "它在听。"
    "黑暗里传来布料擦过桌面的声音。"
    "科斯塔斯没有回头，抿了下嘴，才开口。"
    $ fv_focus("syros", "neutral")
    syros "你坐直一点。"
    $ fv_focus("pyros", "neutral")
    pyros "我坐得很直。"
    "肩背上先亮起一点。"
    "然后是第二点，第三点，沿着旧裂纹的走向排开，一片一片，暗金的光从鳞缝里透出来。"
    "腹甲的金色也亮了，把长尾的轮廓投在地面，一直拖到门边。"
    # CG: cg_vn5_ch24_01
    "偏室里没有灯，光就从他身上来。"
    "科斯塔斯眯起眼，反噬纹在光里显出青灰色。"
    $ fv_focus("syros", "neutral")
    syros "你早能亮。"
    $ fv_focus("pyros", "neutral")
    pyros "早亮费鳞。"
    "科斯塔斯凑近了半步，看那几道旧裂纹，裂纹处光最淡。"
    $ fv_focus("syros", "neutral")
    syros "裂的地方不亮。"
    $ fv_focus("pyros", "neutral")
    pyros "裂的地方在还债。"
    "他抬起爪，掌垫朝上，光在爪尖的甲上凝成一点。"
    pyros "把勺子拿出来。"
    "科斯塔斯抱紧匣子，先没动。"
    $ fv_focus("syros", "neutral")
    syros "你要闻就隔着匣闻。"
    $ fv_focus("pyros", "neutral")
    pyros "隔匣闻是隔靴搔痒，像隔着账本查账。"
    "科斯塔斯抿了下嘴，这次很短。"
    "他掀开匣盖，两指捏着木勺柄，递出去半尺就停住。"
    "尼基塔斯凑近，鼻端几乎贴上勺头，长尾在身后慢慢摆了一下。"
    "光落在勺面上，旧木纹一道一道都看得清。"
    pyros "煎过药。"
    $ fv_focus("syros", "neutral")
    syros "几年前的药。"
    $ fv_focus("pyros", "neutral")
    pyros "九年。"
    "科斯塔斯把勺子收回怀里，合上匣盖，抱正。"
    $ fv_focus("syros", "neutral")
    syros "我算过，九年前那锅药不该有人记得。"
    $ fv_focus("pyros", "neutral")
    pyros "鼻子记性比册子好。"
    "科斯塔斯呵了口气，袖口抹了抹匣面铜扣，凑着鳞光看了一眼。"
    $ fv_focus("syros", "neutral")
    syros "铜扣没花。"
    $ fv_focus("pyros", "neutral")
    pyros "我的光不刮铜。"
    "科斯塔斯在桌边坐下，册子摊开，指头压在页脚。"
    "他核完一行，按个墨点，接着核下一行。"
    "鳞光在纸面上晃，他的手停了一下。"
    $ fv_focus("syros", "neutral")
    syros "光别晃。"
    $ fv_focus("pyros", "neutral")
    pyros "尾在我身上，不归你管。"
    "科斯塔斯把册子往光亮处挪了半寸，接着按墨点。"
    "墙根第三块砖又响了一声。"
    "尼基塔斯的竖瞳缩成一线，头没有转。"
    pyros "数清楚了，两只。"
    $ fv_focus("syros", "neutral")
    syros "两只什么。"
    $ fv_focus("pyros", "neutral")
    pyros "想接你匣子的手。"
    "科斯塔斯把匣子压进桌下，膝盖顶住。"
    $ fv_focus("syros", "neutral")
    syros "接得上接不上，账说了算。"
    $ fv_focus("pyros", "neutral")
    pyros "账在我这儿。"
    $ fv_focus("syros", "neutral")
    syros "册子也在我这儿。"
    "爪收进袍袖，光跟着暗了一半，只余肩背几点。"
    $ fv_focus("pyros", "neutral")
    pyros "那我们各执一册，天亮对数。"
    "科斯塔斯核完最后一行，页脚按下这个时辰的墨点。"
    "陶罐盖缝里的红光彻底灭了。"
    "偏室里只剩肩背那几点暗金，和纸上一个未干的墨点。"
    $ fv_focus("pyros", "neutral")
    "炭盆里添过一次柴，火苗舔着陶罐底。"
    "科斯塔斯从架子上取下两只粗陶碗，碗底还带着水汽。"
    $ fv_focus("syros", "neutral")
    syros "罐里剩的不多，一人一碗，别嫌淡。"
    $ fv_focus("syros", "neutral")
    "他把汤勺抱回怀里，先舀自己那碗，再舀另一碗。"
    "两碗汤面齐平，他核对了一眼，才把另一只推过桌面。"
    "鳞缝里透出的暗金落在两碗汤面上，照得碗沿一圈亮；龙的爪在勺边停了停，没再把勺抽走。"
    $ fv_focus("pyros", "neutral")
    pyros "勺给我。"
    $ fv_focus("syros", "neutral")
    syros "勺是我的。"
    "尼基塔斯伸出爪尖，指了指罐底。"
    $ fv_focus("pyros", "neutral")
    pyros "罐底那层稠的，你留给谁。"
    $ fv_focus("syros", "neutral")
    syros "留给明早。"
    $ fv_focus("pyros", "neutral")
    pyros "明早对完数，这罐就不归你了。"
    "科斯塔斯把勺柄攥紧，勺面朝下扣在碗沿上。"
    $ fv_focus("syros", "neutral")
    syros "先喝。账凉不了，汤会凉。"
    "尼基塔斯端起碗，先凑近闻了一下，没品评，直接喝了一口。"
    "喝完第二口，他把碗放下，指腹在碗沿敲了两下。"
    $ fv_focus("pyros", "neutral")
    pyros "盐下重了。"
    $ fv_focus("syros", "neutral")
    syros "上个月配给册上盐少了一成，我补过账。"
    $ fv_focus("pyros", "neutral")
    pyros "补在纸上，没补进罐里。"
    "科斯塔斯抿了下嘴，才喝自己那碗。"
    $ fv_focus("syros", "neutral")
    syros "配给的盐走东仓，东仓的锁换过三回。"
    $ fv_focus("pyros", "neutral")
    pyros "换锁的人，账上没有。"
    "科斯塔斯的尾巴垂着不动，尾尖白毛扫过桌腿。"
    $ fv_focus("syros", "neutral")
    syros "锁是木匠换的，工钱记在杂项第七页。"
    $ fv_focus("pyros", "neutral")
    pyros "杂项第七页，我翻过，墨色比前页新。"
    "科斯塔斯放下碗，从怀里抽出契约匣，没开，只抱得更紧。"
    $ fv_focus("syros", "neutral")
    syros "墨新是因为返工，返工是因为原页被水泡过。"
    $ fv_focus("pyros", "neutral")
    pyros "水从哪儿来。"
    $ fv_focus("syros", "neutral")
    syros "屋顶漏的，木匠补瓦的工钱在第八页。"
    "尼基塔斯不再问，端起碗把剩下的汤喝完。"
    "他喝的时候竖瞳散开成圆，爪尖收在袍袖里没动。"
    "碗底见了白瓷色，他把碗倒扣回桌面。"
    $ fv_focus("pyros", "neutral")
    pyros "第三碗呢。"
    $ fv_focus("syros", "neutral")
    syros "没有第三碗。"
    $ fv_focus("pyros", "neutral")
    pyros "架子上有三只碗，我数过。"
    "科斯塔斯的耳朵转了一下，缺了半边的左耳压得更低。"
    $ fv_focus("syros", "neutral")
    syros "第三只是旧年城主赏宴用的，摆着好看。"
    $ fv_focus("pyros", "neutral")
    pyros "摆着好看的碗，底上有磨损。"
    "科斯塔斯把空碗摞起来，端去水盆边，背对着桌面。"
    "水声一下一下，他洗得很慢，指腹沿着碗底转圈。"
    $ fv_focus("syros", "neutral")
    syros "磨损是我自己磨的，用坏了三个月才舍得换新的。"
    $ fv_focus("pyros", "neutral")
    pyros "城的算吏，用一只碗用三个月。"
    $ fv_focus("syros", "neutral")
    syros "配给册上第一个人是我，第一个省的也是我。"
    "尼基塔斯把炭盆边的火钳拨了一下，火星贴着罐底散开。"
    $ fv_focus("pyros", "neutral")
    pyros "第九年的账我记得，第一页签的是上代人的名字。"
    "科斯塔斯的手在水里停了半拍，又继续转。"
    $ fv_focus("syros", "neutral")
    syros "上代人的手抖了，那年冬天抖得握不住笔。"
    $ fv_focus("pyros", "neutral")
    pyros "握不住笔的人，签得出旧账不清的账。"
    "科斯塔斯把碗倒扣在架子上晾，两只，不多不少。"
    "他走回桌边坐下，契约匣重新抱进怀里。"
    $ fv_focus("syros", "neutral")
    syros "汤喝完了。"
    "炭盆里最后一块柴塌下去，红光矮了半截。"
    $ fv_focus("pyros", "neutral")
    pyros "天亮前还有两个更次。"
    $ fv_focus("syros", "neutral")
    syros "两个更次，够我把杂项第八页重抄一遍。"
    "科斯塔斯抽出册子，铺平，蘸墨，笔尖悬在纸上没落。"
    "尼基塔斯的长尾从桌边拖过去，鳞片刮着地砖，一声一声。"
    $ fv_focus("pyros", "neutral")
    pyros "抄吧，我看着。"
    "窗外更声过了第一响，科斯塔斯的笔落下去，页脚先按一个墨点。"
    jump vn5_ch25

# ---------- Ch25 ----------
label vn5_ch25:
    $ fv_bgm("dread")
    scene bg vn5_011
    # CG: cg_vn5_ch25_01
    $ fv_focus("syros", "serious")
    $ fv_focus("milos", "neutral")
    "账房里点了一盏油灯，契皮摊在桌面正中。"
    call vn5_cg_mount_cg25  # CG 挂载: cg25
    "七盏酒沿桌沿排成半圈，焰苗压得很低。"
    "科斯塔斯把契约匣抱在胸前，指腹抵着匣盖的铜扣。"
    "案角排着记忆瓶，第三格的签位空着，等今晚的账落进去。"
    "迪米特里的七页账本压在簿边，金秤搁在案角，秤砣空口朝天。"
    "米海尔的放大镜停在契皮末行，爪尖按着那行小字没松。"
    milos "第三十一行写得明白：一名抵一名，等价，都出自情愿。"
    $ fv_focus("syros", "neutral")
    syros "我算过，接不上。"
    "门轴响了，尼科斯进来，带进一股夜里的凉气。"
    $ fv_focus("nestor", "neutral")
    "他先把肩上的旧胸甲卸了，先卸左肩，甲片搁在门边条凳上。"
    "蓝围巾褪色起球，他扯下来叠成方块，压在甲片上。"
    "尾巴垂着没动，耳朵先朝契皮的方向立了一下，又塌回去。"
    nestor "米海尔，念到哪了。"
    $ fv_focus("milos", "serious")
    milos "念完了，尼科斯。该谁应价，还没人应。"
    "科斯塔斯往桌角挪了半步，把契约匣抱得更紧。"
    $ fv_focus("syros", "serious")
    syros "不用应，我签第九年的账，我自己销。"
    $ fv_focus("nestor", "serious")
    nestor "你的账我一个人背得动。"
    "科斯塔斯抿了下嘴，才敢出声。"
    $ fv_focus("syros", "neutral")
    syros "你背不动，这不是箭册，是命。"
    "米海尔把墨笔搁到指边，眼睛眯成一条线。"
    $ fv_focus("milos", "confident")
    milos "先读小字，第三十一行还写着，应价者须立于契前，亲手按印。"
    "尼科斯走到桌前，掌垫按在契皮边缘，没盖住字。"
    "他摸了一下颈间的狗牌，牌子在灯下晃出一道亮。"
    $ fv_focus("nestor", "confident")
    nestor "科斯塔斯，科斯塔斯。"
    "科斯塔斯没抬头，眼下反噬纹在灯影里显得更深。"
    $ fv_focus("syros", "neutral")
    syros "别念我的名字，念了我也改不了数目。"
    $ fv_focus("nestor", "neutral")
    nestor "我改得了。"
    "尼科斯从条凳上把甲片拿起来，又放回去，指节在铁面上敲了两下。"
    nestor "我这条命，换他自由，就这么写。"
    "账房里只剩灯芯响了一声。"
    "科斯塔斯的耳朵烧缺的那半边抖了一下，尾巴尖收拢到脚边。"
    $ fv_focus("syros", "neutral")
    syros "你，"
    "他咽了半截话，把契约匣从怀里挪出来，又按回去。"
    $ fv_focus("milos", "neutral")
    milos "尼科斯，应价不可撤。契皮落印，第七日的焰熄了就结清。"
    $ fv_focus("nestor", "neutral")
    nestor "我知道。"
    "米海尔的爪尖从末行挪开，把契皮朝尼科斯的方向推近一寸。"
    "科斯塔斯松开一只手，指节抵在桌沿，压出一道白痕。"
    $ fv_focus("syros", "neutral")
    syros "我算过，两个都留下，数目才平。"
    $ fv_focus("nestor", "neutral")
    nestor "平不了的账，我来背。"
    "尼科斯把狗牌从颈间摘下来，搁在契皮右上角，牌面朝上。"
    "耳朵背过去了，只背过一次，随即又立起来对着桌上的焰光。"
    "七盏酒的焰苗齐齐矮下去半寸，又慢慢直回来。"
    $ fv_focus("milos", "neutral")
    milos "名与名，按在第三十一行。"
    "科斯塔斯终于抬头，叫了一声，声音压得很低。"
    $ fv_focus("syros", "neutral")
    syros "尼科斯。"
    $ fv_focus("nestor", "neutral")
    nestor "嗯。"
    "尼科斯把手掌摊开，掌垫朝上，等着接契皮或者接印。"
    "灯油在盏里晃了一下，焰光把三个影子压到同一面墙上。"
    "科斯塔斯的手停在半空，指爪离契皮还有一指宽。"
    $ fv_focus("syros", "neutral")
    syros "狗牌不作印。第十二条写着，印信须取本人指血。"
    $ fv_focus("nestor", "neutral")
    nestor "那正好。"
    "尼科斯把狗牌翻过来，背面朝上，压在契皮右下角的空白处。"
    "牌背刻着一行小字，被焰光照得发亮。"
    $ fv_focus("milos", "neutral")
    milos "牌背刻的是尼科斯，回家。先读小字。"
    $ fv_focus("nestor", "neutral")
    nestor "回家也是我。"
    "尼科斯把右手收到嘴边，犬齿咬破指腹，血珠冒出来，比想象的多。"
    $ fv_focus("syros", "neutral")
    syros "等等。"
    "科斯塔斯一个字出口，剩下的字咽了回去。契约匣从胸前挪开半寸，又抱回去。"
    "尼科斯的指腹按向第三十一行的名下。"
    "科斯塔斯的手同时扑过来，扣住他的腕骨，掌垫抵着毛皮。"
    syros "血印按下去就销不了账。"
    $ fv_focus("nestor", "neutral")
    nestor "我要的。"
    $ fv_focus("syros", "neutral")
    syros "我算过，指血入契，日后教会那边拿着契皮就能——"
    "科斯塔斯的手劲松了一线。"
    "就这一线，尼科斯的手腕往下沉，指腹落进契皮。"
    "血渗进麻纹里，浸开半枚铜钱大的一团，正压在'关系'两个字的笔锋上。"
    "灯焰晃了一下，血色在焰光里发暗。"
    "科斯塔斯的手还搭在他腕上，没有收，也没有再用力。"
    $ fv_focus("syros", "sad")
    syros "……压到字了。"
    $ fv_focus("nestor", "neutral")
    nestor "字没坏。"
    "米海尔的爪尖一直按在末行，没有抬。"
    "他看契约时眼睛眯成一条线，此刻眯得更细。"
    "他没有去拦，只用两指抵住契皮的边缘，往两人中间推了半寸。"
    $ fv_focus("milos", "neutral")
    milos "血印压字，按第四十行的补例，须在字旁另注一枚小印。"
    $ fv_focus("syros", "neutral")
    syros "我注。"
    "科斯塔斯这才把手收回去，指爪在袖口蹭了一下，蹭掉不存在的血。"
    "他抱紧契约匣，从匣侧摸出小刀，在自己掌根划开一道口子。"
    "刀口很浅，血出得慢。"
    "他呵了口气，凑到焰光下核对第三十一行的字迹。"
    syros "你的名字写大了，挤着我的。"
    $ fv_focus("nestor", "neutral")
    nestor "我名字本来就长。"
    "科斯塔斯的指血落在尼科斯的名字旁边，两团血痕隔着一道笔画的距离。"
    "字缝里的血慢慢洇开，把“关系”两个笔画浸成暗色。"
    "耳朵烧缺的那半边垂着，另一只耳朵绷得笔直。"
    "尾巴贴着袍角，一动没动。"
    $ fv_focus("milos", "neutral")
    milos "两印齐了。日期我来补。"
    "米海尔把墨笔从指边拈起来，蘸墨，笔尖悬在日期栏上方。"
    "他没有立刻落笔，先让笔尖的墨滴回砚里。"
    milos "落笔之前，问一句。第十九条写着，除名须本人亲口。龙那边，谁来开口。"
    "焰苗矮下去，三面影子在墙上缩成一团。"
    $ fv_focus("nestor", "neutral")
    nestor "我去说。"
    $ fv_focus("syros", "neutral")
    syros "我算过，他不会听你的。"
    $ fv_focus("nestor", "neutral")
    nestor "那我就说两遍。"
    "科斯塔斯抿了下嘴，很短，才敢出声。"
    $ fv_focus("syros", "neutral")
    syros "说两遍也不够。"
    "他把契约匣往怀里又拢了拢，匣角硌在旧袍的破口上。"
    syros "血印要按就按到底。尼科斯，第三十一行下面还有一行小字，你按的时候遮住了。"
    "尼科斯低头看，指腹旁露出一行蝇头小注。"
    "米海尔把放大镜先对准小字，递过去。"
    $ fv_focus("milos", "neutral")
    milos "小字写的是，印落何处，人归何处。"
    "尼科斯透过镜片看了很久，把放大镜还回去。"
    "他把咬破的指腹含进嘴里，血腥味混着灯油味。"
    "科斯塔斯摊开自己的掌根，血口已经凝了一线，他没有包，翻过来按在自己那枚血印上，补了一道边。"
    "米海尔落笔，写下日期，笔锋收得很平。"
    "契皮摊在桌心，狗牌背面朝上压着角，两团血痕隔一道笔画，'关系'两个字浸在尼科斯的血里。"
    "米海尔没有把契皮收起来，只把账册往犬那边推了半寸，墨笔搁回指边，笔尖朝里。"
    "七盏酒的焰光把桌上的契皮照得透亮，麻纹里的血迹慢慢干成暗色。"
    "焰光晃了一下，最外侧那盏酒的火苗矮下去半截。"
    milos "第十九行写着，契成之日，各执一契，不得代执。"
    "米海尔爪尖按住末行，没有松开。"
    milos "不得代执，这四个字，是你们加的还是原本就有。"
    $ fv_focus("syros", "neutral")
    syros "原本就有。"
    "契约匣抱得更紧了些，匣角压进袍子里。"
    syros "第九年抄配给簿的时候，我也用过这行字。"
    "尼科斯站在桌边，重心没动，耳朵却慢慢立了起来。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯。"
    "科斯塔斯的手指停在匣盖上，没有抬头。"
    $ fv_focus("syros", "neutral")
    syros "下一份契，我算过。要签的人还是我。"
    "米海尔把放大镜换了个角度，先对准契皮右下角那块空白。"
    $ fv_focus("milos", "neutral")
    milos "空白处留的是签押位，只留了一个。"
    "科斯塔斯抿了下嘴，很短，才开口。"
    $ fv_focus("syros", "neutral")
    syros "一个就够了。销账的时候，名字多一个都麻烦。"
    "尼科斯伸手，把狗牌从契角底下抽出来，捏在掌心里。"
    $ fv_focus("nestor", "neutral")
    nestor "上一回，牌是你替我签的。"
    "科斯塔斯的眼下反噬纹在焰光里显出一层暗青，他呵了口气，抹了抹桌上那面小铜镜，又放下。"
    $ fv_focus("syros", "neutral")
    syros "那一回，你在关外。"
    $ fv_focus("nestor", "neutral")
    nestor "这一回，我在这里。"
    "米海尔的耳朵动了一下，笔尖朝里，没蘸墨。"
    $ fv_focus("milos", "neutral")
    milos "尼科斯，先读小字。"
    "尼科斯把放大镜推回自己面前，一行一行看过去。"
    "看完了，他把镜片挪开，抬眼。"
    $ fv_focus("nestor", "neutral")
    nestor "第十九行说，不得代执。"
    "米海尔点头，爪尖还是按着末行。"
    $ fv_focus("milos", "neutral")
    milos "所以签押位留了一个，就只该有一只手按上去。"
    "科斯塔斯的手指在匣盖上敲了一下，又一下，停住。"
    $ fv_focus("syros", "neutral")
    syros "米海尔，念签押位那一行。"
    "米海尔的眼睛眯成一条线，把契皮朝焰光举了举。"
    $ fv_focus("milos", "neutral")
    milos "第三十一行写着，签押者承契内全部之责，无可推。"
    "科斯塔斯的手指收回怀里，搭在契约匣的铜扣上。"
    $ fv_focus("syros", "neutral")
    syros "承责的是我，这没什么好念的。"
    "尼科斯把狗牌翻过来，牌面朝上，放在签押位旁边。"
    $ fv_focus("nestor", "neutral")
    nestor "契里写着，印落何处，人归何处。"
    "他把指腹上那道新咬的口子对着灯看了一眼，血还在渗。"
    nestor "我的血已经在纸上了，就在关系那两个字里。"
    "米海尔放大镜转了半圈，落在那团浸开的血痕上。"
    $ fv_focus("milos", "neutral")
    milos "血痕不是签押，尼科斯。按规矩，它不承责。"
    $ fv_focus("nestor", "neutral")
    nestor "那就让它承。"
    "科斯塔斯抬起头，第一次正对着尼科斯。"
    nestor "科斯塔斯，科斯塔斯。你签了九年的账，这回换我签。"
    "科斯塔斯抱着匣子，指节在铜扣上白了一线。"
    $ fv_focus("syros", "neutral")
    syros "……"
    syros "……你连契都没自己写过。"
    $ fv_focus("nestor", "neutral")
    nestor "我认字。破关前，你教的。"
    "米海尔把墨笔从指边拿起来，蘸了墨，却悬着没落。"
    $ fv_focus("milos", "neutral")
    milos "签押位只有一个，两个人都要按，契皮会裂。"
    $ fv_focus("nestor", "neutral")
    nestor "那就再裁一张，留两个位。"
    "科斯塔斯低头看契，看了很久，喉咙动了一下。"
    $ fv_focus("syros", "neutral")
    syros "裁两张，责任就断成两半。断一半留一半，后半截接不上。"
    $ fv_focus("nestor", "neutral")
    nestor "接得上。"
    "尼科斯把狗牌往前推了半寸，牌角压住那行不得代执。"
    nestor "第九年你在仓里算粮，我在关外挡箭。这一回反过来了。"
    "米海尔悬着的笔慢慢放平，笔尖朝向空白处，看了科斯塔斯一眼。"
    $ fv_focus("milos", "neutral")
    milos "龙，契皮裁不裁，你说了算。"
    "科斯塔斯的手从匣扣上挪开，按在契皮边缘，按了很久。"
    "桌上那两团血痕中间，狗牌压着的地方，麻纹里的暗色已经干透了。"
    $ fv_focus("syros", "neutral")
    syros "……先别裁。"
    "他伸手把契皮往自己面前挪了半掌，又停住，指尖抵在签押位的空边上。"
    syros "尼科斯，你说这次换你签。"
    syros "那你要先告诉我，你打算把哪个名字按上去。"
    "尼科斯把狗牌拿起来，举到七盏酒的焰光前，牌面朝着科斯塔斯。"
    $ fv_focus("nestor", "neutral")
    nestor "牌上刻的这个。"
    nestor "这次换我签。"
    "停。"
    "科斯塔斯盯着牌面看了很久，尾巴尖在椅腿边压着没动。"
    $ fv_focus("syros", "neutral")
    syros "牌上这个名，第九年城仓的册子上没有。"
    "他伸手把契约匣从怀里挪出来，翻开夹层，抽出一页发黄的簿册纸。"
    syros "围城第九月，配给簿。我算过，领箭粮的册子上，签的全是活人的名。"
    syros "你把这个名按上去，教会那边销账的时候，对不上。"
    "尼科斯把狗牌放回桌上，牌面朝下，血痕干透的那一侧贴着木头。"
    $ fv_focus("nestor", "neutral")
    nestor "那对得上的是什么。"
    $ fv_focus("syros", "neutral")
    syros "是我。"
    syros "算吏大人这个名，城里账上接得上。教会那边……也认。"
    "他说完抿了下嘴，才把后半句压出来。"
    syros "签我的名，反噬走我的纹。你挡不了这个。"
    $ fv_focus("nestor", "neutral")
    nestor "我挡不了。"
    nestor "但我能把你抬出去。"
    "米海尔的爪尖从墨囊边挪开，眼镜往上推了半分。"
    $ fv_focus("milos", "neutral")
    milos "第十九行写着，签押者承契皮所载之厄。"
    milos "没写承厄者不能是签押者本人。"
    milos "先读小字。尼科斯，你看这一行，再看他。"
    "尼科斯没看纸，耳朵塌着，手已经摸上了背包袱的系带。"
    $ fv_focus("nestor", "neutral")
    nestor "米海尔，你把十九行再念一遍。"
    $ fv_focus("milos", "neutral")
    milos "签押者承契皮所载之厄。"
    $ fv_focus("nestor", "neutral")
    nestor "好。"
    "他解甲，先卸左肩，胸甲扣子一颗一颗褪开，搁在桌角。"
    "胸口那道三指宽的旧伤露在焰光里，疤面发白。"
    nestor "科斯塔斯，你听我说。"
    nestor "签押的是我。名字是我按的。厄要是走，从我这条疤走。"
    $ fv_focus("syros", "neutral")
    syros "尼科斯，第十九行。"
    $ fv_focus("nestor", "neutral")
    nestor "第十九行写承厄，没写我承不动。"
    "科斯塔斯的手停在簿册纸上方，指尖悬着，没落下去。"
    "他呵了一口气，从袍角摸出那面铜镜，抹了雾再举起来，照了照自己眼下的纹。"
    $ fv_focus("syros", "neutral")
    syros "……纹到腕了。"
    syros "我算过，到腕，还有十一天。"
    syros "十一天里，我还能核完这一笔。"
    "米海尔把簿册纸举进七盏酒的焰光，眯眼看纸背的透痕。"
    $ fv_focus("milos", "neutral")
    milos "纸背有二次押痕。签两个人的名，契皮只认先落笔的那个。"
    milos "也就是说，谁先按墨，厄先认谁。"
    "尼科斯的手停在甲带中间，抬头看科斯塔斯。"
    $ fv_focus("nestor", "neutral")
    nestor "你先按的。"
    "科斯塔斯把铜镜扣回袍角，笑了一声，笑声很短。"
    $ fv_focus("syros", "neutral")
    syros "我在你举牌之前，指尖就碰过签押位了。"
    syros "碰过，算落笔。"
    "桌上狗牌翻扣着，麻纹里的暗色一圈一圈收进牌缝里。"
    "米海尔的爪尖按住簿册纸末行，没松。"
    $ fv_focus("milos", "neutral")
    milos "那么现在要议的不是谁签。"
    milos "是十一天里，谁把谁抬出去。"
    "科斯塔斯把契约匣重新抱回胸前，抱得很紧。"
    $ fv_focus("syros", "neutral")
    syros "米海尔，把契皮的裁口画出来。"
    syros "画到我名那一段为止。"
    "尼科斯把卸下的胸甲往桌里推了半掌，甲沿压住狗牌一角。"
    $ fv_focus("nestor", "neutral")
    nestor "画完，剩下的一段，我来刻。"
    "米海尔抽出墨笔，笔尖蘸墨，悬在契皮上方，先对准了小字的第一行。"
    "笔尖落下去，先描小字，一列一列走。"
    "烛芯爆了个花，米海尔没抬头。"
    $ fv_focus("milos", "neutral")
    milos "第十七行，墨色比上下深半分。"
    milos "有人补过这一行。"
    "科斯塔斯往前倾，眼睛眯起来，呵了口气，把铜镜从匣里摸出来对着那行字。"
    $ fv_focus("syros", "neutral")
    syros "补笔的走向，从右往左。"
    syros "城里账房的笔顺，从左往右。"
    syros "这不是城仓的人补的。"
    "尼科斯立在桌边没坐，尾巴垂着不动，耳朵先塌下去，又慢慢立回来。"
    $ fv_focus("nestor", "neutral")
    nestor "十一天。"
    nestor "守城的兵里，有几个外乡口音。"
    nestor "我数过。"
    "米海尔的爪尖还按在末行，另一只手把放大镜挪到第十七行，停住。"
    $ fv_focus("milos", "neutral")
    milos "补笔收锋带钩。"
    milos "是刀笔的字，不是笔吏的字。"
    "科斯塔斯把铜镜放回匣里，手指在匣盖上按了按，才松开。"
    $ fv_focus("syros", "neutral")
    syros "我算过。"
    syros "配给簿三年，经手的刀笔只有两个。"
    syros "一个死了，一个出城以后没回来。"
    "尼科斯的手垂下去，指腹蹭过狗牌，牌面磨得发亮。"
    $ fv_focus("nestor", "neutral")
    nestor "出城的那个，走北门。"
    nestor "我记得他的靴子。"
    nestor "左脚外偏，踩雪总是一深一浅。"
    "米海尔终于松开末行，把墨笔搁在指边，笔杆滚了半寸停住。"
    $ fv_focus("milos", "neutral")
    milos "先读小字。"
    milos "第十七行写的是，见契即收，不问来路。"
    "科斯塔斯抿了下嘴，很短，才出声。"
    $ fv_focus("syros", "neutral")
    syros "不问来路。"
    syros "写契的人给自己留了门。"
    "他翻开私册，爪尖点着某一页，翻页的手停在半空。"
    syros "米海尔，画到我的名。"
    syros "我的名往后，一个字都不描。"
    "米海尔重新蘸墨，笔尖贴着契皮，沿裁口慢慢画线，画过一行，停一行。"
    "尼科斯解下背上的包袱，往肩上正了正，从里面抽出一把短刻刀，刀柄缠着旧布条。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯，你的名在哪一段。"
    "科斯塔斯把契皮转过去，指尖压着末尾，压住没抬。"
    $ fv_focus("syros", "neutral")
    syros "倒数第三行。"
    syros "别刻坏了。"
    syros "坏了，就接不上了。"
    "尼科斯点头，左手按住契皮边缘，右手落刀，先刻一道浅痕定位置。"
    "刀尖走进皮面，木屑一样的碎皮卷起来，他刻一下，看一眼，再刻一下。"
    "米海尔画完裁口，把笔搁回指边，眼睛眯成一条线，盯着刀锋走过的地方。"
    $ fv_focus("milos", "neutral")
    milos "尼科斯。"
    milos "刻深了。"
    "尼科斯收刀，吹掉皮屑，凑近看那道刻痕。"
    $ fv_focus("nestor", "neutral")
    nestor "深了半分。"
    nestor "科斯塔斯，能接上吗。"
    "科斯塔斯低头看，看了很久，然后把契皮举到烛火边上，焰光透过来，照出刻痕的底。"
    $ fv_focus("syros", "neutral")
    syros "接得上。"
    syros "刻痕底下，皮没断。"
    syros "墨填进刻痕，这一笔就由我来写。"
    "他把契皮放平，从匣里取墨，研墨的手很慢，一圈一圈，声音压得很低。"
    "尼科斯把刻刀放回包袱，手没离开狗牌，指腹在牌面上来回蹭了两下。"
    $ fv_focus("nestor", "neutral")
    nestor "米海尔，第十七行的人。"
    nestor "十一天里，他会来收契。"
    "米海尔把撕口残片拾起来，袖进墨囊，囊口的绳系了两道。"
    $ fv_focus("milos", "neutral")
    milos "会来。"
    milos "第十七行写着，见契即收。"
    milos "契在这里，他就得来。"
    "科斯塔斯蘸了笔，悬在刻痕上方，手腕稳住，一笔填下去。"
    "墨走进刻痕，填满，溢出半分，他用笔杆侧沿刮平。"
    $ fv_focus("syros", "neutral")
    syros "好了。"
    syros "现在这张契，名是我的。"
    syros "来的那个人，冲的是这个名。"
    "尼科斯把胸甲从桌里拉回来，先套左肩，扣带扣到第二根，手停住。"
    $ fv_focus("nestor", "neutral")
    nestor "他来的时候，我在门口。"
    "科斯塔斯核完墨迹，在页脚按下一个墨点，指甲边缘沾了黑。"
    $ fv_focus("syros", "neutral")
    syros "门太远。"
    syros "你站桌边，三步之内。"
    "米海尔把契皮举进七盏酒的焰光里，转了半圈，看墨点透光的厚度，再放回桌面。"
    $ fv_focus("milos", "neutral")
    milos "墨干了。"
    milos "第十七行留着，明天自有人来对。"
    "他把簿册合上，爪尖压在封面正中，压了一息才收手。"
    jump vn5_ch26

# ---------- Ch26 ----------
label vn5_ch26:
    $ fv_bgm("urgent", fade=0.6)
    scene bg vn5_007
    $ fv_focus("syros", "neutral")
    "大堂的灯只点了半排，另半排的油芯早被人掐了。"
    call vn5_cg_mount_cg26  # CG 挂载: cg26
    "科斯塔斯把契约匣抱在胸前，站在柜台侧后，指腹压着匣面的铜扣。"
    "门外先到的是脚步，整齐，六双靴子踩在青石上，节奏一致。"
    $ fv_focus("orion", "neutral")
    "塞奥多罗斯进门时先停了一步，让绶带从肩上滑正，才往里走。"
    $ fv_focus("syros", "neutral")
    "科斯塔斯数他身后的人，四个持戟的，一个捧册的，捧册的停在门槛外。"
    $ fv_focus("orion", "neutral")
    orion "教会需要这间屋子，需要这屋里的人，坐下说。"
    "他没有等回应，径直走到长桌主位，权杖立在身侧，杖头碰地不出声。"
    $ fv_focus("syros", "neutral")
    "科斯塔斯往柜台后挪了半步，匣抱得更紧，抿了下嘴，才开口。"
    syros "圣王驾到，账上没有这一笔，我算过，接不上。"
    $ fv_focus("orion", "serious")
    orion "账目之事稍后再结，本王今夜先结一笔更大的。"
    "后门的木闩自己响了一声，闩尾退回槽外，门开，风向堂里灌。"
    $ fv_focus("syros", "neutral")
    $ fv_focus("pyros", "neutral")
    "尼基塔斯进门先闻空气，鼻端动了动，视线落在主位那身白金甲上。"
    "黑鳞的尾拖过门槛，在青石上留下一道湿痕，他自己没有回头看。"
    pyros "旧木头的味道，掺了灯油和汗，这屋子像一盘搁凉了的菜。"
    $ fv_focus("orion", "confident")
    orion "龙坐。你欠的债，今夜可以谈一个还法。"
    "尼基塔斯没有坐，他走到长桌另一端，爪收进袍袖，只用尾尖搭住椅背。"
    $ fv_focus("syros", "neutral")
    "科斯塔斯把匣放上柜台，打开，抽出最底下那册最容易造假的旧簿。"
    "他翻页的速度不快，指腹在每一行数字上压过去，翻到配给簿第九年那一页停下。"
    $ fv_focus("orion", "neutral")
    orion "围城九年的账，教会调阅过三回，缺页十一处。"
    $ fv_focus("syros", "serious")
    syros "缺的那十一处，是我裁的，裁之前都誊了副本，圣王要核对副本也可以。"
    "塞奥多罗斯的手指按在胸前的圣徽上，停了两息，才松开。"
    $ fv_focus("orion", "neutral")
    orion "本王今日不宣罪状。抬手的事，教会的册子上可以一笔勾销。"
    "捧册的人从门槛外进来，把一卷赦免状放在长桌上，纸面朝上，火漆完好。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯的竖瞳缩成一线，他没有看纸，先看了科斯塔斯一眼。"
    $ fv_focus("pyros", "serious")
    pyros "科斯塔斯，你先算，这份纸折成粮，够这座城吃到明年秋。"
    "他报出全名，契上验资二字旁留着未写的空行。"
    "科斯塔斯的耳朵压下去半寸，他没接话，把旧簿合上，压在匣扣底下。"
    $ fv_focus("orion", "neutral")
    orion "赦免状是给召唤者的。给龙的，是另一件事。"
    "塞奥多罗斯抬手，止住了持戟者上前的一步，声音压得更低。"
    orion "东境归教会，西境并诸城归你。井、渡、税册各按一线划分，永不相犯。"
    $ fv_focus("syros", "neutral")
    "大堂里静下来，灯芯爆了一声，油落进盏里。"
    "科斯塔斯的手按在匣扣上，指节泛白，数了三下扣齿。"
    $ fv_focus("pyros", "confident")
    pyros "分而治之，这话说得像分一头没腌透的兽，两边各拿半边，都会坏。"
    $ fv_focus("orion", "neutral")
    orion "教会需要的就是这道界线。龙，你只需要点头。"
    # CG: cg_vn5_ch26_01
    "尼基塔斯终于伸出一只爪，把那卷赦免状往科斯塔斯的方向推了一寸。"
    "科斯塔斯抿了下嘴，才敢出声，句子短得只剩骨头。"
    $ fv_focus("syros", "confident")
    syros "销账的事，我核数目，界线的事，我不签。"
    "塞奥多罗斯抚平绶带上的一道褶，抚了两次才抚平。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯凑近桌面，鼻端离赦免状的火漆三寸，闻了闻，收回袍袖里。"
    "科斯塔斯呵了口气，抹开柜台上的铜镜，镜里映出主位那身白金甲的半个轮廓。"
    $ fv_focus("syros", "neutral")
    "铜镜里的轮廓挪开了，主位那人站起身，甲片相碰的声音压得很低。"
    syros "销账可以核，界线另议。"
    "尼基塔斯的爪停在赦免状边上，没再推，竖瞳慢慢扫过桌面。"
    $ fv_focus("pyros", "neutral")
    pyros "教会递来的东西，向来先给甜的，后给秤。"
    "塞奥多罗斯没有接这句话，抬手示意侍从把长桌另一头清出来。"
    $ fv_focus("pyros", "serious")
    "契约匣抱紧了些，指节压在匣盖铜扣上，压出一道白印。"
    "两个侍从抬来一张矮案，案上放着一卷硬轴，轴头包着银皮。"
    "塞奥多罗斯立在小案后，权杖拄地，没急着开口。"
    "科斯塔斯数柜台上铜镜的裂缝，数到第三道，矮案那头已经展开了一幅图。"
    "图很旧，边角磨出毛边，墨线分作两半，左边密，右边疏。"
    "这张国境图上，旧年的爪痕压在两界线上。"
    "图角压着当年那份雇佣契，契上那只被划掉的眼睛还留着墨痕。"
    "米海尔的放大镜搁在案角，镜面朝下。"
    $ fv_focus("syros", "neutral")
    syros "九年前划定的时候，两界各安其位。"
    syros "如今城界这一半，教会需要重新看管。"
    "权杖的杖头落下来，压住图的左半边，压在城界那一半的墨线上。"
    "杖头是圣徽的形状，落得很轻，纸面只凹下去一个小小的坑。"
    $ fv_focus("pyros", "neutral")
    pyros "重新看管。"
    "尼基塔斯重复这四个字，说得慢，一字一顿核账。"
    pyros "画的不是看管，是划走。"
    "塞奥多罗斯的声音压低了半度，没有抬高一个字。"
    $ fv_focus("orion", "neutral")
    orion "龙，本王只问契约的归属，不问你的账法。"
    "科斯塔斯的目光落在图右半边那片疏墨上，边城的位置只有一个极小的圈。"
    "圈外还有一小块空白，没画任何东西，图上什么都没有。"
    "那张小凳就摆在那块空白旁边，凳面磨得发亮，是给谁来坐的，没人说。"
    "塞奥多罗斯朝那块空白抬了抬下巴。"
    orion "召唤者，坐。"
    "科斯塔斯抱着契约匣走过去，步子数着，一步，两步，三步。"
    "坐下的时候匣子没离胸，木凳的腿在石地上蹭出短短一声。"
    "图外这块地方没有墨线，也就没有要核的数目，也没有要签的名。"
    "塞奥多罗斯的杖头仍压在左半边上，银鬃垂在颊侧，一点不乱。"
    "科斯塔斯抿了半下嘴就收住，右爪按住了匣盖。"
    $ fv_focus("pyros", "serious")
    "尼基塔斯竖瞳缩了一下，转向小凳这边，鼻端朝空气嗅了嗅。"
    $ fv_focus("pyros", "neutral")
    pyros "科斯塔斯，你笑什么。"
    "科斯塔斯盯着图外自己的膝头，句子短得只剩骨头。"
    $ fv_focus("syros", "neutral")
    syros "图外没有要签的东西。"
    syros "我算过。"
    "权杖没动，杖头下面那张旧纸的坑比刚才深了一线。"
    "白庭的烛火把地毯照出半圈亮边，杖头的影子落在图纸上。"
    $ fv_focus("orion", "neutral")
    orion "图外没有要签的东西，教会需要的东西却在图内。"
    "权杖从纸上抬起，杖尖点向图上城仓的位置，一寸一寸移过去。"
    orion "围城九年的配给簿，箭册，都在召唤者手里。"
    orion "教会核过的数目，比图上的少一成。"
    "科斯塔斯把契约匣抱紧了些，右爪的指节压着匣盖边缘，压出一道浅痕。"
    $ fv_focus("syros", "neutral")
    syros "少的那一成，我销过账。"
    syros "册子在故纸房，第三架，账皮有墨点的那本。"
    $ fv_focus("orion", "neutral")
    orion "墨点不是印。"
    "塞奥多罗斯的银鬃垂在颊侧，他没有皱眉，声音压低了半格。"
    orion "本王核过三遍，每遍都少。"
    "尼基塔斯从右侧踱了半步，长尾扫过地毯，翼膜收在背后没有动。"
    $ fv_focus("pyros", "serious")
    $ fv_focus("pyros", "neutral")
    pyros "先别翻册子。"
    pyros "九年的账，翻哪本都一样，先翻最容易造假的那本。"
    "塞奥多罗斯的杖尖停在半空。"
    $ fv_focus("orion", "neutral")
    orion "哪本最容易造假。"
    $ fv_focus("pyros", "neutral")
    pyros "他自己按墨点的那本。"
    pyros "核账的人信不过印，信自己的爪印，这就是最容易动手脚的地方。"
    "科斯塔斯的左耳烧缺的半边抖了一下，他盯着杖尖，绷住脸，才敢开口。"
    $ fv_focus("syros", "neutral")
    syros "墨点是我按的。"
    syros "每页页脚，一个。"
    syros "按下去之前，数目我先在心里过了三遍。"
    syros "过不齐的那页，我不按。"
    "尼基塔斯凑近了半步，鼻端朝科斯塔斯的袖口嗅了嗅，竖瞳慢慢收回来。"
    $ fv_focus("pyros", "neutral")
    pyros "袖口有墨味，陈的，不是今天的。"
    pyros "他的爪印是旧账的爪印，不是造出来的。"
    "他的手指按在胸前圣徽上，按了一下，没有说话。"
    "烛芯爆了一下，白庭的光往回收了半圈，地毯缺一角的那个位置露出来。"
    "那个角在圣座前三步，缺口的毛边压在杖影下面。"
    pyros "地毯那个角呢。"
    "尼基塔斯的爪尖指着缺口，语气还是品评的调子，慢的。"
    pyros "圣庭的地毯缺一角，像一锅汤端上来先舀走一勺。"
    "塞奥多罗斯低头看了一眼那个缺口。"
    $ fv_focus("orion", "neutral")
    orion "围城第二年，城墙塌了半段。"
    orion "地毯从圣座上裁下去，补了伤兵的裹布。"
    orion "教会没有补回来。"
    "科斯塔斯抬头了，眼下的反噬纹在烛光里淡得几乎看不见。"
    $ fv_focus("syros", "neutral")
    syros "那年我记过一笔。"
    syros "裁下来的那一角，四尺六寸，裁的时候我在场。"
    syros "数目我记得，因为是整匹裁下来的。"
    "塞奥多罗斯的杖头落回身侧，立住。"
    $ fv_focus("orion", "neutral")
    orion "召唤者记得四尺六寸。"
    orion "教会记得的是那一夜死了多少人。"
    "尼基塔斯的尾巴在地毯上盘了半圈，爪收进了袍袖。"
    $ fv_focus("pyros", "neutral")
    pyros "数目和死人，都可以记账。"
    pyros "问题是这本账，要封谁的名。"
    "塞奥多罗斯抬起一只手，掌心向下，朝科斯塔斯那边压了压。"
    $ fv_focus("orion", "neutral")
    orion "罪状不必再宣。"
    "那只手停了一下，转向右侧的黑鳞。"
    orion "本王愿意封你为圣兽。"
    "尼基塔斯的竖瞳缩成一线，鼻端又朝空气里嗅了一下。"
    $ fv_focus("pyros", "neutral")
    pyros "圣兽。"
    pyros "教会给我的封号，账面上记在哪一栏。"
    $ fv_focus("orion", "neutral")
    orion "记在赦免状上。"
    "塞奥多罗斯从袖中取出一卷文书，指腹把绶带的褶抚平，然后把赦免状推到栏前。"
    orion "圣兽的账，教会替它结清。"
    orion "召唤者的账，一样。"
    $ fv_focus("syros", "serious")
    "科斯塔斯把契约匣抱得更紧，指节压在匣面的铜扣上。"
    $ fv_focus("syros", "neutral")
    syros "我的账，不用教会结。"
    "塞奥多罗斯的手停在赦免状上，没有收回。"
    $ fv_focus("orion", "neutral")
    orion "召唤者的名下，欠着九年的城仓。"
    $ fv_focus("syros", "neutral")
    syros "九年的数目我算过。"
    syros "一石三斗七升，误差不超过半升。"
    "他说话时抿了下嘴，才把后半句吐出来。"
    syros "教会要结，就按这个数结。"
    "尼基塔斯的长尾在石板上拖了半圈，停在科斯塔斯脚边三寸的地方。"
    $ fv_focus("pyros", "neutral")
    pyros "科斯塔斯。"
    pyros "你在替他们砍价。"
    $ fv_focus("syros", "neutral")
    syros "我在替我自己砍价。"
    "赤狐的左耳缺了半边，抖了一下，又压平。"
    $ fv_focus("pyros", "neutral")
    pyros "债务人对债主说价，这话记进册子里，很好看。"
    $ fv_focus("syros", "neutral")
    syros "你记你的。"
    syros "我按我的墨点。"
    "他低头翻开契约匣，抽出最上面那本册子，页脚一排墨点排得整齐。"
    "塞奥多罗斯的权杖在身侧立着，杖底的铁环没有响。"
    $ fv_focus("orion", "neutral")
    orion "数目教会认。"
    orion "但结清之后，配给簿归教会。"
    "科斯塔斯的爪子在册页上停住，指腹压着一枚墨点，压了很久。"
    $ fv_focus("syros", "neutral")
    syros "簿子上的名字，是城仓的名字。"
    syros "不是教会的。"
    $ fv_focus("orion", "neutral")
    orion "教会替死人担名，替活人担簿。"
    orion "这是恩典，不是买卖。"
    "黑鳞的鼻端又朝空气里嗅了一下，先朝塞奥多罗斯的方向，再朝科斯塔斯。"
    $ fv_focus("pyros", "neutral")
    pyros "恩典的味道，和没腌透的肉是一个味道。"
    pyros "闻着还行，咬下去才知道。"
    "塞奥多罗斯没有皱眉，只是把声音压低了半度。"
    $ fv_focus("orion", "neutral")
    orion "龙在教会的大堂里评教会的恩典。"
    $ fv_focus("pyros", "neutral")
    pyros "债主验货，走哪里都一样。"
    "他的爪尖从袍袖里探出半寸，点在赦免状卷起的那一端。"
    pyros "先翻这本。"
    "科斯塔斯的手比话快，把册子抽回怀里，契约匣扣上。"
    $ fv_focus("syros", "neutral")
    syros "这本不给翻。"
    $ fv_focus("pyros", "neutral")
    pyros "最想藏的册子，造假最多。"
    pyros "这是验账的老规矩。"
    $ fv_focus("syros", "neutral")
    syros "我记过九年的账。"
    syros "规矩我比你熟。"
    "尾巴尖那截白毛扫过匣面，扫出一道浅浅的灰痕。"
    "塞奥多罗斯抬手，止在两人之间，掌心向下。"
    $ fv_focus("orion", "neutral")
    orion "先看赦免状。"
    "他把文书又往前推了半掌，纸卷抵到栏前的木沿。"
    orion "看了再谈簿子。"
    "科斯塔斯没有伸手，先呵了一口气，抹了抹匣面的铜扣，再看。"
    $ fv_focus("syros", "neutral")
    syros "看完之后，账能不能接得上。"
    $ fv_focus("orion", "neutral")
    orion "教会接得上。"
    $ fv_focus("syros", "neutral")
    syros "接不上呢。"
    "塞奥多罗斯的淡蓝眼落在那双抱匣的爪子上，停了三息。"
    $ fv_focus("orion", "neutral")
    orion "接不上，罪状重新宣。"
    "科斯塔斯抿了下嘴，这次比刚才短。"
    $ fv_focus("syros", "neutral")
    syros "这话像账房的。"
    syros "不像圣王的。"
    $ fv_focus("orion", "neutral")
    orion "本王在大堂里坐着，跟账房没两样。"
    "权杖挪了半寸，杖底铁环在石板上磕出一声轻响。"
    "尼基塔斯的竖瞳从赦免状移到科斯塔斯的脸上，再移回纸上。"
    $ fv_focus("pyros", "neutral")
    pyros "拿来看。"
    pyros "你的手可以慢，我的不慢。"
    "爪尖把纸卷挑起，纸卷滚了半圈，停在栏沿。"
    "科斯塔斯终于伸手，两只爪子一起接住，捧得很稳。"
    $ fv_focus("syros", "neutral")
    syros "我念给你听。"
    syros "逐条念。"
    $ fv_focus("pyros", "neutral")
    pyros "不必。"
    pyros "我看落款。"
    "他的指甲挑开纸卷末端，金眼贴得很近，鼻端几乎碰到纸面。"
    pyros "墨是新研的。"
    pyros "印泥里掺了旧料。"
    "塞奥多罗斯抚了一下绶带，褶皱平整，手又垂回去。"
    $ fv_focus("orion", "neutral")
    orion "印是三年前的印。"
    orion "墨是今夜的墨。"
    $ fv_focus("pyros", "neutral")
    pyros "三年前，这座城还没有被围。"
    $ fv_focus("orion", "neutral")
    orion "印可以早铸。"
    $ fv_focus("pyros", "neutral")
    pyros "账可以早记。"
    pyros "我记了太久，认得出这种笔迹。"
    "科斯塔斯把纸卷翻过来，对着堂上的灯，纸背透出淡淡的折痕。"
    $ fv_focus("syros", "neutral")
    syros "这张纸，折过七道。"
    syros "卷着的文书不折。"
    syros "折过的，是从别的文书上裁下来的。"
    "堂上静了一息，灯芯爆了一声。"
    $ fv_focus("pyros", "serious")
    "尼基塔斯的竖瞳缩成一线，长尾从科斯塔斯脚边收了回去。"
    $ fv_focus("pyros", "neutral")
    pyros "圣王。"
    pyros "你的赦免状，是那夜燎过来的。"
    $ fv_focus("orion", "neutral")
    "塞奥多罗斯站在栏前，权杖没有动，绶带的褶被拇指压平了一道。"
    orion "本王听见了。"
    orion "把那张纸呈上来。"
    "科斯塔斯没有动，契约匣在胸前抱得更紧，左耳缺口的边缘压着匣沿。"
    $ fv_focus("syros", "neutral")
    syros "纸是我的证物。"
    syros "呈上去，就回不来了。"
    $ fv_focus("orion", "serious")
    $ fv_focus("orion", "neutral")
    orion "教会收证，不毁证。"
    $ fv_focus("syros", "neutral")
    syros "教会的册子里，销过的账不再出现。"
    "尼基塔斯从椅上起身，赤足踩过石面没有声音，长尾拖出一道浅痕。"
    $ fv_focus("pyros", "neutral")
    pyros "给我。"
    "科斯塔斯把纸卷递过去，爪收在袍袖里，指尖先在纸边捻了一下。"
    $ fv_focus("pyros", "serious")
    "尼基塔斯没有看纸，先凑到鼻端，闻了空气，再展开折痕。"
    $ fv_focus("pyros", "neutral")
    pyros "墨是三个月内的。"
    pyros "纸边有裁痕，裁刀是簿房那把。"
    pyros "折七道，是为了塞进袖袋。"
    $ fv_focus("orion", "neutral")
    orion "龙。"
    orion "你在替一个召厄者验罪状。"
    $ fv_focus("pyros", "serious")
    $ fv_focus("pyros", "neutral")
    pyros "我在验账。"
    pyros "你递进堂的东西，账目对不上。"
    "塞奥多罗斯的手指按在圣徽上，声音压低了半格。"
    $ fv_focus("orion", "neutral")
    orion "本王没有递。"
    orion "文书由祭司呈堂。"
    $ fv_focus("pyros", "neutral")
    pyros "祭司的名字。"
    "堂上没人应，灯芯又爆了一声，灯影在白金甲上晃了一晃。"
    $ fv_focus("orion", "serious")
    $ fv_focus("orion", "neutral")
    orion "名字会记入卷宗。"
    $ fv_focus("pyros", "neutral")
    pyros "好。"
    pyros "卷宗折几道，也记得住。"
    "科斯塔斯在页脚按下一个墨点，又把契约匣换到左臂，腾出右手。"
    $ fv_focus("syros", "neutral")
    syros "圣王。"
    syros "赦免状既然是燎过来的。"
    syros "那夜谁下的令，卷宗里该有一行。"
    $ fv_focus("orion", "serious")
    $ fv_focus("orion", "neutral")
    orion "本王不答设问。"
    $ fv_focus("syros", "neutral")
    syros "那就不设问。"
    syros "我只报数。"
    syros "围城第九年冬，箭册短了四百支，配给簿平了三日的粮。"
    syros "平账的手续，都盖着教会的印。"
    "塞奥多罗斯的权杖向石面顿了一下，声音更低。"
    $ fv_focus("orion", "neutral")
    orion "算吏。"
    orion "你数的是死人的账。"
    $ fv_focus("syros", "neutral")
    syros "数目我核过。"
    syros "死者不销账。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯把纸卷重新折回七道，折痕与旧痕一一合上，搁在栏沿。"
    pyros "纸留在这里。"
    pyros "圣王按圣徽的手，先松开。"
    "堂上的灯把三道影子拉到同一面墙上，权杖与长尾各占一端。"
    "科斯塔斯走过去，把纸卷重新收回怀里，墨点朝内。"
    $ fv_focus("syros", "neutral")
    syros "证物我带走。"
    syros "名字，你们二位自己算。"
    $ fv_focus("orion", "serious")
    $ fv_focus("orion", "neutral")
    orion "本王的堂，不由算吏定去留。"
    $ fv_focus("syros", "neutral")
    syros "那就记在卷宗里。"
    syros "算吏大人告退，未遂。"
    "尼基塔斯的长尾横过科斯塔斯身前，拦住门口，竖瞳对着圣徽。"
    $ fv_focus("pyros", "neutral")
    pyros "灯灭之前，再对一笔。"
    pyros "赦免状上的日期，比围城解围早一夜。"
    "塞奥多罗斯的手指离开圣徽，绶带又一道褶被压平。"
    $ fv_focus("orion", "neutral")
    orion "本王看见了。"
    orion "留在堂上。"
    orion "三份卷宗，今夜一并开封。"
    "科斯塔斯把契约匣放回胸前，指腹在锁扣上停了一息。"
    $ fv_focus("syros", "neutral")
    syros "封条我来验。"
    syros "我不碰别人的印。"
    "尼基塔斯收回长尾，赤足退到灯影里，袍摆盖住爪尖。"
    $ fv_focus("pyros", "neutral")
    pyros "那就开封。"
    pyros "我先翻最容易造假的那册。"
    # 回读：ch23 改称龙 / 拒议的口径在此落到龙的反应（两条路径可见不同一句）
    # ROUND3 recall-flag_ch23_A_议狐国改称龙
    if flag_ch23_A_议狐国改称龙:
        "当初在旧宴厅议过改称龙土，此刻尼基塔斯听见旧议，竖瞳松了一线，尾尖搭回案腿。"
    elif flag_ch23_B_拒:
        "当初回绝了改称之议，此刻尼基塔斯扫他一眼，把那句回绝又记进旧账。"
    if wire_auto:
        $ flag_hezuo = flag_hezuo + 1
        $ flag_longtongzhi = flag_longtongzhi + 1
    else:
        menu:
            "劝尼基塔斯受封。":
                $ flag_hezuo = flag_hezuo + 1
                $ flag_longtongzhi = flag_longtongzhi + 1
                jump vn5_ch26_a
            "当面拒了。":
                $ flag_jufeng = True
                jump vn5_ch26_b
            "自请入教会为质。":
                jump vn5_ch26_c
    jump vn5_ch27

label vn5_ch26_a:
    $ flag_hezuo = flag_hezuo + 1
    $ flag_longtongzhi = flag_longtongzhi + 1
    jump vn5_ch27

label vn5_ch26_b:
    $ flag_jufeng = True
    jump vn5_ch27

label vn5_ch26_c:
    $ flag_ch26_hostage = True
    scene bg vn5_007
    "科斯塔斯上前一步，把契皮推到案心，请入教会为质。"
    $ fv_focus("syros", "neutral")
    syros "教会要秩序，我把人留下。债册留在我手里，一页不缺。"
    $ fv_focus("orion", "neutral")
    orion "为质之名，入教会册。你想清楚，出了这道门，名就不归你自己。"
    $ fv_focus("syros", "neutral")
    syros "我想过。册上的数目，等我结清再勾。"
    "尼基塔斯的尾尖在案腿边停了一息，金眼落在契约匣上，没再开口。"
    jump vn5_ch27

# ---------- Ch27 ----------
label vn5_ch27:
    $ fv_bgm("standoff", fade=0.6)
    scene bg vn5_017
    $ fv_focus("syros", "neutral")
    "旧宴厅的七盏酒灯全点上了，焰心压得低，光只落在长案三尺之内。"
    call vn5_cg_mount_cg27  # CG 挂载: cg27
    "长案两侧七把椅子排开，案头一排记忆瓶，瓶签都是旧笔迹。"
    "门背还留着正月十一夜钉过席帖的钉眼，一排排过去，大小深浅不齐。"
    "科斯塔斯把契约匣放在膝上，指腹压着匣面铜扣，先数了一遍到席的人。"
    # 回读（场景级）：ch26 受封 / 拒封落到分治图的印位上，实印与空位在本章开场可见差别
    if flag_hezuo > 0:
        "分治图摊在案侧，受封的印位落了实印，朱色压在国境线的折痕上。"
    elif flag_jufeng:
        "分治图那处印位空着，图角卷起，没人压平。"
    $ fv_focus("orion", "neutral")
    "塞奥多罗斯先入座，绶带抚平，权杖立在身侧，杖头碰地不出声。"
    orion "教会需要这一席，也需要席上落定的字。"
    $ fv_focus("nereus", "neutral")
    "迪米特里把七页账本搁在案角，金秤摆到主案边，秤砣空口朝天。"
    nereus "债契到了今晚，放到秤上，轻重都在案面。"
    $ fv_focus("thrax", "neutral")
    "马科斯靠着椅背，右爪缺的那根爪在桌沿敲了两下，先看每个人的喉咙。"
    thrax "雇佣契上那只眼还空着，今晚谁出价，我替谁盯。"
    $ fv_focus("dorus", "neutral")
    "帕夫洛斯把左臂空袖搭上椅背，木杖横在膝头，闭眼先听了一圈。"
    dorus "每个召唤者都以为自己例外。那时候的规矩，例外也要入席。"
    $ fv_focus("nestor", "neutral")
    "尼科斯坐在靠门的位置，狗牌贴胸挂着，耳朵先扫过一圈灯火。"
    nestor "科斯塔斯，人齐了。开席之前，我先把话说在这。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯在南端落座，长尾从椅后绕过来，尾尖搭在案腿上。"
    pyros "账算到今晚，席上的酒，我先闻过再饮。"
    "Asbolos捧着一只新瓶进来，脚步没有声，把瓶排在记忆瓶那一列的最末。"
    "瓶身空着，签位留白，等今晚的指印落上去。"
    # CG: cg_vn5_ch27_01
    $ fv_focus("milos", "neutral")
    "米海尔从侧门入席，袖边沾着墨，爪尖按着契皮，一路走到长案北端。"
    "他把契皮举进七盏酒的焰光里，放大镜贴着末行，微缩字在焰光里一点点放大。"
    "残片在契皮夹层里露出一角，正是上一回撕口留下的边。"
    milos "末行写着：反噬可分摊，七方共签，代价共付。"
    "宴厅第一次安静，灯芯爆了一声，没有人接话。"
    "科斯塔斯腕上的契约环凉了下来，贴着一块旧铁。"
    milos "契皮第一条写明，关系支付，不能折成人命；今晚这条，要七方各按一枚指印。"
    "案上七只刻环酒盏一一排开，盏口对齐案边那道旧刻线。"
    "帕夫洛斯睁开眼，空袖在案沿上压出一道褶。"
    dorus "我这条胳膊，是先例。分摊这两个字，我替席上先试过一回。"
    "迪米特里的秤砣在空口里漏出半滴酒，他把秤杆拨正，没接话。"
    nereus "先例归先例，秤上的数目还是要单列。"
    "马科斯笑了一声，视线先落到塞奥多罗斯身上，又转向尼基塔斯。"
    thrax "分摊听着体面，落到每个人头上，还是一笔一笔旧账。"
    "尼科斯的耳朵塌了半寸，爪在膝上收紧。"
    nestor "账可以分，人不能拆。科斯塔斯，你拿主意。"
    "尼基塔斯的竖瞳缩成一线，尾尖在案腿上停住。"
    pyros "笼里的账要分出去，先问问笼主答不答应。"
    "塞奥多罗斯抚平绶带最后一道褶，声音压得很平。"
    orion "教会不替任何人担名，只按席上的次序落卷。"
    "科斯塔斯低头看膝上的匣子，又看案头那排空瓶，末行留白的位置正对他的方向。"
    syros "我算过。分摊下去，七方各担一份；不分，反噬只压我一个。"
    if wire_auto:
        $ flag_ch27_A_提议重写契约 = True
    else:
        menu:
            "提议重写契约。":
                $ flag_ch27_A_提议重写契约 = True
                jump vn5_ch27_a
            "让七方先饮后签。":
                $ flag_ch27_B_让七方先饮后 = True
                jump vn5_ch27_b
            "拒分摊，独担反噬。":
                $ flag_ch27_C_拒分摊独担 = True
                jump vn5_ch27_c
    jump vn5_ch28

label vn5_ch27_a:
    $ flag_ch27_A_提议重写契约 = True
    # 草稿旧句法转写回填（r2/A/ch27.md · 甲）：原意与原物象保留，事件未改
    "科斯塔斯把契皮从米海尔掌中接过，指腹压在末行留白处。"
    syros "旧契按旧法，重写一条：关系互付，谁也不独吞谁的代价。"
    "米海尔把放大镜翻过来，镜面对准那一行小字，记进副帖。"
    jump vn5_ch28

label vn5_ch27_b:
    $ flag_ch27_B_让七方先饮后 = True
    jump vn5_ch28

label vn5_ch27_c:
    $ flag_ch27_C_拒分摊独担 = True
    # 草稿旧句法转写回填（r2/A/ch27.md · 丙）：原意与原物象保留，事件未改
    "科斯塔斯把契约匣扣紧，爪压在匣盖上，指节泛白。"
    syros "分摊的字我不签。反噬我独担，谁的旧账也不摊。"
    "尼基塔斯的长尾横过案腿，金眼在他脸上停了一息。"
    jump vn5_ch28

# ---------- Ch28 ----------
label vn5_ch28:
    $ fv_bgm("dread")
    scene bg vn5_018
    # CG: cg_vn5_ch28_01
    $ fv_focus("pyros", "neutral")
    "大堂只剩七盏酒灯，焰心贴着灯芯发青。"
    call vn5_cg_mount_cg28  # CG 挂载: cg28
    "科斯塔斯把契约匣抱在胸前，指腹压着匣面第三道旧划痕。"
    "尼基塔斯的尾尖从门槛外拖进来，鳞片蹭过门槛木，刮出一层细粉。"
    "他先闻了闻空气，鼻端朝账房方向偏了半息。"
    pyros "科斯塔斯，你这一屋子的墨味，像一坛忘了封泥的酸酒。"
    "科斯塔斯抿了下嘴，才把腰背直起来。"
    "尼基塔斯不看人，爪袖先探向柜上那本配给簿，翻的正是页脚最厚的那册。"
    $ fv_focus("pyros", "serious")
    pyros "第三百一十七户，一日两合改作一日一合，改动在你笔迹之下。"
    $ fv_focus("pyros", "confident")
    pyros "契约第六行写着，配给之权既授于你，则你笔下每一划，皆算作我借出之息。"
    $ fv_focus("milos", "neutral")
    "米海尔不知何时立在侧柱边，尾巴压住了袍角。"
    "他把放大镜先对准契约末行的小字，爪尖按住那一行不放。"
    milos "第六行后还有一个附注。"
    $ fv_focus("milos", "serious")
    milos "附注写着，息之计付，以召厄者亲押之印为准。"
    "科斯塔斯的呼吸压低了，匣子往怀里又收了一寸。"
    "门轴响，夜风先进来，带着壕沟的湿泥气。"
    $ fv_focus("nestor", "neutral")
    "尼科斯解甲先卸了左肩，胸甲搁在长凳上，声音很沉。"
    "他走到柜前，手伸向那只旧木汤勺，勺柄刚碰到，科斯塔斯一把抢回怀里。"
    # 修复：关系标记不再无条件恒置；仅当 ch07 犬线信托（还牌 / 留人）落下才置位，避免犬替命结局独占终章
    if flag_dog_trust or flag_dog_saved:
        $ flag_nikos_touched_spoon = True
    nestor "科斯塔斯，科斯塔斯，你三日没出这间屋了。"
    "科斯塔斯低头核了眼页脚的墨点，才答话。"
    syros "帐面接得上，西墙一百四十一号册，我也核过了。"
    "Argos 披风吸了夜露，坠在肩上，左肩焊疤在灯下亮了一道。"
    "他看旗，看垛口，最后才看人，添油木牌攥在手里。"
    fv_spk_001 "存粮折四百二十人十日，箭册结余一千一百束，我报完了。"
    fv_spk_001 "算吏，名册上的人我一个没划，你别在我前头销账。"
    "科斯塔斯在页脚又按了一个墨点，按得很慢。"
    $ fv_focus("pyros", "neutral")
    pyros "账都平了，科斯塔斯，剩下的那一笔，利息在城外。"
    "尼基塔斯凑近柜面，鼻端悬在那只旧木勺上方，闻了一息，没有碰。"
    "契约环贴着腕骨，环内第一愿的刻字还在；翼膜暗红在灯影里压着一角。"
    pyros "七年围城的木勺，泡出来的味道，像没腌透的肉，咸得发苦。"
    "尼科斯的耳塌下去一半，又立起来，重心往柜前挪了半步。"
    $ fv_focus("nestor", "serious")
    nestor "龙，你要带他去哪。"
    $ fv_focus("pyros", "neutral")
    pyros "黑水陂，契约落印之处，今夜子时，息期便满。"
    "Argos 把木牌在掌心转了半圈，刀柄虎口朝上扣住。"
    fv_spk_001 "他若走，西墙明日的配给簿没人核，我撑三日，第四日我自己划名册。"
    "米海尔把撕口残片拾起来，袖进墨囊，眼镜片对着焰光偏了偏。"
    $ fv_focus("milos", "neutral")
    milos "先读小字。"
    milos "小字写着，召厄者可代印，亦可自押，二者择一，不许并押。"
    "科斯塔斯呵了口气，抹了抹袖中那面铜镜，再看自己眼下的纹。"
    "纹比昨夜深了半分，从眼角爬向颧骨。"
    "他数了数灯，七盏，又数了一遍，还是七盏。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯，城头我替你留着位置，甲我给你备了。"
    $ fv_focus("pyros", "neutral")
    pyros "科斯塔斯，我等你自己的笔落墨，不催。"
    "尾尖在地上盘了半圈，收住。"
    "契约匣抱得更紧，指节压着锁扣，没有开。"
    "灯芯爆了一点火星，落在柜面上，他伸手按灭了。"
    "他看着柜上三样东西，配给簿，名册抄件，那只旧木勺。"
    "窗外更声过了二更，黑水陂的方向没有声音。"
    "科斯塔斯把契约匣放上柜面，锁扣朝里，压住配给簿的一角。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯，你手抖了。"
    $ fv_focus("syros", "neutral")
    syros "我算过，没抖，是灯影。"
    "他掀开匣盖，取出契皮，摊平在柜面上，爪尖抚过折痕。"
    "折痕比昨夜多了一道，斜着，从第三行切到第七行。"
    "米海尔不知什么时候站在灯下，放大镜先对准那道斜痕。"
    $ fv_focus("milos", "neutral")
    milos "第十一行写着，债以名册为准，以城钥为限。"
    milos "这道痕是新撕的，撕的人想抽走这一行。"
    "科斯塔斯的耳朵压下去半寸，他把契皮往自己这边拖了一掌宽。"
    "后门推开，Argos进来，披风上的水在门槛外滴了两滴才收住。"
    "他先看旗架，再看垛口模型，最后看人，目光在龙身上停了一息。"
    fv_spk_001 "西墙今夜报了三个数目，油够两夜，人够一夜半，箭够一夜。"
    fv_spk_001 "算吏，名册给我。"
    $ fv_focus("syros", "serious")
    syros "名册不在这里，在账房铁柜里，钥匙在我腕上。"
    "科斯塔斯抬起左腕，契约环扣在袖口下面，铜色暗着。"
    "尼基塔斯凑近柜面，先闻了闻契皮，再翻开配给簿最末一页。"
    $ fv_focus("pyros", "neutral")
    pyros "你改过这一页的尾数，改得很干净，干净得像没腌透的肉，外头看不出，里头还是生的。"
    "竖瞳缩成一线，又慢慢放开。"
    $ fv_focus("syros", "neutral")
    syros "我改的，三百二十人折成二百九十，省下的口粮走的是北巷，账在私册第四本。"
    "他说完把私册从匣底抽出来，推过去。"
    "尼科斯伸手把私册按住，没让龙先拿。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯，撕契的人抓到了没有。"
    $ fv_focus("milos", "neutral")
    milos "没有，只抓到半片残口，我收进墨囊了，撕口走向从上往下，撕的人个子高。"
    "尼科斯的耳背过去，又立起来，他摸了摸胸前的狗牌，牌绳磨得发白。"
    fv_spk_001 "高个子昨夜都在西墙点卯，我不缺人。"
    fv_spk_001 "要么名册有假，要么撕契的不在册上。"
    "灯焰晃了一下，米海尔把契皮举进焰光，皮背透出压痕，一行数字压在折痕下面。"
    milos "第七行压着一个数目，九十七，不是配给数，是债务折算。"
    $ fv_focus("pyros", "neutral")
    pyros "九十七，我记得这一笔，围城第二年的箭账，欠条是我亲手写的。"
    "尼基塔斯的爪从袍袖里伸出来，按在那道斜撕痕上，不撕，也不松。"
    "科斯塔斯往后退了半步，撞上柜台，配给簿滑了，他先抢回簿子，再抢回旧木勺。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯，你站到我这边来。"
    $ fv_focus("syros", "neutral")
    syros "账没结清，我不挪位。"
    "Argos解下腰间兵符，走到柜前，兵符压上城门钥，铜对铜，响了一声。"
    fv_spk_001 "城门钥在柜上，兵符也在，开或不开，今晚定。"
    "尼科斯伸手入怀，摸出狗牌，搁在钥的另一侧，耳垂压得很低。"
    "瓶签上尼科斯的脸压在第三格，签位还空着。"
    $ fv_focus("nestor", "neutral")
    nestor "我出过关，折了十一人，地方我记得，人名我也记得，都在这本私册里。"
    "他没翻册子，只是把狗牌往契皮的方向推了半寸。"
    "尼基塔斯的尾尖扫过地面，停在科斯塔斯脚边半尺外。"
    $ fv_focus("pyros", "neutral")
    pyros "科斯塔斯，我不收撕过的契，收了账就不清，我等你重写，或者等你抵。"
    "科斯塔斯把旧木勺塞回怀里，呵了口气，抹了抹铜镜，看了一眼眼下的纹。"
    "纹爬过了颧骨。"
    "他拉开契匣旁那张空椅，解下腕上的契约环，铜环在灯下转了半圈。"
    "旧席上空椅背对着长案，账本成菜的那一幕还留在案沿。"
    "案角分治图卷着，圣徽坯子未刻完，搁在图旁；帕夫洛斯的木杖靠在门边，杖身燎黑的名字还认得出。"
    "门背七份席帖已经撤下，帖角压着今夜的指印单。"
    "他吹了吹环上的灰，放在空椅的座面上，手指离开前又按了一下。"
    $ fv_focus("syros", "neutral")
    syros "重写之前，旧契先挂账，谁欠的，一笔一笔念。"
    "米海尔把放大镜收进袍内，爪尖从末行挪开。"
    "三张椅子都被拉开了，图压着一侧，狗牌压着另一侧，兵符和城门钥压在中缝。"
    "契约环在空椅上，环口对着柜面那盏最亮的灯。"
    $ fv_focus("syros", "neutral")
    "三张椅子空着，图、狗牌、兵符还压在原处。"
    "科斯塔斯把私册摊开，从第一笔欠账念起。"
    syros "城西箭坊，欠箭四百束，经手人塞奥多罗斯，未结清。"
    syros "南仓盐，欠三十七石，经手人Argos，未结清。"
    "他念一条，页脚按一个墨点。"
    "念到第七条，门外传来甲叶碰门框的响。"
    "Argos推门进来，红披风上的雨还在往下滴。"
    fv_spk_001 "算吏，西墙名册带回来了，一百四十一号，页脚都按了墨点。"
    "他把名册放在柜面上，先看了一眼那盏最亮的灯，再看契约环。"
    fv_spk_001 "环还在，好。"
    syros "你欠的账我念过了，盐三十七石。"
    fv_spk_001 "盐是三十七石，箭另算，我补一句。"
    "Argos把添油木牌从腰上解下来，搁在名册旁边。"
    fv_spk_001 "西墙添油十二次，牌子为准，谁签的字谁认。"
    "科斯塔斯翻开名册，一行一行对。"
    "对到第九行，他的爪停了。"
    syros "这一页的墨点颜色不对，按的人手抖过。"
    fv_spk_001 "九号哨位的老卒，断了两根指头，抖是正常的，数目没差。"
    "科斯塔斯用指甲刮了刮墨点，又对着灯看。"
    syros "数目没差就结，手抖我记一笔备注。"
    "他继续往下对，Argos站在柜侧，看旗，看垛口，最后看人。"
    "门又被推开，尼科斯进来，肩上的包袱还没卸。"
    $ fv_focus("nestor", "serious")
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯，城门钥在我这儿，先还你。"
    "他把城门钥从兵符堆里抽出来，放回中缝原来的位置。"
    $ fv_focus("syros", "neutral")
    syros "钥匙押金记你名下，还了就销。"
    $ fv_focus("nestor", "neutral")
    nestor "销。"
    "尼科斯解开左肩的甲带，把旧胸甲卸下来靠在柜边。"
    nestor "图呢，图还在椅子上压着。"
    $ fv_focus("syros", "neutral")
    syros "在，我没动。"
    "尼科斯的耳朵塌了一下，又立起来。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯，你脸上的纹又深了。"
    $ fv_focus("syros", "neutral")
    syros "我算过，还接得上。"
    $ fv_focus("nestor", "neutral")
    nestor "接得上就好，我不问别的。"
    "他退到墙边坐下，摸了摸胸口的狗牌，没再出声。"
    "门第三次响，这次推得很慢。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯立在门口，先闻了一下厅里的空气。"
    pyros "酒气，墨气，还有雨气，账房该熏香了。"
    "他走进来，赤足的爪踏在地板上没有声音。"
    "长尾扫过那三张空椅，扫过契约环。"
    pyros "环口对着灯，你倒是讲究。"
    $ fv_focus("syros", "neutral")
    syros "旧契挂账，重写之前，环先押在这儿。"
    "尼基塔斯伸出爪，指尖停在环口三寸外，没碰。"
    $ fv_focus("pyros", "neutral")
    pyros "我先验一笔，验账先翻最容易造假的册子。"
    "他的爪伸向柜面那本南仓盐册。"
    "科斯塔斯的手抢在他前面，把册子按住。"
    $ fv_focus("syros", "neutral")
    syros "这册我来翻，你念页数。"
    "尼基塔斯的手缩回袍袖，金眼眯了眯。"
    $ fv_focus("pyros", "neutral")
    pyros "有意思，第三十七页。"
    "科斯塔斯翻到第三十七页，摊平，推过去。"
    "尼基塔斯凑近，鼻端几乎贴上纸面。"
    pyros "墨是三个月内的，笔迹换过一次手，像要破产的铺子临时找的账房。"
    $ fv_focus("syros", "neutral")
    syros "换手我记了，备注在页边，你可以看。"
    "尼基塔斯看完备注，尾巴在地上划了半圈。"
    $ fv_focus("pyros", "neutral")
    pyros "备注写得周全，这一页先算干净。"
    "米海尔从柜后的暗影里开口，不知站了多久。"
    $ fv_focus("milos", "neutral")
    milos "科斯塔斯，重写的契，皮料我带来了。"
    "他从袍内取出一卷未裁的契皮，放在柜面。"
    milos "先读小字，旧契末行写着，重写需在原灯下成契。"
    $ fv_focus("syros", "neutral")
    syros "灯就在这儿，环也对着灯，齐了。"
    "Argos拢了拢披风，往门边挪了半步。"
    fv_spk_001 "名册核对完了，我上墙。"
    syros "等等，你还欠我一句话，箭的数目。"
    fv_spk_001 "四百束对上，箭坊的账两讫。"
    "他推门出去，门缝里灌进来一股冷雨气。"
    "门在身后合上，厅里只剩一盏灯和四个人的呼吸。"
    "尼科斯从墙边站起来，走到柜前。"
    $ fv_focus("nestor", "neutral")
    nestor "我押什么。"
    $ fv_focus("syros", "neutral")
    syros "狗牌已经押了，你不用再押。"
    $ fv_focus("nestor", "neutral")
    nestor "狗牌不够。"
    "他解下颈上的蓝围巾，叠了两折，压在狗牌上面。"
    nestor "围巾也押，科斯塔斯，等我从南门回来取。"
    $ fv_focus("syros", "neutral")
    syros "南门今晚不开。"
    $ fv_focus("nestor", "neutral")
    nestor "开，我让Argos开，他说了命令只说一遍。"
    "科斯塔斯的手在私册页脚又按了一个墨点。"
    "尼基塔斯在空椅上坐下，尾尖搭着那张椅子的扶手，正压在契约环旁边。"
    $ fv_focus("pyros", "neutral")
    pyros "重写吧，我等着看，看你这一笔笔的欠账，怎么结清。"
    "科斯塔斯从怀里掏出旧木勺，放在灯下，呵了口气。"
    "勺柄上的刻痕在灯焰里一明一暗。"
    "他提笔蘸墨，在契皮的抬头上落下第一划。"
    "墨没干透，厅门最后一次被人从外面关上。"
    "天光从门缝进来，落在契约环的环口上。"
    $ fv_focus("syros", "neutral")
    "墨迹在抬头第一划上洇开一个细小的毛边。"
    "科斯塔斯吹了吹，把契皮往灯下挪了半寸。"
    syros "抬头写什么，写债主全名，还是写被召者。"
    $ fv_focus("pyros", "neutral")
    pyros "写我。三个字都嫌长的话，写欠字也行。"
    "龙的尾尖从契约环上收回去，环口在门缝天光里暗下来。"
    $ fv_focus("nestor", "neutral")
    "尼科斯把包袱甩上左肩，先卸甲的规矩反着来，这回先扣左肩带。"
    nestor "科斯塔斯，墨别省，写大点。"
    $ fv_focus("syros", "neutral")
    syros "纸只有一张，写坏了没有第二张。"
    $ fv_focus("nestor", "neutral")
    nestor "那就写慢点。"
    "尼科斯的耳朵立着，尾巴在门框边扫了一下就停了。"
    "他摸了摸脖子上的狗牌，牌子压在押出去的围巾上面。"
    nestor "南门。Argos。开一次。"
    "厅门开了又关，风从缝里挤进来，灯焰歪了歪。"
    "科斯塔斯的手先去护灯，再去护契皮，最后才把木勺抢回怀里。"
    $ fv_focus("pyros", "neutral")
    pyros "先护纸，再护火，最后护勺。"
    pyros "你的次序没错，就是每一样都排在你自己前面。"
    $ fv_focus("syros", "neutral")
    syros "勺是公物，销账要销的。"
    $ fv_focus("pyros", "neutral")
    pyros "勺柄上有十九道刻痕，公物不刻痕。"
    "科斯塔斯抿了下嘴，才接话。"
    $ fv_focus("syros", "neutral")
    syros "我算过，十九道，一道一天。"
    $ fv_focus("pyros", "neutral")
    pyros "我不问一天是什么。往下写。"
    "笔尖落回契皮，第二划，第三划。"
    "窗外更声过了一次，隔了两条街，闷闷的。"
    $ fv_focus("milos", "neutral")
    "米海尔不知什么时候站在柜台边，爪尖沾着墨，尾巴压住袍角。"
    "他先把撕口残片从墨囊里拾出来，摊在柜面上，压平。"
    milos "残片末行写着，债以酒盏为限。"
    $ fv_focus("syros", "neutral")
    syros "末行烧掉了半行，盏字后面接不上。"
    $ fv_focus("milos", "neutral")
    milos "接不上就按上限算。上限是七盏。"
    "科斯塔斯的笔停在半空，墨在笔尖聚成一滴。"
    $ fv_focus("syros", "neutral")
    syros "七盏，什么酒。"
    $ fv_focus("milos", "neutral")
    milos "契约没写酒，只写盏。先读小字，小字也没有。"
    "尼基塔斯从袍袖里伸出爪，指了指柜台最里头的架子。"
    $ fv_focus("pyros", "neutral")
    pyros "架子上有七只旧盏，城仓的配给册里登过。"
    pyros "我验账先翻最容易造假的那本，你那本我翻过了。"
    "科斯塔斯放下笔，走过去把七只盏一只只取下来，摆在灯下。"
    "第一只盏口有磕，第二只底足歪，第三到第六只还算齐整。"
    "第七只盏底刻着一道细线，线走到盏壁就断了。"
    $ fv_focus("syros", "neutral")
    syros "第七只有刻痕。"
    $ fv_focus("pyros", "neutral")
    pyros "跟勺柄上第十九道是一个手劲。"
    "科斯塔斯把第七只盏捧起来，凑到鼻端闻了闻，又放下。"
    $ fv_focus("syros", "neutral")
    syros "空的，干了很多年。"
    $ fv_focus("milos", "neutral")
    milos "盏是限，酒是债。"
    milos "第七只盏空着，就还差最后一笔。"
    "尼基塔斯凑近那只盏，先闻空气，再俯下身，鼻端几乎碰到盏沿。"
    $ fv_focus("pyros", "neutral")
    pyros "剩一点旧味，像腌坛子封了太久，起开时那一口。"
    "科斯塔斯的手指在盏壁的断线上来回按了两遍，按不出墨点。"
    "他把第七只盏单独挪到灯焰正下方。"
    "厅外的风声换了方向，灯焰直起来。"
    "天光从门缝里退尽了，屋里的亮只剩灯焰和七只盏。"
    "焰光越过第一只盏口，越过第二只，一只一只排过去。"
    "落在第七只盏上。"
    "灯焰在第七只盏里停了很久。"
    "科斯塔斯数盏沿的断线，数到第三遍，手停住了。"
    $ fv_focus("syros", "neutral")
    syros "我算过，接不上。"
    $ fv_focus("pyros", "neutral")
    pyros "接不上，也要接。"
    "爪从袍袖里收回来，指腹在盏口压了一下，又放开。"
    pyros "账没结清的时候，最要紧的不是数目对得上，是有人认这笔账。"
    "科斯塔斯把契约匣抱得更紧，木匣的锁扣硌在他腕骨上。"
    $ fv_focus("syros", "neutral")
    syros "认账的人还剩几个。"
    $ fv_focus("pyros", "neutral")
    pyros "剩下的够。"
    "门外传来甲叶相碰的声音，一步一顿。"
    "尼科斯推门进来，蓝围巾上沾着城灰，肩甲还没卸。"
    $ fv_focus("nestor", "neutral")
    nestor "西墙的点完了，一百四十一号名册，Argos说缺三个。"
    "科斯塔斯的耳朵转过去，又转回来。"
    $ fv_focus("syros", "neutral")
    syros "缺哪三个。"
    $ fv_focus("nestor", "neutral")
    nestor "番号在册子上，人找不到了，东西还在垛口。"
    "尼科斯走到桌边，看见七只盏，站住了。"
    $ fv_focus("nestor", "sad")
    nestor "这些是……"
    "米海尔把放大镜压在契皮末行，爪尖按着不放。"
    $ fv_focus("milos", "neutral")
    milos "第三十一行写着，第七盏空，召厄者的债就算清。"
    $ fv_focus("nestor", "neutral")
    nestor "清了又怎样。"
    "龙转过身，金眼落在尼科斯的眉骨上，落得很慢。"
    $ fv_focus("pyros", "neutral")
    pyros "清了，我就得走。"
    "尼科斯的耳朵塌下去半寸，又立回来。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯，科斯塔斯，第七盏怎么才算空。"
    "科斯塔斯低头看盏底，呵了一口气，用袖口抹了一遍。"
    $ fv_focus("syros", "neutral")
    syros "七个喝过的人，一人销一笔。前三十年销完六笔。"
    $ fv_focus("nestor", "neutral")
    nestor "第七个呢。"
    $ fv_focus("syros", "neutral")
    syros "第七个是我。"
    "焰芯爆了一下，屋里的影子晃了一圈，又直回来。"
    $ fv_focus("pyros", "neutral")
    pyros "第七笔不在酒里。"
    "龙绕过桌角，长尾扫过地砖，停在灯焰的背面。"
    pyros "契约写的是酒，账走的是城。三十年，六笔结在城破又复的六个夜里。"
    $ fv_focus("milos", "sad")
    milos "末行……"
    "米海尔的爪尖在末行下面划了一道墨，划到一半停住。"
    $ fv_focus("milos", "neutral")
    milos "第三十一行只写到盏空，没写怎么空。"
    $ fv_focus("pyros", "neutral")
    pyros "没写，就由我来定。"
    "科斯塔斯抬起头，眼下反噬纹在灯下深了一层。"
    $ fv_focus("syros", "neutral")
    syros "你定过六次。"
    $ fv_focus("pyros", "neutral")
    pyros "每一次都收回来了，没有一次真把城收走。"
    "科斯塔斯的手松开契约匣，又抱回去。"
    $ fv_focus("syros", "neutral")
    syros "第七次呢。"
    "龙没有立刻答。他先俯身，把第六只盏的位置挪正了一指宽。"
    $ fv_focus("pyros", "neutral")
    pyros "第七次，我还没闻到可以收的东西。"
    "门外的风声又紧了一阵，灯焰往门缝那边歪，没有灭。"
    "尼科斯把包袱从肩上正了正，解甲先卸左肩，甲片搁在桌脚边。"
    $ fv_focus("nestor", "neutral")
    nestor "那我守着。第七盏空之前，我守着。"
    $ fv_focus("pyros", "neutral")
    pyros "尼科斯，你守得住墙，守不住债。"
    $ fv_focus("nestor", "neutral")
    nestor "守不住就挡。"
    "龙的竖瞳缩了一下，缩回一线，又放开。"
    $ fv_focus("pyros", "neutral")
    pyros "好，先挡着。"
    "科斯塔斯翻开私册，笔尖蘸墨，在第七只盏对应的那一页页脚按下墨点。"
    "墨点没干，他把册子吹了三口气，合上了。"
    "米海尔把撕口残片拾起来，袖进墨囊，墨笔搁回指边。"
    $ fv_focus("milos", "neutral")
    milos "小字之外，还有一行。"
    $ fv_focus("syros", "neutral")
    syros "哪一行。"
    $ fv_focus("milos", "neutral")
    milos "契皮的背缝里，墨色不同，磨过一层。"
    "科斯塔斯把契约匣抱紧，锁扣翻开了。"
    "他从匣底抽出契皮，举到灯焰上方。"
    "焰光透过契皮，背缝里浮出半行旧墨。"
    "科斯塔斯一个字一个字读，读到第三个字，声音压了下去。"
    $ fv_focus("syros", "sad")
    syros "第七盏空……以第七夜……"
    $ fv_focus("pyros", "neutral")
    pyros "以第七夜什么。"
    "科斯塔斯把契皮举得更近，尾巴上的毛一点一点竖起来。"
    $ fv_focus("syros", "neutral")
    syros "字磨掉了，只看得见一个词的下半。"
    "龙凑到契皮背面，鼻端停在旧墨的位置，闻了很久。"
    $ fv_focus("pyros", "neutral")
    pyros "旧墨里掺了封泥的味道，不像腌坛子，像封城那天烧掉的档子。"
    "科斯塔斯把契皮翻回正面，又翻到背面，反噬纹的颜色加深了一圈。"
    "他抿了下嘴，才敢出声。"
    $ fv_focus("syros", "neutral")
    syros "第七夜。"
    "尼科斯的手按上了桌沿。"
    $ fv_focus("nestor", "neutral")
    nestor "今天是第几夜。"
    "科斯塔斯的手指在桌面上点了七下，停住。"
    $ fv_focus("syros", "neutral")
    syros "第七夜就是今夜。"
    "灯焰直起来，第七只盏的影子压在契皮上。"
    "米海尔的爪尖按住末行，眼睛眯成一条线。"
    $ fv_focus("milos", "neutral")
    milos "先读小字，小字没写完。"
    "龙直起身，爪收进袍袖，长尾在砖地上拖出一道痕。"
    $ fv_focus("pyros", "neutral")
    pyros "今夜就今夜。"
    "科斯塔斯把契皮放回匣底，锁扣按下去，一声响。"
    "他把第七只盏捧起来，盏口对准灯焰，放进契匣旁边。"
    "焰光落在盏底，一只空的。"
    "门外，Argos的脚步声停在门缝外，添油木牌贴着门框响了一下。"
    fv_spk_001 "算吏，粮车点完了，还剩车轴上那半袋盐。"
    "科斯塔斯没回头，手按在第七只盏上。"
    $ fv_focus("syros", "neutral")
    syros "记账，今夜第七笔。"
    "旧契烧剩的灰收进第七只瓶，瓶签补上最后一格。"
    # 终章互斥抉择：四条合同结局常驻 + 一条犬替命隐藏分支；菜单落点即终局仲裁，五路互不复叠。
    # 各路由前置选择指认（见结局标签注释），独立代价写入对应收束段；犬替命仅在犬线信托成立时可见。
    if wire_auto:
        jump vn5_ch28_a
    else:
        menu:
            "重写契书，账目两讫，人不折抵。":
                jump vn5_ch28_a
            "随龙离城，账跟着我这个人走。":
                jump vn5_ch28_b
            "销我之名，保我的城，城里的账归教会。":
                jump vn5_ch28_c
            "独担反噬，让代价回流到我自己身上。":
                jump vn5_ch28_e
            "把债挂上他的狗牌，让尼科斯替我应下。" if (flag_dog_trust or flag_dog_saved or flag_nikos_touched_spoon):
                jump vn5_ch28_d

label vn5_ch28_a:
    $ flag_vn5_ending = "a"
    # 互斥结局一 · 重写两讫（真宴）
    # 前置指认：Ch04 全文读毕再签、Ch20 报账压龙清醒、Ch27 提议重写契约（flag_ch27_A_提议重写契约 / flag_trust_dragon）。
    # 独立代价：科斯塔斯留城逐笔结清旧契，反噬纹压在自己脸上；不随龙离城，身边人不再替他挡账。
    $ fv_focus("syros", "neutral")
    "科斯塔斯打开契匣，取出墨笔，爪尖先在砚边刮了两下。"
    "这笔账他留在城里结，契一笔一笔重写，纹压在自己脸上，不随龙走。"
    syros "第十九行，重写。末行写：账目两讫，人不折抵。"
    $ fv_focus("milos", "neutral")
    "米海尔眯眼对准小字，爪尖按住末行，等墨迹干透。"
    milos "小字写全了。这一版，我作证。"
    $ fv_focus("pyros", "serious")
    "龙读完末行，竖瞳缩成一线，长尾从砖地上收回来。"
    $ fv_focus("pyros", "neutral")
    pyros "两讫。七年，结清。"
    "科斯塔斯在页脚按了一个墨点，把契皮放回匣底。"
    jump vn5_end_epilogue_a

label vn5_ch28_b:
    $ flag_vn5_ending = "b"
    # 互斥结局二 · 随行（私宴 / 龙宴）
    # 前置指认：Ch02 如实报数结下龙信任、Ch22 敬龙头一盏、Ch23 议狐国改称龙土（flag_trust_dragon / flag_ch23_A_议狐国改称龙）。
    # 独立代价：科斯塔斯抱匣随龙离城，城册与犬友都留在身后；账随人走，城内配给簿再无人替他核。
    $ fv_focus("pyros", "neutral")
    "科斯塔斯把契匣抱得更紧，抿了下嘴，才出声。"
    "他这一走，城册留下，犬友留下，账跟着他这个人出城。"
    $ fv_focus("syros", "neutral")
    syros "我的愿是，跟你走。账跟着我走。"
    $ fv_focus("nestor", "serious")
    "尼科斯的耳朵塌下去，摸了摸狗牌，没再说话。"
    $ fv_focus("nestor", "neutral")
    nestor "科斯塔斯，路上的事，给我留一句话。"
    "龙转身，长尾扫过门槛，赤足爪手停在门外等他。"
    "科斯塔斯抱匣跟出去，脚步声消失在长街那头。"
    jump vn5_end_epilogue_b

label vn5_ch28_c:
    $ flag_vn5_ending = "c"
    # 互斥结局三 · 销名保城（共谋）
    # 前置指认：Ch22 当席重申保国优先、Ch23 拒议龙土、Ch26 当面拒封（flag_ch22_A_当席重申保国 / flag_ch23_B_拒 / flag_jufeng）。
    # 独立代价：科斯塔斯自销其名换城保全，契账归教会；人从城册上抹去，旧友日后只能按册寻人。
    $ fv_focus("syros", "neutral")
    "科斯塔斯把契约匣放在桌上，退开一步，手离开锁扣。"
    "他把自己的名从册上销掉，城留下来，账一五一十归教会接。"
    syros "我的愿是，销我的名，保我的城。城里的账，一五一十，归教会。"
    $ fv_focus("pyros", "serious")
    "龙的竖瞳缩成一线，先闻了闻空气，再开口，句子很慢。"
    $ fv_focus("pyros", "neutral")
    pyros "一城换一人，你这笔账，亏得像要破产。"
    "他抬爪按上契皮，指腹压着末行，压了很久。"
    "科斯塔斯眼下反噬纹加深了一层，站着没退，也没再抱匣子。"
    jump vn5_end_epilogue_c

label vn5_ch28_d:
    $ flag_vn5_ending = "d"
    # 隐藏关系分支 · 犬替命（犬约）
    # 前置指认：Ch07 还牌信托 / 留人（flag_dog_trust / flag_dog_saved / flag_nikos_touched_spoon）；非犬信托线本选项不可见。
    # 独立代价：尼科斯把债接上自己狗牌替他应下；科斯塔斯欠的是犬友一命，犬线旧伤再压一层。
    $ fv_focus("nestor", "serious")
    "尼科斯上前半步，解下左肩甲带，卸甲先卸左肩，甲放在桌沿。"
    "债挂上犬友的狗牌，他这条命欠尼科斯一回，肩上又压上一层。"
    $ fv_focus("nestor", "neutral")
    nestor "龙，愿我来替。他名下的债，转到我的狗牌上。"
    "他摘下狗牌，放在契约末行旁边，牌子旧得发白。"
    $ fv_focus("pyros", "neutral")
    "龙凑近狗牌闻了闻，爪尖拨了一下牌子，让它翻了个面。"
    pyros "替命要写全名，契上记过的名字才作数。牌上刻的是尼科斯，回家，名字对得上。"
    $ fv_focus("nestor", "neutral")
    nestor "对得上就成。科斯塔斯，科斯塔斯，这一回签我的名。"
    "科斯塔斯的手按在契约匣上，指节泛白，抿了下嘴，没出声。"
    "尼科斯把狗牌往末行又推了半寸，爪垫压着牌角，没有收回。"
    "龙的竖瞳在两人之间停了一息，长尾从案腿上松开。"
    jump vn5_end_epilogue_d

label vn5_ch28_e:
    $ flag_vn5_ending = "e"
    # 互斥结局五 · 反噬回流（独担）
    # 前置指认：Ch04 跳过末行小字、Ch20 引疫纹自压、Ch27 拒分摊独担（flag_ch04_B_skip_small / flag_ch20_C / flag_ch27_C_拒分摊独担）。
    # 独立代价：独签独担，反噬纹沉面，契册自扣匣底；七方各自离席，他不留随行也不托人替命。
    # 反噬回流：由既有正文材料归位（独担反噬 / 反噬纹 / 第七盏口径），未新增情节与角色
    $ fv_focus("syros", "serious")
    "他把契皮摊平在柜面，爪尖压住末行，没让旁人替他落印。"
    "代价回流到他自己身上，反噬纹一步步沉进皮肉，七方谁也不摊。"
    $ fv_focus("syros", "neutral")
    syros "签我的名，反噬走我的纹。你们挡不了这个。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯看着他，金眼里的光压在那道爬过颧骨的纹上，没再开口。"
    $ fv_focus("nestor", "serious")
    "尼科斯的耳塌下去，爪垫抵着桌沿，没有上前抢牌。"
    "反噬纹沉到面上，契册被他自己扣回匣底，七方各自离席。"
    jump vn5_end_epilogue_e

label vn5_end_epilogue_a:
    $ fv_bgm("ending_true", fade=2.0)
    # 结局一尾声 · 重写两讫：旧宴厅，科斯塔斯/米海尔/尼基塔斯；留城结清。
    scene bg vn5_017
    $ fv_focus("syros", "neutral")
    "旧宴厅的长桌清过半，第七只瓶封进架上最后一格，瓶签补齐最后一笔。"
    $ fv_focus("milos", "neutral")
    "米海尔把作证的小字折好压进契匣夹层，起身让出桌边的位子。"
    $ fv_focus("pyros", "neutral")
    pyros "两讫便两讫，七年的账一笔结清，往后我不再上门讨。"
    # 结局收束 CG · D 集新增槽位 2026-12-07（仅挂点，不增删台词与分支）
    show cg29 at cg_push_slow zorder 100
    "科斯塔斯留在城里，反噬纹压在自己脸上，一笔一笔把旧契结清。"
    if WIRE_QA:
        $ _wire_shot("epilogue_a.png")
    jump vn5_end

label vn5_end_epilogue_b:
    $ fv_bgm("coda", fade=2.0)
    # 结局二尾声 · 随行：龙巢偏室门外，科斯塔斯/尼科斯/尼基塔斯；抱匣离城。
    scene bg vn5_018
    $ fv_focus("syros", "neutral")
    "龙巢偏室的门槛外，长街的风卷着雪粒刮过去，契匣被他抱在怀里没松手。"
    $ fv_focus("nestor", "neutral")
    "尼科斯站在门边，狗牌摸了又摸，到底只留了一句路上的话。"
    $ fv_focus("pyros", "neutral")
    "龙在前头等，长尾扫过石板，没回头催他。"
    "科斯塔斯跟出去，城册和犬友都留在身后，账跟着他这个人出城。"
    if WIRE_QA:
        $ _wire_shot("epilogue_b.png")
    jump vn5_end

label vn5_end_epilogue_c:
    $ fv_bgm("ending_bad", fade=2.0)
    # 结局三尾声 · 销名保城：白庭偏殿，科斯塔斯/尼基塔斯；名销册、账归教会。
    scene bg vn5_007
    $ fv_focus("syros", "neutral")
    "白庭偏殿的案上，契匣推到教会来人那一侧，他自己的名从城册上销了去。"
    $ fv_focus("pyros", "serious")
    "龙按着末行看了很久，竖瞳压着一线光，没说亏不亏。"
    "城留下来，账一五一十归教会接；日后旧友按册寻人，册上已经没有他这一笔。"
    if WIRE_QA:
        $ _wire_shot("epilogue_c.png")
    jump vn5_end

label vn5_end_epilogue_d:
    $ fv_bgm("ending_hidden", fade=2.0)
    # 隐藏结局尾声 · 犬替命：宅外窄巷，尼科斯/尼基塔斯/科斯塔斯；债挂狗牌。
    scene bg vn5_012
    $ fv_focus("nestor", "neutral")
    "宅外窄巷里，狗牌压在契约末行旁边，旧得发白，牌角被爪垫按着没收回。"
    $ fv_focus("pyros", "neutral")
    "龙闻过牌子，翻面核名，确认刻的名字对得上，才把这一页放过。"
    $ fv_focus("syros", "neutral")
    "科斯塔斯按在匣上的手松不开，指节泛白，欠的这一条命，往后要慢慢还。"
    if WIRE_QA:
        $ _wire_shot("epilogue_d.png")
    jump vn5_end

label vn5_end_epilogue_e:
    $ fv_bgm("ending_bad", fade=2.0)
    # 结局五尾声 · 反噬回流：地下召窖，科斯塔斯/尼基塔斯/尼科斯；独担离席。
    scene bg vn5_001
    $ fv_focus("syros", "serious")
    "地下召窖的灯压得很低，契册被他自己扣回匣底，七方的人各自离席。"
    $ fv_focus("pyros", "neutral")
    "尼基塔斯站在窖口，金眼落在他颧骨那道纹上，没再开口拦。"
    $ fv_focus("nestor", "serious")
    "尼科斯爪垫抵着桌沿，到底没上前抢牌，耳塌着没出声。"
    # 结局收束 CG · D 集新增槽位 2026-12-07（仅挂点，不增删台词与分支）
    show cg33 at cg_push_slow zorder 100
    "反噬纹沉在脸上，独签独担，谁也不替，谁也不分摊。"
    if WIRE_QA:
        $ _wire_shot("epilogue_e.png")
    jump vn5_end

# ---------- 收尾 ----------
label vn5_end:
    $ fv_stage_reset()
    "灯芯结了花，没人去掐。"
    $ renpy.pause(1.2, hard=True)
    hide screen say
    if WIRE_QA:
        $ renpy.quit()
    return
