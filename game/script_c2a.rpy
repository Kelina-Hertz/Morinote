# 第二章第一节 · 嘉年华筹备
# 来源：C2-1（剧本）（按C1-3格式·保留原色）.docx
# Word SHA-256: 7e4543700014233b0cf26e13657d347028692185a3f3d0cc51c16cb1e8d37571
# 入口 C2a，按 MMDD 调用各日剧情。11 月 9 日的渡鸥视角单独 call，返回后恢复落鸢的手机。
# 消息正文见 message.rpy 的 C2a 区块。演出沿用无音乐、无配音的制作方式。
# word / node 注释用于核对原稿。说话人自带引号，无说话人的旁白直接显示。
#
# TODO 渡鸥日常服缺失，暂用现有 cos 服表情。其他服装、动作、背景占位见各镜头。
# TODO 南曦、凉、陌稀、邦邦、北谣、梦龙暂无专属立绘，暂用暗色剪影。
# TODO 平板示意图、直播截图等专用 CG 缺失，暂由旁白和当前场景表现。

define c2a_nanxi = Character("南曦", what_prefix="「", what_suffix="」")
define c2a_liang = Character("凉", what_prefix="「", what_suffix="」")
define c2a_moxi = Character("陌稀", what_prefix="「", what_suffix="」")
define c2a_bangbang = Character("邦邦", what_prefix="「", what_suffix="」")
define c2a_beiyao = Character("北谣", what_prefix="「", what_suffix="」")
define c2a_member_a = Character("部员A", what_prefix="「", what_suffix="」")
define c2a_member_b = Character("部员B", what_prefix="「", what_suffix="」")

# 保持现有差分定义内的缩放和纵向定位，只调整横向位置与强调程度。
transform c2a_place(x):
    xpos x
    xoffset 0
    yoffset 0
    alpha 1.0
    matrixcolor IdentityMatrix()

transform c2a_listen(x):
    xpos x
    xoffset 0
    yoffset 0
    alpha 1.0
    matrixcolor SaturationMatrix(0.75) * BrightnessMatrix(-0.12)

transform c2a_enter(x, side=-1):
    xpos x
    xoffset side * 90
    yoffset 0
    alpha 0.0
    matrixcolor IdentityMatrix()
    ease 0.4 xoffset 0 alpha 1.0

transform c2a_hop(x):
    xpos x
    xoffset 0
    yoffset 0
    alpha 1.0
    matrixcolor IdentityMatrix()
    ease 0.12 yoffset -20
    ease 0.18 yoffset 0

transform c2a_protest(x):
    xpos x
    yoffset 0
    alpha 1.0
    matrixcolor IdentityMatrix()
    xoffset 0
    ease 0.06 xoffset -12
    ease 0.06 xoffset 12
    ease 0.06 xoffset -8
    ease 0.08 xoffset 0

transform c2a_leave(x):
    xpos x
    xoffset 0
    yoffset 0
    alpha 1.0
    ease 0.45 xoffset 160 alpha 0.0

transform c2a_caption_in:
    alpha 0.0
    yoffset -10
    ease 0.3 alpha 1.0 yoffset 0
    pause 2.0
    ease 0.4 alpha 0.0

# 以下均引用工程已有图片，不增加外部依赖。全屏背景统一为 1920x1080。
image c2a_dorm_day = Transform("gui/scene/domitory.png", xysize=(1920, 1080))
# TODO 背景缺失：无宿舍夜景；同一宿舍以冷色压暗占位。
image c2a_dorm_night = Transform("gui/scene/domitory.png", xysize=(1920, 1080), matrixcolor=TintMatrix("#a7b8de") * BrightnessMatrix(-0.22))
# TODO 背景缺失：组织部专用活动室，暂用现有夜间教室前向/后向。
image c2a_club_front = Transform("gui/scene/campus/IMG_20260418_195653.png", xysize=(1920, 1080))
image c2a_club_back = Transform("gui/scene/campus/IMG_20260418_195754.png", xysize=(1920, 1080))
# TODO 背景缺失：活动室门口，暂用教学楼大厅；无门牌和声控灯专用图。
image c2a_club_door = Transform("gui/scene/campus/IMG_20260418_193407.png", xysize=(1920, 1080))
# TODO 背景缺失：售货机旁近景，暂用教学楼中庭；画面没有售货机本体。
image c2a_vending = Transform("gui/scene/campus/IMG_20260418_193618.png", xysize=(1920, 1080))
# TODO 背景缺失：食堂排队，暂用现有公共大厅；不将大厅视为正式食堂。
image c2a_canteen_queue = Transform("gui/scene/campus/IMG_20260418_193350.png", xysize=(1920, 1080))
image c2a_highschool_memory = Transform("gui/scene/goko1.png", xysize=(1920, 1080), matrixcolor=SaturationMatrix(0.15) * TintMatrix("#c5d0e3") * BrightnessMatrix(-0.18))
image c2a_memory_shade = Solid("#15203844")
image c2a_wait_shade = Solid("#101c3740")
image c2a_warm_light = Solid("#efae5c14")

# TODO 新角色立绘缺失：以下仅为纯暗色剪影占位，不沿用供体角色的身份。
# 南曦供体：文竹微笑；陌稀供体：蓝雪微笑；其余供体：渡鸥可靠差分。
# 梦龙暂无男性立绘，也先用不显示五官、服饰色彩的供体剪影。
image c2a_nanxi_placeholder:
    "gui/characters/wenzhu/5.png"
    zoom chara_zoom
    anchor (chara_xanchor, chara_yanchor)
    pos (chara_xpos, chara_ypos)
    matrixcolor TintMatrix("#000000")
image c2a_moxi_placeholder:
    "gui/characters/lanxue/lx12.png"
    zoom 0.36
    anchor (chara_xanchor, chara_yanchor)
    pos (chara_xpos, lx_chara_ypos)
    matrixcolor TintMatrix("#000000")
image c2a_senior_placeholder:
    "gui/characters/duou/9.png"
    zoom chara_zoom
    anchor (chara_xanchor, chara_yanchor)
    pos (chara_xpos, chara_ypos)
    matrixcolor TintMatrix("#000000")

screen c2a_caption(text):
    zorder 110
    frame:
        at c2a_caption_in
        xpos 106
        ypos 64
        padding (24, 14)
        background Solid("#101b2ddd")
        text text:
            size 30
            color "#f5f1e8"

# 走廊灯光只明暗交替一次，停留阅读时不重复闪动。
transform c2a_hall_light:
    alpha 0.0
    ease 0.45 alpha 0.9
    ease 0.25 alpha 0.1
    pause 0.5
    ease 0.6 alpha 0.7

transform c2a_run_out:
    xpos 1080
    alpha 1.0
    xoffset 0
    yoffset 0
    ease 0.13 yoffset -18
    ease 0.12 yoffset 0
    easeout 0.48 xoffset 790 alpha 0.0

# TODO 无例会白板原画。用会议上已经提出的议题代替，回忆前后保持同一机位。
transform c2a_board_focus:
    zoom 0.92
    ease 1.3 zoom 1.0

screen c2a_board():
    frame:
        at c2a_board_focus
        align (0.5, 0.32)
        padding (58, 44)
        background Solid("#193b3bf2")
        vbox:
            spacing 24
            text "嘉年华   /   节目与场地" style "qf_label" size 34 color "#fff4cf"
            add Solid("#daeae780") xysize (700, 2)
            text "白天     cos 组女仆咖啡店  ·  同人画展演" style "qf_text" color "#f6faf8"
            text "下午     音乐  ·  乐队演出" style "qf_text" color "#f6faf8"
            text "晚上     晚会  ·  宅舞" style "qf_text" color "#f6faf8"

# 手机特写仅用于演出。直接读取已经发出的内容，不触发 NVL 或通讯录写入。
screen c2a_phone_insert(calendar=False, focus=None):
    zorder 15
    frame:
        at contact_appear
        xpos 1320
        xanchor 0.5
        ypos 128
        xsize 570
        padding ((14, 14) if calendar else (0, 0))
        background (contact_panel("#172e40") if calendar else None)
        frame:
            xfill True
            padding (26, 24)
            background contact_panel("#f7fbfa" if calendar else "#f9fcfc")
            vbox:
                spacing 16
                if calendar:
                    text "11月8日" style "contact_title"
                    add Solid("#bed6d2") xysize (480, 2)
                    text "19:00    例会" style "contact_title" color "#247f78"
                    text "青枫动漫社组织部  ·  活动室" style "contact_text"
                else:
                    vbox:
                        xalign 0.5
                        text contact_registry["beiyao"]["name"] style "contact_title" size 29 xalign 0.5 substitute False
                        text contact_short_status(contact_subtitle("beiyao"), 22) style "contact_hint" xalign 0.5 substitute False
                    add Solid("#dce9eb") xysize (518, 2)
                    for idx, (sender, content) in enumerate(c2a_phone_history.get("beiyao", [])[-3:]):
                        use contact_bubble(idx, c2a_phone_characters[sender].name, content, compact=True, highlight=(idx == focus))

# 只作热闹群聊的视觉提示，不向任何会话添加虚构消息。
transform c2a_reaction(delay):
    alpha 0.0
    yoffset 120
    pause delay
    ease 0.3 alpha 1.0 yoffset 70
    linear 1.45 yoffset -110
    ease 0.25 alpha 0.0 yoffset -155
    repeat

screen c2a_group_reactions():
    for i, sticker in enumerate(("wao", "nainiumao", "cry")):
        add ("phone/emoji/" + sticker + ".png") at c2a_reaction(i * 0.45) pos (390 + i * 166, 416)

label C2a:
    stop music
    stop sound
    stop voice
    nvl clear
    nvl hide
    $ c2a_phone_history = {}

    call C2a_1107 from c2a_after_1107    # 11月7日 · 入部回忆与例会通知
    call C2a_1108 from c2a_after_1108    # 11月8日 · 嘉年华例会与第一次分工
    call C2a_1109 from c2a_after_1109    # 11月9日 · 手书对接、售货机旁的谈话与回信
    call C2a_1110 from c2a_after_1110    # 11月10日 · 线上会议后的晚安
    call C2a_1113 from c2a_after_1113    # 11月13日 · 手书汇报与初审安排
    call C2a_1203 from c2a_after_1203    # 12月3日 · 几周后的工作日常
    call C2a_1227 from c2a_after_1227    # 12月27日 · 例会散场，一起去食堂
    scene black with Dissolve(1.0)

    jump C2b


# 11月7日 · 入部回忆与例会通知
label C2a_1107:

    scene black with Dissolve(0.8)
    show screen c2a_caption("11月7日 · 第二章 第一节")
    # word: p_5912487b （11月7日，黑屏，或者说无背景）
    # word: p_7f07dca5; node: c2a_p_7f07dca5
    ly "直到现在，我仍然觉得，百团那一天发生的一切只不过是一场梦。"
    # word: p_5f91bc94; node: c2a_p_5f91bc94
    ly "而我只是还没来得及醒来。"

    scene room2 with Dissolve(0.8)
    show c2a_memory_shade
    show screen c2a_caption("社员大会之后")
    # word: p_613da602 （回忆，切换教室背景）
    # word: p_00dff278; node: c2a_p_00dff278
    "我把包放到桌上，耳边仿佛还留着教室里的说笑声。"
    # word: p_5ff94ce4; node: c2a_p_5ff94ce4
    "社员大会上，我大部分时间都默默地坐在那里，听渡鸥学姐介绍青枫，偶尔跟着大家鼓掌。"

    # TODO 动作差分缺失：取出手机以进入消息叠层代替。
    # word: p_44f7358e; node: c2a_p_44f7358e
    ly "对了，刚刚在社员大会上加了组织部的群，还没来得及和群里的大家打声招呼。"
    # word: p_75893278 （切换消息界面）
    # word: p_4bac7c6d （切轻快，愉悦的日常音乐，组织部消息专用）

    call phonelabel_c2a_welcome from c2a_after_phonelabel_c2a_welcome

    # 落鸢心声，沿用原来的 ADV 演出，不发到群里。
    # word: p_5bd69208; node: c2a_p_5bd69208
    ly "（汐泉姐又在渡鸥姐手下吃瘪了）"
    # word: p_30eba63f; node: c2a_p_30eba63f
    ly "（等一下，我为什么要说又？）"
    # word: p_600473b2 （BGM停止）

    hide c2a_memory_shade with dissolve
    # word: p_132d8008 （退出消息界面，切换教室背景）
    # word: p_41edf2d5; node: c2a_p_41edf2d5
    ly "不过，加入组织部之后，还没有干过活呢。"
    # word: p_62ed4416; node: c2a_p_62ed4416
    ly "大家平时都是在群里唠嗑......"

    show c2a_wait_shade with Dissolve(0.15)
    pause 0.15
    hide c2a_wait_shade with Dissolve(0.15)
    # word: p_39f1ff40 （组织部群消息提示音）
    # word: p_03a3bbd6; node: c2a_p_03a3bbd6
    ly "组织部又有消息了，难道说？"
    # word: p_74436069 （切换消息界面）

    call phonelabel_c2a_notice from c2a_after_phonelabel_c2a_notice

    scene c2a_dorm_night with fade
    # word: p_05d0977b （退出消息界面，切换宿舍背景）
    # word: p_4ab1daf1; node: c2a_p_4ab1daf1
    ly "没有想到进入组织部第一次参加事务，就遇到到前所未有的大活动。"
    # word: p_50ddf51f; node: c2a_p_50ddf51f
    "我把渡鸥学姐发的消息多看了几遍。"
    # word: p_09383232; node: c2a_p_09383232
    "没有要求新人必须发言，也没有什么考核之类的。"
    # word: p_77e33c8e; node: c2a_p_77e33c8e
    "那就去听听吧，应该没关系。"

    # TODO 无操作手机的手部差分，叠加只读日程特写。
    show screen c2a_phone_insert(calendar=True)
    # （嗯，这边也许可以做一个简单日历，用手机界面展示）
    # word: p_68c76617; node: c2a_p_68c76617
    "我在手机日历上添加了一个“例会”的日程，刚熄掉屏幕又立刻打开，确认自己没有记错教室。"

    hide screen c2a_phone_insert with dissolve
    # word: p_2c35f7f7; node: c2a_p_2c35f7f7
    "反复确认之后，我才安心地睡去。"

    hide screen c2a_caption
    return


# 11月8日 · 嘉年华例会与第一次分工
label C2a_1108:

    scene c2a_club_door with fade
    show screen c2a_caption("11月8日 · 18:30")
    # word: p_7e268c9e （11月8日，切换到活动室门口背景）
    # word: p_6da1cff5; node: c2a_p_6da1cff5
    "六点半左右，我就急匆匆地赶到了青枫的组织活动室的门口。"

    show c2a_wait_shade at c2a_hall_light
    # （这一句的话，如果画面可以做到忽明忽暗的效果模仿灯光，这一句就可以删掉）
    # word: p_2e3dcfa9; node: c2a_p_2e3dcfa9
    "望着紧闭的大门，我迟疑了。楼道里的声控灯忽明忽灭，映衬出我内心的忐忑。"
    # word: p_27fa0876; node: c2a_p_27fa0876
    "门里面传来翻纸的声音。我已经走到这里了，总不能又回去。"

    # TODO 动作差分缺失：敲门用短停顿和解除暗幕占位，无敲门音效。
    pause 0.3
    hide c2a_wait_shade with dissolve
    # word: p_331476fb; node: c2a_p_331476fb
    "最终我抬起手，轻轻地敲了敲门。"

    scene c2a_club_front with fade
    # word: p_6bc5a6d9 （切换到活动室内背景，呃这个设定是青枫专用的活动室，我们好像没有，到时候取景同学麻烦一下）
    # word: p_18bd2cec （切换体现出忙碌感的日常音乐，工作相关剧情专用，但是要轻快一点，不要显得工作很命苦）

    # TODO 动作/服装缺失：两人忙于准备的姿势与渡鸥日常服均用现有立姿代替。
    show duou_reliable as duou at c2a_enter(650)
    show xiquan_smile as xiquan at c2a_enter(1320, 1)
    with dissolve
    # word: p_34293bbd; node: c2a_p_34293bbd
    "我推开门，偌大的活动室里，目前只有渡鸥学姐和汐泉学姐两个人。"

    show duou_reliable as duou at c2a_listen(650)
    show xiquan_confident2 as xiquan at c2a_hop(1320)
    with chara_trans
    # （眼睛一亮，表情欣喜得意）
    # word: p_708fdbaa; node: c2a_p_708fdbaa
    xq "我就说会有新人来吧，还来得这么早。渡鸥，这次是我赌赢了，记得请我喝奶茶！"

    # TODO 扶额动作缺失，暂用无奈表情。
    show xiquan_confident2 as xiquan at c2a_listen(1320)
    show duou_disappoint as duou at c2a_place(650)
    with chara_trans
    # （扶额，无奈、略有点嫌弃）
    # word: p_25cdc417; node: c2a_p_25cdc417
    duou "谁跟你打赌了......"
    # word: p_14330a7c; node: c2a_p_14330a7c
    ly "晚上好，两位学姐。"

    # TODO 挥手动作缺失，暂用微笑表情。
    show duou_smile as duou at c2a_place(650) with chara_trans
    # （挥手打招呼，微笑）
    # word: p_28d5458f; node: c2a_p_28d5458f
    duou "晚上好，来得很早呢，先找个地方坐吧。等人齐了我们再开会。"

    # TODO 坐姿/群像缺失：以教室反打、离场和后续逐人切镜表现陆续落座。
    hide duou
    hide xiquan
    scene c2a_club_back with dissolve
    # word: p_66a8186f; node: c2a_p_66a8186f
    "我找了个不起眼的角落坐下，低着头玩起了手机。过了一会儿，陆陆续续有学长学姐来了，同时还有几个和我一样的新人。"
    # word: p_597be2a3; node: c2a_p_597be2a3
    "我随意瞄了一眼，发现了熟悉的身影。"

    # TODO 坐姿与局促动作缺失：文竹害羞差分占位。
    show wenzhu_shame as wenzhu at c2a_enter(960) with dissolve
    # （眼睛一直往下看，局促不安）
    # word: p_0d7436d7; node: c2a_p_0d7436d7
    wz "……"

    hide wenzhu
    scene c2a_club_front with dissolve
    show duou_confident as duou at c2a_place(650)
    show xiquan_serious as xiquan at c2a_listen(1320)
    with dissolve
    show screen c2a_caption("嘉年华 · 升级方案讨论")
    # word: p_7444e5dd; node: c2a_p_7444e5dd
    duou "到时间了，人也来得差不多了。好，那我们就正式开会。"
    # word: p_1a088be3; node: c2a_p_1a088be3
    duou "这次例会只有一个议题，就是嘉年华的升级方案。"
    # word: p_01517b1a; node: c2a_p_01517b1a
    "大家觉得从哪方面入手比较好？"

    # TODO 南曦立绘缺失：文竹的纯暗色剪影占位。
    hide xiquan
    show c2a_nanxi_placeholder as c2a_guest at c2a_enter(1320, 1)
    show duou_confident as duou at c2a_listen(650)
    with dissolve
    # word: p_7522d390; node: c2a_p_7522d390
    c2a_nanxi "我记得，今年嘉年华在活动中心有了能用一整天的场地吧？"
    # word: p_61435349; node: c2a_p_61435349
    "如果空间充裕的话，或许我们cos组可以搞一个女仆咖啡店？"

    # TODO 思考动作缺失：渡鸥可靠表情占位。
    show duou_reliable2 as duou at c2a_place(650) with chara_trans
    # （表情认真，手抵住下巴思考）
    # word: p_673101d4; node: c2a_p_673101d4
    duou "嗯，有关咖啡店人员安排、餐饮管理之类的事项，麻烦你在下周三之前，整理一份详细的方案书给我。如果组织部审核完没有问题的话，我就去跟场地方申请。"

    # TODO 南曦笑眯眯差分缺失：继续使用剪影占位。
    show duou_reliable2 as duou at c2a_listen(650)
    # （笑眯眯）
    # word: p_56d946a8; node: c2a_p_56d946a8
    c2a_nanxi "没有问题，不过可以的话，能不能把小汐泉借给我当店员呢？"

    # TODO 抱胸动作缺失，暂用拒绝表情和短促横震。
    hide c2a_guest
    show xiquan_hachi as xiquan at c2a_protest(1320) with chara_trans
    # （立绘震动一下，双手抱胸，拒绝脸）
    # word: p_405b92ff; node: c2a_p_405b92ff
    xq "哈？我才不要......"

    show xiquan_hachi as xiquan at c2a_listen(1320)
    show duou_confident as duou at c2a_place(650)
    with chara_trans
    # word: p_7d335759; node: c2a_p_7d335759
    duou "可以，学姐。活动当天的人流量应该会很大，到时候现场还要辛苦学姐。"

    show duou_nauty as duou at c2a_place(650) with chara_trans
    # （坏笑）
    # word: p_2ead1ee2; node: c2a_p_2ead1ee2
    duou "汐泉去的话，可以帮学姐维持秩序，她很擅长这个。"

    hide xiquan
    show c2a_nanxi_placeholder as c2a_guest at c2a_place(1320)
    show duou_nauty as duou at c2a_listen(650)
    with dissolve
    # word: p_4ed7e4b6; node: c2a_p_4ed7e4b6
    c2a_nanxi "那就拜托你啦，小汐泉。放心，学姐会给你挑最可爱的女仆装的。"

    # TODO 叉腰动作缺失，暂用生气表情。
    hide c2a_guest
    show xiquan_angry as xiquan at c2a_protest(1320) with chara_trans
    # （双手叉腰，生气状）
    # word: p_626223c9; node: c2a_p_626223c9
    xq "喂！考虑下我的感受啊……"

    show xiquan_however as xiquan at c2a_place(1320)
    show duou_smile as duou at c2a_place(650)
    with chara_trans
    # word: p_3ea1ee75; node: c2a_p_3ea1ee75
    "现场顿时笑成一片，我也跟着笑了。"
    # word: p_39349399 （这里BGM停止，或者切换成严肃、正式的音乐）

    show xiquan_however as xiquan at c2a_listen(1320)
    show duou_confident as duou at c2a_place(650)
    with chara_trans
    # word: p_6582fef1; node: c2a_p_6582fef1
    duou "好了，大家安静。接下来，嘉年华主体的节目升级，大家有没有想法？"
    # word: p_76eb35fd; node: c2a_p_76eb35fd
    duou "在原有的乐队演出基础上，节目的数量和类型，似乎都有发挥空间。"

    # 编号部员画外发言：只留会议室和对话框。
    hide xiquan
    hide duou
    with chara_trans
    # word: p_4010933f; node: c2a_p_4010933f
    c2a_member_a "直接让轻音部上去演出，节目数量就会多很多吧？"

    show duou_reliable as duou at c2a_listen(650)
    # TODO 凉立绘缺失：渡鸥可靠差分的纯暗色剪影占位。
    show c2a_senior_placeholder as c2a_guest at c2a_enter(1320, 1) with dissolve
    # word: p_22463071; node: c2a_p_22463071
    c2a_liang "不行的，轻音部当天下午有专门的乐队演出时段，如果晚上再表演的话，对成员的负担太大了，会吃不消的。"

    hide c2a_guest
    show duou_reliable as duou at c2a_place(650)
    with chara_trans
    # word: p_5635736b; node: c2a_p_5635736b
    duou "的确，考虑到成员的精力有限，不能再强求他们晚上再来嘉年华演出了。"
    hide duou with chara_trans
    # word: p_25869a6c; node: c2a_p_25869a6c
    c2a_member_b "果然还是团体宅舞最好吧。"

    # TODO 陌稀立绘缺失：蓝雪微笑的纯暗色剪影占位。
    show duou_reliable as duou at c2a_listen(650)
    show c2a_moxi_placeholder as c2a_guest at c2a_enter(1320, 1)
    with dissolve
    # word: p_5665d09b; node: c2a_p_5665d09b
    c2a_moxi "这个已经有了哦。我看了一下已经上报的节目，不管是单人还是团体，宅舞节目已经有很多了，很难再有新意。"

    # TODO 邦邦立绘缺失：同一学长剪影占位；说话人由姓名框区分。
    hide c2a_guest
    show c2a_senior_placeholder as c2a_guest at c2a_place(1320)
    with dissolve
    # word: p_07483a74; node: c2a_p_07483a74
    c2a_bangbang "但是等开场的时候，总不能让大家对着显示屏发呆。"

    # TODO 平板与汐泉示意图 CG、递平板动作缺失：保留正文描述与剪影镜头。
    # word: p_50291fd5; node: c2a_p_50291fd5
    "说话的学长把平板转过来，上面是一张画得相当随意的示意图。"
    # word: p_1f6e7436; node: c2a_p_1f6e7436
    "门口的箭头旁边，还画了一个小人。"
    # word: p_65a972ca; node: c2a_p_65a972ca
    "线条虽然很简单，但是怎么这么像汐泉姐呢？"

    # TODO 叉腰动作缺失，暂用质疑表情。
    hide c2a_guest
    show xiquan_curious as xiquan at c2a_place(1320) with chara_trans
    # （叉腰，质问）
    # word: p_0e318e21; node: c2a_p_0e318e21
    xq "邦邦，你是不是偷偷把我画进去了？"

    hide xiquan
    show c2a_senior_placeholder as c2a_guest at c2a_place(1320) with dissolve
    # word: p_52794c5b; node: c2a_p_52794c5b
    c2a_bangbang "不要对号入座。"
    # word: p_02034239; node: c2a_p_02034239
    "看着那张示意图，我一时没法把视线从那张三笔就勾勒出汐泉姐神韵的脸上移开。"
    # word: p_13b001d3; node: c2a_p_13b001d3
    "学长的水平可见一斑。"
    # word: p_51be6677; node: c2a_p_51be6677
    c2a_bangbang "外厅可以做艺术作品展演，放社员的同人画、手作和海报。"
    # word: p_367bce93; node: c2a_p_367bce93
    "作品可以轮流展出，把内容做丰富一点。"

    show duou_reliable2 as duou at c2a_place(650) with chara_trans
    # word: p_4cdc9a0c; node: c2a_p_4cdc9a0c
    duou "可以。先把展板数量和摆放空间算出来。"
    # word: p_18fb1dcf; node: c2a_p_18fb1dcf
    "哦，还有，记得留出足够的空间。别把进场的入口堵住。"
    # word: p_35ded44e; node: c2a_p_35ded44e
    "另外，老样子，今年的主海报也麻烦绘画组了。"

    show duou_reliable2 as duou at c2a_listen(650)
    # word: p_52a31fa9; node: c2a_p_52a31fa9
    c2a_bangbang "当然。今年的新人里有技术很高超的。这次的海报绘制我计划交给她。"

    # TODO 文竹坐姿和期待动作缺失：现有惊喜表情占位。
    hide duou
    hide c2a_guest
    scene c2a_club_back with dissolve
    show wenzhu_surprise as wenzhu at c2a_place(960) with chara_trans
    # （眼睛亮起来）
    # word: p_6f77b2ef; node: c2a_p_6f77b2ef
    wz "！"

    # TODO 无低头动作，暂用文竹犹豫的表情。
    show wenzhu_doubt as wenzhu at c2a_place(960) with chara_trans
    # （又低下头，有点犹豫）
    # word: p_7ac7b892; node: c2a_p_7ac7b892
    wz "……"

    hide wenzhu
    scene c2a_club_front with dissolve
    show duou_reliable as duou at c2a_listen(650)
    show c2a_moxi_placeholder as c2a_guest at c2a_place(1320)
    with dissolve
    # word: p_5dc8cf06; node: c2a_p_5dc8cf06
    c2a_moxi "那下午乐队演出，加上展览和咖啡馆，晚上再集中做晚会？"
    # word: p_52568467; node: c2a_p_52568467
    "这样我觉得不错。"

    show duou_smile as duou at c2a_place(650) with chara_trans
    # word: p_5000e1db; node: c2a_p_5000e1db
    duou "嗯，先按这个思路来。错开时间，大家也能去看看其他组的成果。"
    # word: p_29252513; node: c2a_p_29252513
    "之前出现过工作人员忙的昏天黑地的情况。大家首先是青枫的一员，其次才是工作人员。"
    # word: p_2c6b8fce; node: c2a_p_2c6b8fce
    "别从早忙到晚，最后自己没能享受嘉年华。"

    hide c2a_guest
    show duou_smile as duou at c2a_listen(650)
    show xiquan_happy as xiquan at c2a_hop(1320)
    with chara_trans
    # （兴奋的笑）
    # word: p_3e215ed5; node: c2a_p_3e215ed5
    xq "尤其是组织部，我们要争取人权！"

    show xiquan_happy as xiquan at c2a_listen(1320)
    show duou_smile2 as duou at c2a_place(650)
    with chara_trans
    # （微笑）
    # word: p_08d1a7d0; node: c2a_p_08d1a7d0
    duou "所以布场尽量提前一天完成。你可以先着手准备了，汐泉。"

    show duou_smile2 as duou at c2a_listen(650)
    show xiquan_however as xiquan at c2a_place(1320)
    with chara_trans
    # （不情愿，叹气）
    # word: p_47cd029d; node: c2a_p_47cd029d
    xq "怎么又绕回干活了......"

    hide duou
    hide xiquan
    with dissolve
    # word: p_3beedb83; node: c2a_p_3beedb83
    "白板上的空格逐渐被填满。我本来只打算旁听，却也不知不觉地记了几行笔记。"
    # word: p_208db262; node: c2a_p_208db262
    "那些原本只能在网上看到的东西，竟然真的可以被拿来在会议上进行讨论，而且讨论的时候，大家都很认真。"

    show screen c2a_board
    with Dissolve(0.4)
    pause 0.9
    # word: p_2106a014 （镜头逐渐集中到写满内容的白板上，周围社员的讨论声逐渐变小，进入高中回忆）
    # word: p_44caa5bd （切一个沉重。带点悲伤感的音乐）

    hide screen c2a_board
    scene c2a_highschool_memory with Dissolve(0.7)
    # word: p_1a05d815; node: c2a_p_1a05d815
    "不知为什么，我想起高中时那间普通教室。"
    # word: p_4afe3740; node: c2a_p_4afe3740
    "有人翻到我桌肚里的漫画，说“你还看这个啊”。"
    # word: p_4cfa2efe; node: c2a_p_4cfa2efe
    "有人笑着模仿动画台词，故意用夸张的腔调。"
    # word: p_6454d87a; node: c2a_p_6454d87a
    "他们以调侃我取乐，将原本洋溢着青春气息的文字扭曲成令人作呕的声响。"
    # word: p_3d74711c; node: c2a_p_3d74711c
    "而我却找不到一个哪怕同情我的人。"
    # word: p_01297211; node: c2a_p_01297211
    "那时的我不得不学着以隐藏来保护自己。"

    scene c2a_club_front
    show screen c2a_board
    with Dissolve(0.8)
    # word: p_4d1542d8; node: c2a_p_4d1542d8
    "可现在，白板上写着的这些词——cos、同人画、宅舞、音乐……"
    # word: p_41d035d4; node: c2a_p_41d035d4
    "它们被认真写在会议议题里。被大家认真讨论，被大家认真对待。"

    hide screen c2a_board with dissolve
    # word: p_47762b11; node: c2a_p_47762b11
    "我低下头，把刚才没记完的几行补上。"
    # word: p_037d47fe （BGM回到一开始轻松一点的工作音乐）
    # word: p_1d4aa632; node: c2a_p_1d4aa632
    "渡鸥学姐等旁边的交流停下来，翻到了下一项。"

    show duou_reliable as duou at c2a_place(650) with dissolve
    # word: p_78dd3f96; node: c2a_p_78dd3f96
    duou "还有风芩组。北谣，你们之前说的年度回顾手书，现在能确认了吗？"

    # TODO 北谣立绘缺失：学长纯暗色剪影占位。
    show duou_reliable as duou at c2a_listen(650)
    show c2a_senior_placeholder as c2a_guest at c2a_enter(1320, 1)
    with dissolve
    # word: p_48278f8d; node: c2a_p_48278f8d
    c2a_beiyao "短一点可以，三分钟左右。让风芩带大家回顾这一年的活动，放在晚会前半段或者后半段都可以。"

    show duou_reliable2 as duou at c2a_place(650) with chara_trans
    # word: p_26fa45cd; node: c2a_p_26fa45cd
    duou "好，需要用哪些活动照片之类的素材，也一起列一下。"

    show duou_reliable2 as duou at c2a_listen(650) with chara_trans
    # word: p_0ebb6f1a; node: c2a_p_0ebb6f1a
    c2a_beiyao "收到喵。"

    hide c2a_guest
    show duou_reliable2 as duou at c2a_listen(650)
    show xiquan_sneaky as xiquan at c2a_place(1320)
    with chara_trans
    # （坏笑）
    # word: p_75140557; node: c2a_p_75140557
    xq "哪来的猫娘？"

    hide xiquan
    show c2a_senior_placeholder as c2a_guest at c2a_place(1320) with dissolve
    # word: p_7e579a54; node: c2a_p_7e579a54
    c2a_beiyao "……"

    hide c2a_guest
    show duou_smile as duou at c2a_place(650) with chara_trans
    # word: p_4995339d; node: c2a_p_4995339d
    "笑声里，渡鸥学姐把白板上的几个圈一一补全。"
    # word: p_5b402290; node: c2a_p_5b402290
    "哪些可以开始准备，哪些还要确认，她都考虑到了。"
    # word: p_7582c7fc; node: c2a_p_7582c7fc
    "原本乱糟糟的想法，在渡鸥学姐的修剪与扩展下，终于整理成了一幅清晰的蓝图。"

    hide duou
    scene c2a_club_back with fade
    show screen c2a_caption("散会之后")
    # word: p_54e982d7 （切换散会后的活动室，可以和前面做点区分，比如前面加些人影这边去掉之类的）
    # word: p_74d027cd; node: c2a_p_74d027cd
    "椅子被推回桌边，活动室里的人渐渐少了。渡鸥学姐把组织部的人叫到一起，开始分派接下来的工作。"
    # word: p_73ab9d37; node: c2a_p_73ab9d37
    "有人熟悉场地，接走了场地和设备的确认；有人在别的组有认识的同学，刚好方便对接。"
    # word: p_548a1118; node: c2a_p_548a1118
    "我站在旁边，听见一个个名字被叫到，有些期待，又逐渐转为一点小小的失落。"
    # word: p_5f4adfdc; node: c2a_p_5f4adfdc
    "但是我又不知道自己能主动提出做些什么，只好对着自己的笔记发呆。"

    show duou_reliable as duou at c2a_enter(1050, 1) with dissolve
    # （询问，视线看过来）
    # word: p_3c0bead0; node: c2a_p_3c0bead0
    duou "落鸢，你下周课多吗，忙不忙？"
    # word: p_5f2b8135; node: c2a_p_5f2b8135
    ly "还好，有时间。"
    # word: p_58373552; node: c2a_p_58373552
    duou "这边有一项对接工作，暂时还没有合适的人选。所以我想……"
    # word: p_6960fe00; node: c2a_p_6960fe00
    ly "……但是，我以前没做过，可能会有不懂的地方……"

    show duou_smile as duou at c2a_place(1050) with chara_trans
    # （微笑）
    # word: p_738550ea; node: c2a_p_738550ea
    duou "没关系的，有问题及时和我说，我会带着你们新人的。"

    show duou_reliable2 as duou at c2a_place(1050) with chara_trans
    # word: p_5d08aeb0; node: c2a_p_5d08aeb0
    duou "你的工作就是持续跟进，确认他们的进度。"
    # word: p_1a981cd2; node: c2a_p_1a981cd2
    "他们有需要组织部提供帮助的地方及时反馈给我，我这边会让负责的人处理。"
    # word: p_523834ad; node: c2a_p_523834ad
    ly "就是，帮两边传达信息？"
    # word: p_6ccb16dd; node: c2a_p_6ccb16dd
    duou "是这样没错，不过还要确认对方正确理解我们的意思。"

    show duou_reliable2 as duou at c2a_listen(700)
    show xiquan_smile as xiquan at c2a_enter(1370, 1)
    with chara_trans
    # （微笑）
    # word: p_39df3bd7; node: c2a_p_39df3bd7
    xq "不能当没有感情的转发机器。还要负责翻译一下。"

    hide xiquan with dissolve
    show duou_reliable as duou at c2a_place(1050) with chara_trans
    # word: p_032a2ea5; node: c2a_p_032a2ea5
    "我跟着笑了一声，再看向那张任务表，心里还是有些发紧。"
    # word: p_5dd96524; node: c2a_p_5dd96524
    "在群里跟着发“收到”和与一个不熟的学长对接具体工作，完全是两回事。"

    show c2a_wait_shade with dissolve
    # word: p_36c52aae; node: c2a_p_36c52aae
    "如果我做不好的话……"

    hide c2a_wait_shade with dissolve
    show duou_smile as duou at c2a_place(1050) with chara_trans
    # word: p_749f0ff8; node: c2a_p_749f0ff8
    duou "下周五晚上之前，把初步情况发给我。时间很多，慢慢来，不用着急。"
    # word: p_6ab9c06f; node: c2a_p_6ab9c06f
    ly "好的。"
    # word: p_7996ca98; node: c2a_p_7996ca98
    "我说得比想象中快。大概是怕再犹豫一会儿，心里就要打退堂鼓了。"
    # word: p_40df5fdf （BGM停止）

    hide screen c2a_caption
    return


# 11月9日 · 手书对接、售货机旁的谈话与回信
label C2a_1109:

    scene c2a_dorm_day with fade
    show screen c2a_caption("11月9日 · 上午")
    # word: p_258b720f （11月9日，切换宿舍场景）
    # word: p_4f073061; node: c2a_p_4f073061
    "第二天，渡鸥学姐没有再加什么任务，只是把北谣学长的QQ好友推了过来。"
    # word: p_6520fef7; node: c2a_p_6520fef7
    "我看着那个有些眼熟的头像，郑重地点下了添加好友。"
    # word: p_28b05b1f; node: c2a_p_28b05b1f
    ly "第一次正式工作，总得好好做才行。"

    $ contact_add_friend("beiyao")
    # word: p_3e7ee885; node: c2a_p_3e7ee885
    "北谣学长很快通过了好友申请。"
    # word: p_4f1c2274; node: c2a_p_4f1c2274
    "我在输入框里写下“学长你好”，想了想，又补了一个特别热情的表情。"
    # word: p_670f75b1; node: c2a_p_670f75b1
    ly "只有一句是不是显得太冷淡？可是突然说工作，又好像太生硬了。"
    # word: p_5409b1a3; node: c2a_p_5409b1a3
    "我把介绍改了又改，尽可能地让自己在表明来意的同时显得热情一些。"
    # word: p_6a72a3e7 （切换消息界面）

    call phonemsg_c2a_first_contact from c2a_after_phonemsg_c2a_first_contact

    # word: p_3d28dcc3 （退出消息界面）
    # word: p_5b91e3a8; node: c2a_p_5b91e3a8
    "我检查了一遍。热情，有礼貌，信息也说明白了，应该没有什么问题。"
    # word: p_1fefc32d （切换成平静，稍微有些凝重的音乐）

    show c2a_wait_shade with Dissolve(0.8)
    show screen c2a_caption("十分钟过去")
    # word: p_284c9908; node: c2a_p_284c9908
    "五分钟过去，聊天框里没有动静；十分钟过去，依然只有我那四条消息整整齐齐地排在那里。"

    show screen c2a_phone_insert()
    # word: p_174e9261; node: c2a_p_174e9261
    "我点开和学长的聊天界面，又退了出来。"

    hide screen c2a_phone_insert with chara_trans
    # word: p_5104311a; node: c2a_p_5104311a
    ly "应该是在上课吧。"

    # TODO 翻手机与翻课件动作缺失：暗幕与停顿表现反复确认。
    pause 0.25
    # word: p_08c86986; node: c2a_p_08c86986
    "我把手机倒扣在桌上，打开课件。刚看到第二页，又把手机翻了回来。"
    # word: p_0136a119; node: c2a_p_0136a119
    "还是没有回复。"
    # word: p_54918c66; node: c2a_p_54918c66
    ly "是我说“好厉害”显得太刻意了吗？毕竟我们昨天才第一次见面，突然这样夸别人，确实有点奇怪。"

    # TODO 梦龙立绘/招呼动作缺失：纯暗色学长剪影占位。
    show c2a_senior_placeholder as c2a_menglong at c2a_enter(1300, 1) with dissolve
    # word: p_01c62fe3; node: c2a_p_01c62fe3
    ml "哈基鸢，走，吃饭。"
    # word: p_39b7f0ee; node: c2a_p_39b7f0ee
    ly "等一下，我有工作。"
    # word: p_11215b13; node: c2a_p_11215b13
    ml "懂你意思。"

    # TODO 梦龙拎外套/落鸢跟上动作缺失：剪影离场后转到排队场景。
    show c2a_senior_placeholder as c2a_menglong at c2a_leave(1300)
    pause 0.45
    hide c2a_menglong
    scene c2a_canteen_queue with fade
    # word: p_3bbf5497; node: c2a_p_3bbf5497
    "他把外套拎起来。我犹豫了几秒，终于还是拿着手机跟了上去。"
    # word: p_4204716a; node: c2a_p_4204716a
    "在食堂排队的时候，我又发了一条。"
    # word: p_349afdce （切换消息界面）

    call phonemsg_c2a_follow_up from c2a_after_phonemsg_c2a_follow_up

    # word: p_6e45427f （退出消息界面）

    show c2a_wait_shade with dissolve
    # word: p_38840e29; node: c2a_p_38840e29
    "发完之后，我反而更加不安。"
    # word: p_1e36c626; node: c2a_p_1e36c626
    "这条是不是也算催促？嘴上说不着急，实际上又发了一次，怎么看都像在阴阳怪气。"
    # word: p_07cce9c7; node: c2a_p_07cce9c7
    "我想撤回，但是已经来不及了。"

    scene block_n2 with fade
    show screen c2a_caption("11月9日 · 晚上")
    # word: p_360c6a6d （当天晚上，切换校园夜景）

    show screen c2a_phone_insert()
    show screen c2a_group_reactions
    # word: p_7afb9c4c; node: c2a_p_7afb9c4c
    "热闹的群聊仍然在不停滚动，有人在问晚上吃什么，有人在骂教务排课。"
    # word: p_5e9bf4db; node: c2a_p_5e9bf4db
    "还有人正在急着赶晚上的晚课、实验、考试。"

    hide screen c2a_group_reactions with dissolve
    # word: p_2d236425; node: c2a_p_2d236425
    "只有我和学长的私聊，安静得像两个世界。"
    # word: p_73e53915 （萱宝的意见：过场动画：首先手机居于画面的一侧，然后另一侧可以滚动播放一些和群聊内容有关的画面or表情包。）

    hide screen c2a_phone_insert with chara_trans
    # word: p_5e097714 （切换消息界面）

    call phonemsg_c2a_duou_help from c2a_after_phonemsg_c2a_duou_help

    # word: p_56143e20 （退出消息界面）

    scene c2a_vending with fade
    show screen c2a_caption("活动室楼下 · 售货机旁")
    # word: p_3b3daca6 （切换活动室楼下，售货机旁）
    # word: p_7a6cf087 （切换夜晚专用的安静、舒缓音乐）

    # TODO 渡鸥售货机前站姿/日常服缺失：现有可靠差分占位。
    show duou_reliable as duou at c2a_enter(1120, 1) with dissolve
    # word: p_7b5a73bf; node: c2a_p_7b5a73bf
    "我到的时候，渡鸥学姐正站在自动售货机前。机器嗡嗡地响着，玻璃上倒映出走廊有些发白的灯光。"

    show duou_smile as duou at c2a_place(1120) with chara_trans
    # word: p_0debf45a; node: c2a_p_0debf45a
    duou "喝什么？"
    # word: p_2f46f9ff; node: c2a_p_2f46f9ff
    ly "我就不喝了，学姐。"

    show duou_smile2 as duou at c2a_place(1120) with chara_trans
    # （微笑）
    # word: p_44abac45; node: c2a_p_44abac45
    duou "要不要来一罐热可可？学校的这一款很不错。"

    # TODO 递热可可/拿咖啡动作和饮料 CG 缺失：微暖光色与现有微笑表情占位。
    show c2a_warm_light with Dissolve(0.6)
    # word: p_728ec3f2; node: c2a_p_728ec3f2
    "学姐递过来一罐热可可，自己留了一罐咖啡。"
    # word: p_30071a02; node: c2a_p_30071a02
    "暖暖的，捧在手里，稍微让人有了一点开口的勇气。"
    # word: p_7f0ab507; node: c2a_p_7f0ab507
    ly "是不是我说话的方式不对？或者是我太烦，惹学长不高兴了。"

    show duou_smile as duou at c2a_place(1120) with chara_trans
    # （安慰的笑容，带点无奈）
    # word: p_0e406bcb; node: c2a_p_0e406bcb
    duou "别急别急，先让我看看消息。"

    # TODO 缺递手机、俯身查看的双人 CG。左侧渡鸥，右侧只读手机特写。
    show duou_reliable as duou at c2a_place(640)
    show screen c2a_phone_insert()
    with dissolve
    # word: p_6382be6f; node: c2a_p_6382be6f
    "我把手机递了过去。"

    show duou_reliable3 as duou at c2a_place(640) with chara_trans
    # （认真专注，作思索状，稍微有些皱眉）
    # word: p_36eafbbc; node: c2a_p_36eafbbc
    duou "……"
    # word: p_025ef006; node: c2a_p_025ef006
    "那几条刚发时觉得很妥当的话，现在摊在学姐面前，每一个细节都显得格外刺眼。"

    show screen c2a_phone_insert(focus=1)
    show duou_surprise as duou at c2a_place(640) with chara_trans
    # （疑惑）
    # word: p_3160f66f; node: c2a_p_3160f66f
    duou "为什么后面要加个“我这边不急”？"
    # word: p_4b0c80c0; node: c2a_p_4b0c80c0
    ly "我怕催得太紧，让学长那边不方便。"

    show duou_stern as duou at c2a_place(640) with chara_trans
    # （认真，稍微有些严肃）
    # word: p_07344f13; node: c2a_p_07344f13
    duou "那你这边方便吗？"
    # word: p_463be0b6; node: c2a_p_463be0b6
    "我没有回答。从上午开始，我翻了多少次手机，已经数不清了。"

    show duou_reliable as duou at c2a_place(640) with chara_trans
    # word: p_2d4f5e6d; node: c2a_p_2d4f5e6d
    duou "这个任务是有期限的，你把要求和信息说清楚，也是在帮对方省事。"
    # word: p_730c8036; node: c2a_p_730c8036
    ly "那学长一直不回，是不是……"
    # word: p_77927c48; node: c2a_p_77927c48
    duou "可能是因为他在忙，也可能没看见，也可能他确实忘了。"

    show duou_reliable2 as duou at c2a_place(640) with chara_trans
    # （不确定，思索）
    # word: p_51f13e37; node: c2a_p_51f13e37
    "这些都得等他回了才知道。"

    show duou_smile as duou at c2a_place(640) with chara_trans
    # （微笑）
    # word: p_4c1b7540; node: c2a_p_4c1b7540
    duou "但是，对方还没有直接说你哪里不好。不要轻易否定自己。"
    # word: p_4c48220f; node: c2a_p_4c48220f
    "确实，那些让人坐立不安的情况，好像全是我自己想象出来的。"

    show duou_reliable as duou at c2a_place(640) with chara_trans
    # word: p_034d76be; node: c2a_p_034d76be
    duou "另外还有，你想问的东西太多，但是又没有问到要点上。"

    # TODO 暂无指手机动作，高亮落鸢询问进度的消息。
    show screen c2a_phone_insert(focus=0) with chara_trans
    # （指着手机上某一处）
    # word: p_3de6422f; node: c2a_p_3de6422f
    duou "比如这点。"
    # word: p_33b43915; node: c2a_p_33b43915
    "如果你问对方“目前进度怎样”，对方说“还行”，你能交差吗？"
    # word: p_397a4ddb; node: c2a_p_397a4ddb
    ly "不能……"
    # word: p_7beef018; node: c2a_p_7beef018
    duou "把问题精简一下。手书现在做到哪一步，什么时候能给我们一个预览版本，"
    # word: p_24673961; node: c2a_p_24673961
    "需要组织部提供什么。先问这三件就好。"

    show screen c2a_phone_insert(focus=1) with chara_trans
    # word: p_1acd7234; node: c2a_p_1acd7234
    duou "哦对了，还有，别说什么时间都可以。"

    show duou_confident as duou at c2a_place(640) with chara_trans
    # （认真坚定）
    # word: p_7919933a; node: c2a_p_7919933a
    "你也要上课、吃饭、休息，协商一个两边都有空的时间不是什么难事，而且是必要的。"
    # word: p_2c1d24d0; node: c2a_p_2c1d24d0
    ly "如果，学长还是没有回复呢？"

    hide screen c2a_phone_insert
    show duou_confident2 as duou at c2a_place(960)
    with dissolve
    # （自信）
    # word: p_069fb83e; node: c2a_p_069fb83e
    duou "如果还是一直没有回复的话，再来找我。我来帮你。"
    # word: p_2ddc926f; node: c2a_p_2ddc926f
    ly "我是想表现得好一点。但我不太会说话……"

    # TODO 走廊人群暂缺，留出右侧过道。
    show duou_reliable as duou at c2a_place(850) with dissolve
    # word: p_4db81dbd; node: c2a_p_4db81dbd
    "走廊另一头传来声响，几名下课的同学笑着经过。"
    # word: p_24dca971; node: c2a_p_24dca971
    "我往边上让了让，忽然发觉自己已经没有那么想逃回宿舍了。"
    # word: p_07aeb662; node: c2a_p_07aeb662
    ly "我以前发消息，别人不回的时候……一般就不再问了。"
    # word: p_127dc502; node: c2a_p_127dc502
    "话到这里，我停了一下。"
    # word: p_630d2dd9; node: c2a_p_630d2dd9
    ly "这次总不能因为我这样，就把青枫的事情，把大家的事情也耽误了。"

    show duou_smile2 as duou at c2a_place(850) with chara_trans
    # （温柔的笑容）
    # word: p_21b3d4f9; node: c2a_p_21b3d4f9
    duou "愿意把任务做好当然很好。但在青枫，你不用时刻在意其他人的眼光。"
    # word: p_47f9504e; node: c2a_p_47f9504e
    duou "你是来和大家一起做事的，有需要也可以直接说，会有人帮你的。"

    # TODO 无捧罐、喝可可动作差分，暂留双人对话机位。
    # word: p_2b30ddc2; node: c2a_p_2b30ddc2
    "热可可的罐口有点烫。我喝了一小口，好半天才点了点头。"
    # word: p_748d41fa; node: c2a_p_748d41fa
    ly "那我回去重新整理一下。"

    show duou_smile as duou at c2a_place(850) with chara_trans
    # （微笑）
    # word: p_03c78b5b; node: c2a_p_03c78b5b
    duou "好。按我说的再问一次，然后就去忙你自己的事。"
    # word: p_06259e61 （从前面“先让我看看消息”到这里，我的想法是做成那种静态立绘，有点像二游的那种过场。大体画面布局是落鸢在画面右下角（应该不露脸），把手机伸到画面中间，然后渡鸥站在男主左侧，头凑过来看手机上的聊天记录，然后表情和动作也在立绘的变化上体现。）
    # word: p_4f14d82c （切换消息界面）

    call phonemsg_c2a_clear_request from c2a_after_phonemsg_c2a_clear_request

    # word: p_2720dfde （退出消息界面）
    # word: p_2ead1659; node: c2a_p_2ead1659
    "按下发送，我下意识地屏住了呼吸。"
    # word: p_40c486ec; node: c2a_p_40c486ec
    "又想加一句“打扰了”，但还是把手收了回来。"

    show duou_reliable2 as duou at c2a_place(850) with chara_trans
    # （满意）
    # word: p_184654cb; node: c2a_p_184654cb
    duou "嗯，清楚多了。"
    # word: p_38a1ad9d; node: c2a_p_38a1ad9d
    ly "……总感觉有点不习惯。"

    show duou_nauty as duou at c2a_place(850) with chara_trans
    # （坏笑）
    # word: p_2c6df067; node: c2a_p_2c6df067
    duou "第一次嘛，以后会习惯的。汐泉第一次做对接任务的时候，差点急到哭出来。"
    # word: p_3026d802; node: c2a_p_3026d802
    ly "那我就先回去了，谢谢学姐。"

    show duou_smile as duou at c2a_place(850) with chara_trans
    # word: p_761135ae; node: c2a_p_761135ae
    duou "嗯，路上注意安全。"

    call C2a_1109_duou from c2a_after_1109_duou

    scene black with fade
    # word: p_08dbba7c （视角切换：风落鸢）

    scene c2a_dorm_night with dissolve
    show screen c2a_caption("11月9日 · 风落鸢")
    # word: p_68ef4a45 （切换宿舍场景）
    # word: p_09435ae6; node: c2a_p_09435ae6
    "我刚打开宿舍门，手机就振动了一下。"
    # word: p_42503e3f （切换消息界面）

    call phonemsg_c2a_beiyao_reply from c2a_after_phonemsg_c2a_beiyao_reply

    # word: p_6634c7a0 （退出消息界面）

    hide screen c2a_caption
    return


# 11月9日 · 燕渡鸥视角。通讯录由 contact_on_label 随本次调用暂时关闭。
label C2a_1109_duou:

    hide duou with dissolve
    show screen c2a_caption("11月9日 · 燕渡鸥")
    # word: p_7427a9ef （视角切换：燕渡鸥）
    # word: p_48673e2c; node: c2a_p_48673e2c
    "学弟的身影消失在楼下，我才低头点开和北谣的聊天框。"

    # TODO 直播截图缺失：仅保留原文描述，不虚构截图或播放直播。
    # word: p_53e6468f; node: c2a_p_53e6468f
    "刚才他在风芩组里转发的直播截图还挂着，附带一句相当热情的“塔菲今天好可唐”。"
    # word: p_2866d6e4; node: c2a_p_2866d6e4
    "我盯着那一行字，手指停了两秒。"
    # word: p_5906be54 （切换消息界面）

    call phonemsg_c2a_duou_reminder from c2a_after_phonemsg_c2a_duou_reminder

    # word: p_55e07a83 （退出消息界面）
    # word: p_51be79ad; node: c2a_p_51be79ad
    "我收起手机，重新拿起那罐没喝完的咖啡。"
    # word: p_049cc049; node: c2a_p_049cc049
    "太用力了。"
    # word: p_5e3bb039; node: c2a_p_5e3bb039
    "他今天一直在说自己哪里做得不好，连找我帮忙，都像是给人添了很大的麻烦一样。"
    # word: p_23d5482d; node: c2a_p_23d5482d
    "把每一个表情、每一句回复都照顾得很周到，却没有给自己留一点喘气的地方。"

    scene c2a_club_back
    show c2a_memory_shade
    with Dissolve(0.7)
    # word: p_64b978db; node: c2a_p_64b978db
    "这让我想起刚进组织部的自己。我刚刚没有和学弟说，其实我第一次工作也报错了材料数量。当时我急得连话都说不完整。"
    # word: p_77813d78; node: c2a_p_77813d78
    "那时候的南曦学姐也是先安慰我，等我把情况讲清楚，才带我去重新清点。"

    # TODO 回忆中南曦的安慰动作暂用剪影。
    show c2a_nanxi_placeholder as c2a_guest at c2a_place(960) with dissolve
    # word: p_62e53733; node: c2a_p_62e53733
    c2a_nanxi "青枫是个包容的大家庭，在这里新人有足够的机会去试错和成长。"

    scene c2a_vending
    show c2a_warm_light
    with Dissolve(0.7)
    # word: p_6bd96ede; node: c2a_p_6bd96ede
    "我希望落鸢也能慢慢知道这一点。"
    # word: p_349951f6; node: c2a_p_349951f6
    "只是，原本准备顺便问他吃没吃晚饭，最后竟然忘了。"
    # word: p_77e60ead; node: c2a_p_77e60ead
    "可惜他已经走远了，我总不能又把人喊回来。"

    # 这里仍为渡鸥第一视角，不在画面中添加自己的正面立绘。
    # （无奈地笑）
    # word: p_756b9129; node: c2a_p_756b9129
    duou "一切都可以慢慢来呀……希望他之后能明白吧。"
    # word: p_457fe00d （BGM停止）

    hide screen c2a_caption
    return


# 11月10日 · 线上会议后的晚安
label C2a_1110:

    scene c2a_dorm_night with fade
    show screen c2a_caption("11月10日 · 晚上")
    # word: p_1c65f603 （11月10日，切换宿舍场景）
    # word: p_3edb549a; node: c2a_p_3edb549a
    "约好的时间刚到，北谣学长就把一份清单发了过来。我们开着线上会议，把手书的制作计划和需要的素材过了一遍，过程很轻松，只用了不到10分钟时间。"
    # word: p_54f7b168; node: c2a_p_54f7b168
    "结束了和学长的对接之后，渡鸥学姐立马发了消息过来。"
    # word: p_47ae6264 （切换消息界面）

    call phonemsg_c2a_duou_goodnight from c2a_after_phonemsg_c2a_duou_goodnight

    # word: p_0a2460b4 （退出消息界面）
    # word: p_745ea1fd; node: c2a_p_745ea1fd
    ly "真想不到，看上去那么可靠的学姐也会因为工作失误急得团团转。"
    # word: p_63059dfe; node: c2a_p_63059dfe
    ly "话说学姐急得团团转会是什么样子呢？"
    # word: p_6cb35724; node: c2a_p_6cb35724
    ly "感觉会很......可爱。"
    # word: p_0ef8498d; node: c2a_p_0ef8498d
    "我想象着，忍不住对着电脑笑出了声。龙哥转过头，一脸疑惑的样子。"

    # TODO 梦龙回头动作缺失：沿用纯暗色剪影占位。
    show c2a_senior_placeholder as c2a_menglong at c2a_enter(1320, 1) with dissolve
    # word: p_1925db36; node: c2a_p_1925db36
    ml "哈基鸢，你的工作还挺快乐。"
    # word: p_3a80d997; node: c2a_p_3a80d997
    ly "呃，没什么，只是想到了好笑的事。"

    hide screen c2a_caption
    return


# 11月13日 · 手书汇报与初审安排
label C2a_1113:

    scene c2a_dorm_night with fade
    show screen c2a_caption("11月13日 · 周五晚上")
    # word: p_38f6e5ef （11月13日，切换消息界面）
    # word: p_175aca0d; node: c2a_p_175aca0d
    "到了周五晚上，我把风小芩手书节目的初步情况，包括制作思路、节目时长、材料清单等统统整合在一起，汇报给了渡鸥学姐。"

    call phonemsg_c2a_report from c2a_after_phonemsg_c2a_report

    # 保留原稿中的内心旁白。返回同一聊天时，由消息系统回填前文。
    # word: p_7ff7b198; node: c2a_p_7ff7b198
    "我有点想笑，但又觉得心里松快了些。"

    call phonemsg_c2a_report_end from c2a_after_phonemsg_c2a_report_end

    # word: p_1227af4f （退出消息界面）

    # 关闭手机后，延续当晚宿舍背景。
    # word: p_150f2a73 （切换宿舍场景）
    # word: p_6031eb64; node: c2a_p_6031eb64
    "向渡鸥学姐汇报完工作之后，我终于长舒了一口气。"

    # TODO 梦龙日常/邀约动作缺失：继续使用剪影占位。
    show c2a_senior_placeholder as c2a_menglong at c2a_enter(1320, 1) with dissolve
    # word: p_3e59b941; node: c2a_p_3e59b941
    ml "总算忙完了，哈基鸢？"
    # word: p_61532443; node: c2a_p_61532443
    ly "今天该回的都回完了。"
    # word: p_1fadc0df; node: c2a_p_1fadc0df
    ml "那上号？"
    # word: p_6fd37c62; node: c2a_p_6fd37c62
    ly "必须的呀，都是同龄人……"
    # word: p_3b999ad9; node: c2a_p_3b999ad9
    "毕竟渡鸥学姐也说了，工作之余，也要忙好自己的生活。"

    hide screen c2a_caption
    return


# 12月3日 · 几周后的工作日常
label C2a_1203:

    scene black with fade
    show screen c2a_caption("12月3日")
    # word: p_799a4e53 （12月3日，切换无场景）
    # word: p_10fc7cc8 （切换轻快的工作小曲）
    # word: p_7b6527f0; node: c2a_p_7b6527f0
    "手书分镜和素材目录陆续确定，第一阶段的对接总算告一段落。"
    # word: p_437c2062; node: c2a_p_437c2062
    "当然，中间也不是一帆风顺的。有一次我把文件发错了人，直到汐泉学姐的“？”发来，我才发现自己点错了头像。"
    # word: p_25b51d8d; node: c2a_p_25b51d8d
    "当时北谣学长安慰我说，他以前也把直播截图当文件发给过社长。"
    # word: p_2aa815eb; node: c2a_p_2aa815eb
    ly "……这种事情就不用互相安慰了吧。"

    # TODO 场地联络与核对材料的动作差分暂缺，入画时切到活动室。
    # word: p_1cc08e0e; node: c2a_p_1cc08e0e
    "之后，我又帮渡鸥学姐做了几次场地联络和材料核对。"

    scene c2a_club_back with dissolve
    # word: p_7894de93 （切换活动室场景）

    # TODO 南曦立绘/找排班表动作缺失：文竹纯暗色剪影占位。
    show c2a_nanxi_placeholder as c2a_guest at c2a_enter(1140, 1) with dissolve
    # word: p_1ef94fb8; node: c2a_p_1ef94fb8
    c2a_nanxi "哎呀，我的排班表怎么又找不到了。"
    # word: p_5c518821; node: c2a_p_5c518821
    ly "是咖啡馆最新的那份吗？学姐你之前设在群精华里了。"
    # word: p_65a6d1d8; node: c2a_p_65a6d1d8
    c2a_nanxi "真的有欸！落鸢，你现在工作很熟练了嘛。"
    # word: p_75276893; node: c2a_p_75276893
    ly "只是刚好记得……"
    # word: p_04d298d5; node: c2a_p_04d298d5
    "接上大家的一句话，似乎……也没有那么难？"
    # word: p_4db2f5c5 （BGM停止）

    hide screen c2a_caption
    return


# 12月27日 · 例会散场，一起去食堂
label C2a_1227:

    scene c2a_club_front with fade
    show screen c2a_caption("12月27日 · 傍晚")
    # word: p_7942179b （12月27日，切换活动室背景）
    # word: p_44c785a5 （切换宁静的夜晚小曲）

    # TODO 缺收拾东西的动作和日常服，以现有渡鸥立姿占位。
    show duou_reliable as duou at c2a_place(1050) with dissolve
    # word: p_13ad28ba; node: c2a_p_13ad28ba
    "组织部的例会结束时，窗外已经暗了。我还站在门边，等着渡鸥学姐收拾好东西。"

    show duou_surprise as duou at c2a_place(1050) with chara_trans
    # （疑惑）
    # word: p_7cd5a60e; node: c2a_p_7cd5a60e
    duou "落鸢，你怎么还不回去？"
    # word: p_61874700; node: c2a_p_61874700
    ly "学姐不是也要去食堂吃晚饭吗？可以一起走。"
    # word: p_43987966; node: c2a_p_43987966
    "话刚说完，我就有些后悔。好像应该先问她有没有别的安排。"

    show duou_smile as duou at c2a_place(1050) with chara_trans
    # word: p_2897ff82; node: c2a_p_2897ff82
    duou "好，等我把门锁好。"

    # TODO 暂无锁门动作，先切门口，再到楼下。
    hide duou
    scene c2a_club_door with dissolve
    pause 0.35
    scene c2a_vending with fade
    show duou_reliable as duou at c2a_enter(1080, 1)
    show c2a_warm_light
    with dissolve
    # word: p_06f7337b （切换活动室楼下背景）
    # word: p_221588d2; node: c2a_p_221588d2
    "走到自动售货机旁时，学姐忽然停了一下。"

    show duou_smile as duou at c2a_place(1080) with chara_trans
    # （微笑）
    # word: p_64092783; node: c2a_p_64092783
    duou "最近你做得不错，落鸢。"
    # word: p_701c6260; node: c2a_p_701c6260
    ly "最近的工作很轻松，也没什么……"

    show duou_reliable2 as duou at c2a_place(1080) with chara_trans
    pause 0.25
    show duou_confident as duou at c2a_place(1080) with chara_trans
    # （思考了一下，然后自信的肯定）
    # word: p_498a85b5; node: c2a_p_498a85b5
    duou "不是工作，就是你最近跟人沟通的方式变得不一样了，没有再像以前一样。"
    # word: p_2c276b24; node: c2a_p_2c276b24
    "我愣了一下。"
    # word: p_7080db6d; node: c2a_p_7080db6d
    ly "这个也算？"

    show duou_smile2 as duou at c2a_hop(1080) with chara_trans
    # （激动，兴奋）
    # word: p_7af4317d; node: c2a_p_7af4317d
    duou "当然算！"

    show duou_smile2 as duou at c2a_place(1080) with chara_trans
    # word: p_7a768ad3; node: c2a_p_7a768ad3
    "渡鸥姐看起来有点高兴。我不知道该怎么接，只好跟着笑了一声。"
    # word: p_3d4bc28f; node: c2a_p_3d4bc28f
    ly "那，是渡鸥姐教得确实很有用。"

    show duou_smile as duou at c2a_place(1080) with chara_trans
    # （笑）
    # word: p_4347c60d; node: c2a_p_4347c60d
    duou "……诶，这句可不是我教的。"

    # TODO 两人步行与食堂远景缺失：转到现有夜路，保持并肩谈话的近景距离。
    scene block_n1
    show duou_smile as duou at c2a_place(1080)
    show c2a_warm_light
    with dissolve
    # word: p_42aebb9e; node: c2a_p_42aebb9e
    "食堂就在前面，学姐也没有走得很快。"
    # word: p_53498c89; node: c2a_p_53498c89
    ly "学姐，汐泉姐说，今天一楼有那个很好吃的炸鸡排。"

    # TODO 无奔跑动作差分，暂用笑脸快速横移离场。
    show duou_smile2 as duou at c2a_run_out
    # （兴奋，立绘快速横移作出奔跑的感觉）
    # word: p_01b8134d; node: c2a_p_01b8134d
    duou "啊，那我们要稍微快一点，去晚了可能就没了。跑起来！"

    hide duou with chara_trans
    # word: p_4e32d10f; node: c2a_p_4e32d10f
    "渡鸥笑了。工作之外，她的身上一直带着那种轻松活泼的感觉。"
    # word: p_4956a0fd; node: c2a_p_4956a0fd
    "让人很温暖，像是冰天雪地里换来春日的精灵。"
    # word: p_7ab37ebe; node: c2a_p_7ab37ebe
    ly "好。"

    # TODO 无收起手机和跟上的动作差分，留夜路空镜至本节收黑。
    # word: p_6276e4b7; node: c2a_p_6276e4b7
    "我把手机揣进兜里，跟上了她的脚步。"
    # word: p_2828c194 （BGM停止）

    hide screen c2a_caption
    return
