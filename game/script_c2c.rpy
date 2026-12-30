# 第二章第三节 · 附中研学
# Word：C2-3（剧本）（按C1-3格式·保留原色）.docx
# SHA-256: d7e3f83bfd4c5cabdf3d312ecb907dce91269880d29b9c3086cf33e37f065036
# 入口 call C2c。先 4 月 13 日南门，再 call 4 月 12 日夜，返回同一机位。
# 聊天在 message.rpy 的 C2c 段，特写在 c2c_inserts.rpy。沿用 C2b 的变换和手机。
# 静音制作稿：蓝色备注与音效指示保留在发生处；不自动播放 BGM、音效和语音。
# TODO 楚婕暂用文竹的黑色剪影，含倒影和车窗镜头。原稿差分备注留作后续绘制参考。
# 编号学生、同学只作画外发言，群聊头像与场景道具独立于立绘。

define c2c_chu = Character("楚婕", what_prefix="「", what_suffix="」")
define c2c_teacher = Character("老师", what_prefix="「", what_suffix="」")
define c2c_student_a = Character("学生A", what_prefix="「", what_suffix="」")
define c2c_student_b = Character("学生B", what_prefix="「", what_suffix="」")
define c2c_students = Character("学生们", what_prefix="「", what_suffix="」")
define c2c_class_a = Character("同学A", what_prefix="「", what_suffix="」")
define c2c_class_b = Character("同学B", what_prefix="「", what_suffix="」")

# 文竹原标签已含 chara_zoom；按现有半身镜头裁切，避免再次缩放。
image c2c_wenzhu_shadow = Transform("wenzhu", crop=(220, 100, 960, 980), matrixcolor=TintMatrix("#000000"))
image c2c_chujie = "creator_virtual_483b61ba3dd444b8a5ab"

image c2c_stairs = "creator_virtual_29ec516435b74a918657"    # 占位：梧桐巷停电的楼道
image c2c_window = "creator_virtual_e0e97fa1f4574fb5a1a1"    # 占位：大巴车窗前景
image c2c_light = "creator_virtual_8b6ead451c1a41cba083"    # 占位：楼道手电光斑
image c2c_crane = "creator_virtual_a80c96388f544ba0a644"    # 占位：车窗指绘纸鹤
image c2c_pink = "creator_virtual_2119c077b21b44a78663"    # 占位：小楚不想上学／粉发头像
image c2c_check = "creator_virtual_ddfc25ee77f44ec3ab7e"    # 占位：访校名单勾记
image c2c_glass = "creator_virtual_beb989e988e6436eb543"    # 占位：活动区玻璃门
image c2c_pin = "creator_virtual_ddda0fe1aee84430b5ed"    # 占位：楚婕手中徽章
image c2c_tree = "creator_virtual_92424efd41bd4336aab5"    # 占位：合照前景树干
image c2c_code = "creator_virtual_0b800b4803e04900ba74"    # 占位：导员发的群码示意
image c2c_shine = "creator_virtual_efcbcef5716443818d28"    # 占位：眼神高光
image c2c_bg_gate = "creator_virtual_bb7caf931d4c4d87ba06"    # 占位：春日／校园南门
image c2c_bg_hall = "creator_virtual_d9b7d8988c85446da932"    # 占位：校史馆／入口
image c2c_bg_plaza = "creator_virtual_b80203cc0fe24e6bb4e2"    # 占位：主图书馆／广场树荫
image c2c_bg_queue = "creator_virtual_e3efae1cb4f7485483aa"    # 占位：二楼食堂／打菜窗口
image c2c_bg_table = "creator_virtual_0b94d6738d8a49e087e9"    # 占位：食堂／靠窗双人座
image c2c_bg_lab = "creator_virtual_f313c38a72d944d28cb2"    # 占位：实验楼／校舍外
image c2c_bg_studio = "creator_virtual_301dc1a7e77c4a41a141"    # 占位：社团区／玻璃门与练习室
image c2c_bg_photo = "creator_virtual_902f2a9cfc6445da914c"    # 占位：活动区外／合影点
image c2c_bg_night = "creator_virtual_90de286dae354631ba08"    # 占位：夜晚／落鸢宿舍
image c2c_extra_adult = "creator_virtual_4d044d8311b744b1862d"    # 占位：班主任
image c2c_extra_mc = "creator_virtual_119c9d0a6ced4e839dcf"    # 占位：风落鸢／举牌合影
image c2c_extra_ml = "creator_virtual_d8ecc2cc878f412fbbb3"    # 占位：梦龙／寝室

# 站姿、坐姿、特写共用同一个 tag。显式恢复朝向、旋转与缩放，避免继承上一动作。
transform c2c_place(x=960, y=566, size=1.0):
    anchor (0.5, 0.5)
    pos (x, y)
    zoom size xzoom 1.0 rotate None
    offset (0, 0) alpha 1.0
    matrixcolor IdentityMatrix()

transform c2c_enter(x, side=1, y=566):
    c2c_place(x, y)
    alpha 0.0 xoffset side * 295
    easeout 0.38 alpha 1.0 xoffset 0

transform c2c_step(x, y=566, size=1.0):
    anchor (0.5, 0.5)
    alpha 1.0 xzoom 1.0 rotate None
    matrixcolor IdentityMatrix()
    ease 0.4 xpos x ypos y zoom size offset (0, 0)

transform c2c_turn(x=960, y=566, tilt=4.0):
    c2c_place(x, y)
    easeout 0.28 rotate tilt

transform c2c_bob(x=960, y=566, delta=14):
    c2c_place(x, y)
    ease 0.14 yoffset delta
    ease 0.2 yoffset 0

transform c2c_nods(x=960):
    c2c_place(x)
    block:
        ease 0.11 yoffset 14
        ease 0.14 yoffset 0
        repeat 2

transform c2c_give_way:
    c2c_place(960)
    ease 0.32 xpos 1110 yoffset -8
    ease 0.15 yoffset 0

transform c2c_run:
    parallel:
        easein 0.76 xpos 1770 zoom 0.76 alpha 0.0
    parallel:
        ease 0.12 yoffset -21
        ease 0.13 yoffset 0
        repeat 3

transform c2c_glance:
    c2c_place(1030)
    ease 0.28 zoom 1.10 xpos 940 ypos 596
    pause 0.3
    ease 0.24 rotate -3.0

transform c2c_reflected:
    c2c_place(1170, 532, 0.8)
    xzoom -1.0 alpha 0.40
    matrixcolor TintMatrix("#bad6e3")
    ease 1.35 rotate 4.0 xoffset 34

transform c2c_twirl:
    c2c_place(699, 599, 1.1)
    rotate -4.0
    ease 1.35 rotate 3.5 xoffset -34

transform c2c_glow:
    alpha 0.0
    ease 0.28 alpha 0.95
    ease 0.45 alpha 0.0

transform c2c_evening:
    matrixcolor TintMatrix("#ffdbb8") * BrightnessMatrix(-0.09)

transform c2c_day:
    matrixcolor BrightnessMatrix(0.12) * TintMatrix("#fff4e2")

transform c2c_depart:
    easein 1.33 xoffset -325 alpha 0.0

# 插镜与道具的转场，供 c2c_inserts.rpy 复用。

transform c2c_fall(delay=0, dx=0):
    alpha 0.0 yoffset -18 xoffset dx
    pause delay
    easeout 0.29 alpha 1.0 yoffset 0 xoffset 0

transform c2c_sway:
    alpha 0.0 rotate -8.0 xoffset 59
    ease 0.5 alpha 1.0 rotate 3.0 xoffset -14
    ease 0.38 rotate -3.0 xoffset 0

transform c2c_rattle:
    linear 0.07 xoffset -9
    linear 0.07 xoffset 9
    linear 0.07 xoffset 0
    repeat 2

transform c2c_list_scroll:
    yoffset 0
    ease 0.85 yoffset -188

transform c2c_searchlight:
    pos (328, 609)
    alpha 0.0
    ease 0.55 alpha 0.95
    ease 1.0 pos (687, 476)
    ease 0.81 pos (1017, 312)
    ease 0.34 pos (1215, 297) alpha 0.0

transform c2c_trace:
    crop (0, 0, 1, 311)
    ease 1.15 crop (0, 0, 444, 311)

transform c2c_roll:
    pos (510, 335) anchor (0.5, 0.5)
    rotate -32.0
    linear 0.95 rotate 27.0

transform c2c_fade_avatar:
    alpha 1.0
    ease 0.96 alpha 0.47

transform c2c_edge:
    xoffset -90
    ease 0.5 xoffset 0

transform c2c_practice(x, offset, delay):
    pos (x, 683) anchor (0.5, 1.0)
    pause delay
    ease 0.52 xoffset offset yoffset -10 rotate -7
    ease 0.38 xzoom 0.15 yoffset 0
    ease 0.4 xzoom -1.0 rotate 4
    ease 0.4 xoffset 0 rotate 0

# word: p_40857bbe · Chapter2-3
label C2c:
    call C2c_0413 from c2c_after_0413
    return


# 4月13日 · 南门举牌
label C2c_0413:
    # word: p_6b557f6d · 镜头 （4月13日，切换春日的校园，南大门）
    stop music
    stop sound
    stop voice
    $ c2c_contacts()
    scene c2c_bg_gate with Dissolve(0.8)
    show screen c2a_caption("4月13日 · 第二章 第三节")

    # word: p_001b948b · 音频预留（静音） （切轻快的校园日常BGM）
    # word: p_29a1aefc; node: c2c_p_29a1aefc
    "春日的阳光泼洒在校园里，温度不算高，照在人身上很舒服。"
    # word: p_60f245d8; node: c2c_p_60f245d8
    ly "看起来，今天穿得单薄点是个明智的选择。"

    # word: p_5229c744 · 差分 （画面右上角晃进来阳光下的一小块阴影）
    show screen c2c_sign(shadow=True)
    # word: p_70d64e6e; node: c2c_p_70d64e6e
    ly "阳光晒起来很舒服，但是......"

    # word: p_2b3fb85f · 音频预留（静音） （日常BGM突然停下，在下一句出现的同时，切成比较喜剧搞怪的BGM，用于这种喜剧性的倒霉瞬间）

    hide screen c2a_caption
    show screen c2c_sign()
    with hpunch
    # word: p_223051cf; node: c2c_p_223051cf
    ly "今天明明是周末吧！我为什么要站在校门口举牌子啊......"
    hide screen c2c_sign
    call C2c_0412 from c2c_back_to_gate
    call C2c_0413_gate from c2c_done_gate    # 附中三班
    call C2c_0413_museum from c2c_done_museum    # 校史馆和林荫道
    call C2c_0413_plaza from c2c_done_plaza    # 休息十分钟
    call C2c_0413_lunch from c2c_done_lunch    # 窗边与梧桐巷
    call C2c_0413_studio from c2c_done_studio    # 门外的半个舞步
    call C2c_0413_bus from c2c_done_bus    # 车窗上的纸鹤
    call C2c_0413_night from c2c_done_night    # 网友A与小野寺日向
    return


# 4月12日夜 · 年级群抽签
label C2c_0412:
    # word: p_3b700184 · 镜头 （前一天晚上，切换宿舍背景）
    stop music
    stop sound
    stop voice
    $ c2c_contacts()
    scene c2c_bg_night with fade
    show screen c2a_caption("4月12日 · 前一晚")

    # word: p_1e358239 · 音频预留（静音） （切换宁静舒缓的夜晚音乐）
    # word: p_14bdd82f; node: c2c_p_14bdd82f
    ly "明天就是周末了，做点什么好呢？"

    # word: p_3f37f8fd · 镜头 （手机好友列表往下滑，点开和渡鸥的私聊，最后几条是上次汇报乐队排练的消息）
    hide screen c2a_caption
    show screen c2c_friends()
    pause 1.28
    hide screen c2c_friends
    # 只展示上一次汇报的条目，不伪造新的渡鸥私聊。
    show screen c2b_context("duou")
    show screen c2c_last_report()
    with dissolve
    # word: p_08a82efa; node: c2c_p_08a82efa
    ly "说起来，海报和乐队那边确认好之后，最近真没有什么新任务了。"
    # word: p_2b22127b; node: c2c_p_2b22127b
    ly "组织部群里，除了安排工作，她一般也不怎么发言。"
    # word: p_74643e9a; node: c2c_p_74643e9a
    ly "大部分时候是汐泉姐在水群。"
    # word: p_737c41da; node: c2c_p_737c41da
    ly "难得能有个完整的周末......"

    # word: p_20216a92 · 音频预留（静音） （手机振动两下，BGM停）
    hide screen c2c_last_report
    hide screen c2b_context
    show screen c2c_news()
    # word: p_29c8846f; node: c2c_p_29c8846f
    "手机在此时有点不合时宜地振动起来，我连忙查看消息。"

    # word: p_00fae3c1 · 镜头 （切换消息界面，年级群）
    hide screen c2c_news

    call phonemsg_c2c_0412_visit from c2c_after_0412_visit    # 征集引导员

    # word: p_493433eb · 镜头 （过了许久，年级群静悄悄的没有任何回应）
    # 群里没有新回复，下一条继续之前让画面停在导员的消息上。
    show screen c2b_context("c2c_class")
    pause 1.55
    hide screen c2b_context

    call phonemsg_c2c_0412_draw from c2c_after_0412_draw    # 无人报名

    # word: p_1c7b5ba3 · 镜头 （抽签结果按顺序亮出来，前两个名字略过，最后一个停在“风落鸢”上）
    show screen c2c_draw()
    pause 1.90
    hide screen c2c_draw

    call phonemsg_c2c_0412_result from c2c_after_0412_result    # 抽签结果

    # word: p_6c656d51 · 镜头 （退出消息界面，切回宿舍）
    with dissolve
    # word: p_3fa1f2b5; node: c2c_p_3fa1f2b5
    "我放下手机，长长叹了一口气。"
    # word: p_3ef5e1ec; node: c2c_p_3ef5e1ec
    ly "“带一群陌生高中生参观校园”这种事情，就算放在galgame里面，也只能算某个无良作者临时塞进来的事件吧......"
    return


# 4月13日 · 附中三班
label C2c_0413_gate:
    # word: p_59e74a71 · 镜头 （回到现在，春日校园背景，南大门）
    scene c2c_bg_gate with fade
    show screen c2a_caption("4月13日 · 南大门")

    # word: p_21ce2a90 · 音频预留（静音） （大巴车停车、车门打开，学生们下车的说笑声渐渐近了）

    # word: p_2dc9e5c8; node: c2c_p_2dc9e5c8
    "南大门外停着几辆大巴，穿着校服的高三学生陆续下车。"

    hide screen c2a_caption
    show screen c2c_sign()
    # word: p_323ffddf; node: c2c_p_323ffddf
    "我举着写有“附中三班”的牌子，站在集合点旁边，努力让自己看起来像个可靠的大学生。"

    # word: p_45a9e03c · 音频预留（静音） （切轻快的校园日常BGM）
    # word: p_2ad79023; node: c2c_p_2ad79023
    ly "同学们这边集合，先按照名单点一下人数。"

    # word: p_3a7ab161; node: c2c_p_3a7ab161
    c2c_student_a "学长好！"

    # word: p_75b9c791; node: c2c_p_75b9c791
    c2c_student_b "学长，这个牌子可以给我玩一下吗？"
    # word: p_198eb2f5; node: c2c_p_198eb2f5
    ly "不可以。"

    # word: p_4732f3c0; node: c2c_p_4732f3c0
    c2c_student_b "好严肃。"
    # word: p_2b6897bd; node: c2c_p_2b6897bd
    c2c_student_a "感觉像班主任。"
    # word: p_01516d15; node: c2c_p_01516d15
    ly "......"
    # word: p_490fc0b9; node: c2c_p_490fc0b9
    ly "（我只是想正常完成工作，为什么会得到这种评价啊......）"

    # word: p_72d28210 · 音频预留（静音） （一阵急促的脚步声，接两声很轻的“借过、借过”）

    show c2c_chujie as c2c_cj at c2c_enter(942, -1)
    # word: p_7af02721; node: c2c_p_7af02721
    "就在我低头核对名单的时候，一个女孩子从队伍后面挤了过来。"

    # word: p_041f52db · 差分 （挥手打招呼，眼睛扑闪扑闪的）
    show c2c_chujie as c2c_cj at c2c_bob(942, 566, -16)
    # word: p_041f52db; node: c2c_p_041f52db
    c2c_chu "嗨，学长！"

    # word: p_59624920 · 差分 （歪着头，笑眯眯的）
    show c2c_chujie as c2c_cj at c2c_turn(942)
    # word: p_59624920; node: c2c_p_59624920
    c2c_chu "我们好不容易可以“逃”出来一回，没必要这么严肃嘛。"
    # word: p_1d127c8b; node: c2c_p_1d127c8b
    ly "唔 ，你是？"

    # word: p_594ded6d · 差分 （拍着胸脯，很自豪的样子）
    show c2c_chujie as c2c_cj at c2c_bob(942)
    # word: p_594ded6d; node: c2c_p_594ded6d
    c2c_chu "我叫楚婕哦。楚国的楚，婕妤的婕，是我们班的班长。"

    # word: p_404c872e · 镜头 （花名册上，落鸢的笔在“楚婕”旁边画了个勾。晚上还要用一次）
    show screen c2c_roster()
    # word: p_12dc2dc2; node: c2c_p_12dc2dc2
    "我在名单上找到了她的名字。"

    hide screen c2c_roster with chara_trans
    # word: p_7bbd2300; node: c2c_p_7bbd2300
    ly "（既然是班长，应该能帮忙管好纪律吧？）"
    # word: p_2317fe9f; node: c2c_p_2317fe9f
    ly "嗯，楚婕同学，那今天就麻烦你......"

    # word: p_08851ce4 · 差分 （抢在落鸢说完之前，双手合十，笑得特别灿烂）
    show c2c_chujie as c2c_cj at c2c_bob(960, 566, -25)
    # word: p_08851ce4; node: c2c_p_08851ce4
    c2c_chu "那今天就拜托学长啦。"
    # word: p_02d22d0c; node: c2c_p_02d22d0c
    ly "欸？"

    # word: p_1f6a0616 · 差分 （一脸理直气壮理所当然的样子）
    show c2c_chujie as c2c_cj at c2c_place()
    # word: p_1f6a0616; node: c2c_p_1f6a0616
    c2c_chu "我们毕竟是出来放松的欸，维持纪律这种事，一看就是学长的工作吧？"
    # word: p_21497909; node: c2c_p_21497909
    c2c_chu "还有，学长说话好像程序，冷冰冰的。"

    # word: p_36294cb2 · 差分 （凑近一点，手放在嘴边压低声音，好像是好心提醒）
    show c2c_chujie as c2c_cj at c2c_glance
    # word: p_36294cb2; node: c2c_p_36294cb2
    c2c_chu "这样可是不招女孩子喜欢的哦。"
    # word: p_241efe52; node: c2c_p_241efe52
    ly "......"
    # word: p_47d0c090; node: c2c_p_47d0c090
    "第一次对话就被这样评价，我忽然觉得今天会很漫长。"

    hide screen c2c_sign
    show c2c_chujie as c2c_cj at c2c_step(1190)
    # word: p_4f441e4a; node: c2c_p_4f441e4a
    "楚婕却像完全没有察觉我的沉默，背着手绕到牌子另一侧，歪头看我。"
    # word: p_73d39ef0; node: c2c_p_73d39ef0
    c2c_chu "学长，你叫什么名字？"
    # word: p_21b75218; node: c2c_p_21b75218
    ly "风落鸢。"

    # word: p_727d3d83 · 音频预留（静音） （BGM戛然而止，旁边人说笑的声音压到很低）
    pause 0.25

    # word: p_4662710c · 差分 （笑容停了一下，抬起头，仔细地打量落鸢）
    show c2c_chujie as c2c_cj at c2c_place(1190)
    # word: p_4662710c; node: c2c_p_4662710c
    c2c_chu "风落鸢......吗"

    pause 0.43
    # word: p_077d5f91; node: c2c_p_077d5f91
    "是我的错觉吗？她的语气中少了几分俏皮，尾音轻轻拖长，好像夹杂着疑惑和......激动？"
    # word: p_38e1a73b; node: c2c_p_38e1a73b
    ly "怎么了吗？"

    # word: p_7cdbfce1 · 差分 （眨眨眼，又笑了起来）
    show c2c_chujie as c2c_cj at c2c_bob(1190)
    # word: p_7cdbfce1; node: c2c_p_7cdbfce1
    c2c_chu "没什么，就是觉得这个名字很好听。"
    # word: p_5e3df9a8; node: c2c_p_5e3df9a8
    ly "谢谢。"

    # word: p_54b5f0c8 · 音频预留（静音） （日常BGM恢复）

    # word: p_72aac815 · 差分 （马上换回刚才俏皮的口吻）
    show c2c_chujie as c2c_cj at c2c_turn(1190, 566, -4)
    # word: p_72aac815; node: c2c_p_72aac815
    c2c_chu "学长，那你谈过恋爱没有呀？"
    # word: p_59ed7f4a; node: c2c_p_59ed7f4a
    ly "......？"
    # word: p_62b2d05e; node: c2c_p_62b2d05e
    "那一瞬间，我迅速回顾了我的一生，然后悲痛地发现......"

    # word: p_5417e560 · 镜头 （上一句说完画面直接切黑）
    hide c2c_cj
    scene black
    # word: p_67f6ccaa; node: c2c_p_67f6ccaa
    "好吧，完全没有，别说恋爱经历了，好像连暧昧经历都没有。"

    # word: p_238eca3d · 差分 （若有所思地点点头）
    scene c2c_bg_gate
    show c2c_chujie as c2c_cj at c2c_bob() with chara_trans
    # word: p_238eca3d; node: c2c_p_238eca3d
    c2c_chu "看起来，估计是没有了。"
    # word: p_397020a4; node: c2c_p_397020a4
    ly "我还什么都没说呢......"

    # word: p_479eb1a7 · 差分 （一脸坏笑，很懂的样子）
    show c2c_chujie as c2c_cj at c2c_turn()
    # word: p_479eb1a7; node: c2c_p_479eb1a7
    c2c_chu "那就是一定没有了。"
    # word: p_62b02167; node: c2c_p_62b02167
    ly "......"
    # word: p_5276165f; node: c2c_p_5276165f
    ly "（这个女孩，好难应付。）"

    show screen c2c_sign()
    show c2c_chujie as c2c_cj at c2c_step(828)
    # word: p_3dfec759; node: c2c_p_3dfec759
    "我把牌子举高了一点，试图用“工作中”的姿态结束这个话题。她却先笑着转回了队伍，叫住两个准备偷偷溜走的同学。"

    # word: p_35767784 · 差分 （左手抬起手里的手册，右手放在嘴边朝队尾招呼。刚才俏皮的声音一下子干脆起来）
    show c2c_chujie as c2c_cj at c2c_bob(828, 556, -12)
    # word: p_35767784; node: c2c_p_35767784
    c2c_chu "三班的先别跑，学长还没点完名。想去厕所的跟老师说一声，一会儿我帮你们留位置。"

    # word: p_46680e93 · 差分 （齐声）
    with vpunch
    # word: p_46680e93; node: c2c_p_46680e93
    c2c_students "是，班长！"

    hide screen c2c_sign
    show c2c_chujie as c2c_cj at c2c_place(828)
    # word: p_552635b3; node: c2c_p_552635b3
    "我对着名单数完最后一个人，抬头时，楚婕仍然在看我，嘴角的笑和方才有一点不一样。"
    # word: p_235f0ed5; node: c2c_p_235f0ed5
    ly "还有问题吗？"

    # word: p_6c34af8b · 差分 （身板挺直，表情装得很严肃，如果要搞笑一点可以装模做样敬个礼）
    show c2c_chujie as c2c_cj at c2c_bob(828)
    # word: p_6c34af8b; node: c2c_p_6c34af8b
    c2c_chu "暂时没有，学长继续。"
    # word: p_333b5d2b; node: c2c_p_333b5d2b
    "她把“暂时”两个字说得很确定。我却已经开始担心下午的自己了。"
    return


# 4月13日 · 校史馆和林荫道
label C2c_0413_museum:
    # word: p_7792e33b · 镜头 （切换校史馆入口背景）
    hide c2c_cj
    scene c2c_bg_hall at c2c_day with fade
    show screen c2a_caption("校史馆 · 入口")

    # word: p_60f2f815 · 音频预留（静音） （BGM稍微小声一点，人群的说话声小下去，能听见脚步在大厅里的回声）
    # word: p_2c38363d; node: c2c_p_2c38363d
    "按照流程，我先带他们去了校史馆。他们的班主任走在队伍最后，我则负责在前面控制速度和讲解路线。"
    # word: p_534364a7; node: c2c_p_534364a7
    ly "这边是校史馆，参观时请不要大声喧哗。参观完后从右侧出口出来集合，我们会去主图书馆前合影。"

    # word: p_7b222398 · 差分 （小声了一点）
    show c2c_chujie as c2c_cj at c2c_enter(1310) with chara_trans
    # word: p_7b222398; node: c2c_p_7b222398
    c2c_chu "学长，你平时也这么正式吗？"
    # word: p_7618de32; node: c2c_p_7618de32
    ly "看情况。"

    show c2c_chujie as c2c_cj at c2c_turn(1210)
    # word: p_66cc85cb; node: c2c_p_66cc85cb
    c2c_chu "那不正式的时候是什么样？"
    # word: p_7ea9f6b1; node: c2c_p_7ea9f6b1
    ly "不说话。"

    # word: p_7e5e4c45 · 差分 （没绷住，笑了出来）
    show c2c_chujie as c2c_cj at c2c_bob(1210, 566, -17)
    # word: p_7e5e4c45; node: c2c_p_7e5e4c45
    c2c_chu "那听起来更正式了嘛。"

    hide screen c2a_caption
    show c2c_chujie as c2c_cj at c2c_step(1080)
    # word: p_68d38cd4; node: c2c_p_68d38cd4
    "队伍里传来几声轻笑和窃窃私语。我假装没有听见，低头看流程表。楚婕却跟在我旁边，像找到新玩具一样继续发问。"

    show c2c_chujie as c2c_cj at c2c_place(1080)
    # word: p_62764588; node: c2c_p_62764588
    c2c_chu "学长，大学生活真的像宣传片里那样自由吗？"
    # word: p_680dc637; node: c2c_p_680dc637
    ly "总的来说，大学生活还是不错的。如果没有早八、满课、工训、DDL和各种临时通知的活动的话......"

    # word: p_57e47358 · 差分 （很失望，垮起个小猫批脸）
    show c2c_chujie as c2c_cj at c2c_bob(1080, 570, 23)
    # word: p_57e47358; node: c2c_p_57e47358
    c2c_chu "诶，听起来一点都不梦幻。"
    # word: p_5816b61f; node: c2c_p_5816b61f
    ly "梦幻的部分也有。比如随心所欲的周末，社团活动，校园祭，长假期等等。"

    show c2c_chujie as c2c_cj at c2c_turn(1080)
    # word: p_43234990; node: c2c_p_43234990
    c2c_chu "那学长参加社团了吗？"
    # word: p_3813aa0e; node: c2c_p_3813aa0e
    ly "参加了动漫社。"

    # word: p_41be4c4b · 差分 （星星眼，激动地好像在发光）
    show c2c_chujie as c2c_cj at c2c_bob(1080, 566, -24)
    show c2c_shine at c2c_glow:
        pos (1221, 218)
    # word: p_41be4c4b; node: c2c_p_41be4c4b
    c2c_chu "动漫社？"
    # word: p_459aa429; node: c2c_p_459aa429
    c2c_chu "是那种会办活动、出cos、唱歌跳舞的动漫社吗？"

    hide c2c_shine
    # word: p_18af5ab9; node: c2c_p_18af5ab9
    ly "差不多吧。我现在在组织部，主要负责活动流程、签到、场地和一些杂事。"

    # word: p_006a1071 · 差分 （故意学落鸢刚才讲解路线时的语气）
    show c2c_chujie as c2c_cj at c2c_place(1080)
    # word: p_006a1071; node: c2c_p_006a1071
    c2c_chu "原来学长是组织部员啊，怪不得说话这么像流程表。"
    # word: p_14753c71; node: c2c_p_14753c71
    ly "这算夸奖吗？"

    # word: p_4e7a3172 · 差分 （收起玩笑的表情，认真点头）
    show c2c_chujie as c2c_cj at c2c_bob(1080)
    # word: p_4e7a3172; node: c2c_p_4e7a3172
    c2c_chu "算，至少很可靠。"
    # word: p_0bcbedc2; node: c2c_p_0bcbedc2
    c2c_chu "学长平时都看什么番？"
    # word: p_7731acef; node: c2c_p_7731acef
    ly "都会看一点。"

    show c2c_chujie as c2c_cj at c2c_turn(1080)
    # word: p_7dfb21ea; node: c2c_p_7dfb21ea
    c2c_chu "那你会不会看那种，讲女孩子一起跳舞、上台演出的番？"
    # word: p_2c7b95a2; node: c2c_p_2c7b95a2
    ly "你是说偶像番，像Love Live!那种的？"

    # word: p_562503a7 · 差分 （连连点头）
    show c2c_chujie as c2c_cj at c2c_nods(1080)
    # word: p_562503a7; node: c2c_p_562503a7
    c2c_chu "对对对！"
    # word: p_37d09753; node: c2c_p_37d09753
    ly "看过一些。萌歌会准备的时候社团里还讨论过宅舞节目，舞团为了选曲都吵翻天了。"

    show c2c_chujie as c2c_cj at c2c_place(1080)
    # word: p_3956f09f; node: c2c_p_3956f09f
    c2c_chu "听起来很热闹。"
    # word: p_67eb40da; node: c2c_p_67eb40da
    "楚婕就这样和我聊了一路，直到出了校史馆，才意犹未尽地停下。"

    # word: p_2f9bc3bc · 镜头 （切换校史馆外的林荫道背景）
    hide c2c_cj
    scene block at c2b_pan with dissolve

    # word: p_1d6dbd08 · 音频预留（静音） （树叶被风吹动的声音，日常BGM恢复原来音量大小）
    # word: p_5bc27821; node: c2c_p_5bc27821
    "校史馆外有一条长长的林荫道，队伍走出去时，阳光从叶子的缝隙里落下来。"

    show c2c_chujie as c2c_cj at c2c_enter(1130, 1) with chara_trans
    show c2c_pin as c2c_badge at c2c_roll
    pause 0.69
    hide c2c_badge with chara_trans
    # word: p_7ddc42b8; node: c2c_p_7ddc42b8
    "楚婕跟着我，手里转着一枚精致的小徽章。"
    # word: p_50136d05; node: c2c_p_50136d05
    c2c_chu "那学长平时除了做表格，也能参加节目吗？"
    # word: p_684594e5; node: c2c_p_684594e5
    ly "能，不过我没报名。唱歌跳舞都不太会。"
    # word: p_1fb6ffb4; node: c2c_p_1fb6ffb4
    c2c_chu "不会可以学嘛。"
    # word: p_4fb624b7; node: c2c_p_4fb624b7
    ly "你还没听我唱过。"

    # word: p_4a37708e · 差分 （收住笑，一副洗耳恭听的样子）
    show c2c_chujie as c2c_cj at c2c_turn(1130)
    # word: p_4a37708e; node: c2c_p_4a37708e
    c2c_chu "有多严重？"
    # word: p_0bb2d10d; node: c2c_p_0bb2d10d
    ly "不太好描述。只能说，宿舍里都建议我继续做表格。"

    # word: p_5eb34505 · 差分 （忍不住笑出声来）
    show c2c_chujie as c2c_cj at c2c_bob(1130, 566, -20)
    # word: p_5eb34505; node: c2c_p_5eb34505
    c2c_chu "噗！"
    # word: p_441ec716; node: c2c_p_441ec716
    c2c_chu "学长，不得不说，你挺会讲笑话的。"
    # word: p_6b34dbc0; node: c2c_p_6b34dbc0
    ly "我，我在陈述事实。"

    # word: p_0e8d048f · 差分 （故意一字一顿地念完这个称呼）
    show c2c_chujie as c2c_cj at c2c_nods(1130)
    # word: p_0e8d048f; node: c2c_p_0e8d048f
    c2c_chu "好，那我记住了，负责表格的学长。"

    show c2c_chujie as c2c_cj at c2c_step(1370)
    # word: p_1b2670f2; node: c2c_p_1b2670f2
    "后排有人问社团是不是每周都要训练，我转过头，把舞团、轻音部和组织部的区别解释了一遍。说到萌歌会时，不知不觉又多说了几句。"

    hide c2c_cj with chara_trans
    # word: p_0ed8c485; node: c2c_p_0ed8c485
    c2c_student_a "听起来有点像动画里的校园祭。"
    # word: p_76fe82e0; node: c2c_p_76fe82e0
    ly "规模没那么夸张。至少我们没有包下整个学校，也没有在天台表白的剧情。"

    # word: p_6026f867 · 差分 （一本正经地小声接话）
    show c2c_chujie as c2c_cj at c2c_turn(1310, 567, -4)
    # word: p_6026f867; node: c2c_p_6026f867
    c2c_chu "这个说不定以后可以有。"
    # word: p_7a1de669; node: c2c_p_7a1de669
    ly "？？？"

    hide c2c_cj
    # word: p_2188109c; node: c2c_p_2188109c
    "队伍里又笑了起来。"
    return


# 4月13日 · 休息十分钟
label C2c_0413_plaza:
    # word: p_00d87d4a · 镜头 （切换主图书馆广场，树荫下）
    # TODO 主图书馆树荫缺失，暂用中庭压低日光。
    scene c2c_bg_plaza at c2c_day with fade
    show screen c2a_caption("主图书馆广场 · 休息十分钟")

    # word: p_37056ba0 · 音频预留（静音） （日常BGM淡出，手机振动）
    # word: p_1c53db24; node: c2c_p_1c53db24
    "校史馆参观结束后，学生们被允许在图书馆广场休息十分钟。这个点已经稍微有些热了，我站在树荫下的阴凉处，开始清点人数。"

    # word: p_336b5e21 · 镜头 （切换消息界面，和汐泉学姐的私聊）
    hide screen c2a_caption

    call phonemsg_c2c_0413_ping from c2c_after_0413_ping    # 汐泉的私聊

    # word: p_33a6956e · 镜头 （退出消息界面，切回图书馆广场）
    with chara_trans

    show c2c_chujie as c2c_cj at c2c_enter(1210) with chara_trans
    # word: p_5715fa90; node: c2c_p_5715fa90
    "我看了一眼正在分发手册的楚婕。她已经把人数核过一遍，才抱着剩下的几本走过来。"
    # word: p_6577834a; node: c2c_p_6577834a
    ly "你刚才说对动漫社感兴趣，要不要先进我们大群看看？"

    # word: p_31f02e7a · 差分 （眯起眼睛）
    show c2c_chujie as c2c_cj at c2c_turn(1100)
    # word: p_31f02e7a; node: c2c_p_31f02e7a
    c2c_chu "是学长主动邀请我吗？"
    # word: p_7c64ee5d; node: c2c_p_7c64ee5d
    ly "呃，算是吧。"

    # word: p_47831677 · 差分 （毫不犹豫，刚说完就把手机拿了出来）
    show c2c_chujie as c2c_cj at c2c_bob(1090, 566, -16)
    # word: p_47831677; node: c2c_p_47831677
    c2c_chu "好啊好啊，快点拉我进群。"
    # word: p_2ad15cd3; node: c2c_p_2ad15cd3
    "她回答得毫不犹豫，倒让我准备好的“没兴趣也没关系”没了用处。"

    show c2c_chujie as c2c_cj at c2c_place(1090)
    # word: p_52455299; node: c2c_p_52455299
    c2c_chu "高中生活已经够像刷题模拟器了，总要提前体验一下大学生活当精神补给吧。"
    # word: p_52858a8e; node: c2c_p_52858a8e
    c2c_chu "而且，如果以后有宅舞节目，我说不定还能帮上忙。"
    # word: p_1cfdf88f; node: c2c_p_1cfdf88f
    ly "你很擅长舞蹈？"

    show c2c_chujie as c2c_cj at c2c_bob(1090)
    # word: p_51215192; node: c2c_p_51215192
    c2c_chu "会一点点。小时候学过，后来课业忙就停了。不过底子应该还在。"
    # word: p_327575df; node: c2c_p_327575df
    ly "这已经很厉害了。"

    show c2c_chujie as c2c_cj at c2c_turn(1090)
    # word: p_4147fea6; node: c2c_p_4147fea6
    c2c_chu "学长这么说，我会当真的。"
    # word: p_7e97a3cc; node: c2c_p_7e97a3cc
    ly "可以是可以，但是我事先说好，进群以后可能会看到很多奇怪发言。"

    # word: p_347a872f · 差分 （一脸疑惑，反问得特别自然）
    show c2c_chujie as c2c_cj at c2c_turn(1090, 566, -4)
    # word: p_347a872f; node: c2c_p_347a872f
    c2c_chu "二次元社团没有奇怪发言才奇怪吧。"
    # word: p_0164696f; node: c2c_p_0164696f
    ly "......好像也是，来，加一下我好友。"

    # word: p_77bd99f5 · 差分 （特写粉色头发的头像和“小楚不想上学”。备注里填上“楚婕”，再把青枫大群的名片发过去）
    $ c2c_add_chu()
    show c2c_chujie as c2c_cj at c2c_step(490)
    show screen c2c_phone_card()
    # word: p_1f7c355c; node: c2c_p_1f7c355c
    "她的头像是一个粉色头发的卡通女孩，昵称叫“小楚不想上学”。我加好备注，把大群的邀请链接发过去。"

    # word: p_31a77ede · 镜头 （切换消息界面，青枫动漫社大群）
    hide screen c2c_phone_card
    hide c2c_cj

    # word: p_1e30772f · 音频预留（静音） （切回日常BGM）

    # word: p_60613268 · 差分 （系统消息居中。落鸢的大号在右侧，楚婕这边保留群昵称，头像沿用刚才的粉发小人）
    $ c2c_group_members()

    call phonemsg_c2c_0413_welcome from c2c_after_0413_welcome    # 欢迎楚婕

    # word: p_49740f41 · 镜头 （退出消息界面，切回图书馆广场）
    with chara_trans

    # word: p_03e56581 · 音频预留（静音） （BGM音量调小，周围同学的声音回来）

    # word: p_6dbe8941 · 差分 （捧着手机，眼睛还盯着屏幕，笑得很开心）
    show c2c_chujie as c2c_cj at c2c_enter(1090) with chara_trans
    # word: p_6dbe8941; node: c2c_p_6dbe8941
    c2c_chu "学长，你们动漫社好热闹。"
    # word: p_6a0a0986; node: c2c_p_6a0a0986
    c2c_chu "这个独偶一二里就是渡鸥学姐吧？说话好稳重。汐泉学姐嘛......感觉有点过分跳脱了。"
    # word: p_1c559474; node: c2c_p_1c559474
    c2c_chu "蓝雪学姐好像有点冷冰冰的，和她的名字很像呢。文竹学姐和她正好相反，一定是个很温柔的人吧。"
    # word: p_095bba96; node: c2c_p_095bba96
    ly "你总结得还挺准。"

    # word: p_27eaed80 · 差分 （挺起胸，很有自信）
    show c2c_chujie as c2c_cj at c2c_place(1090)
    # word: p_27eaed80; node: c2c_p_27eaed80
    c2c_chu "因为我是班长，监督同学很有经验。"
    # word: p_0faac068; node: c2c_p_0faac068
    ly "这......两者有什么相关性吗？"

    # word: p_1e187079 · 差分 （模仿侦探的动作，推了推不存在的眼镜）
    show c2c_chujie as c2c_cj at c2c_turn(1090)
    # word: p_1e187079; node: c2c_p_1e187079
    c2c_chu "都是在监视人类行为和言语！"
    # word: p_42f1b63a; node: c2c_p_42f1b63a
    ly "听起来有点可怕。"

    # word: p_0b7c0083 · 差分 （笑眯眯地指了指落鸢）
    show c2c_chujie as c2c_cj at c2c_step(996, 595, 1.09)
    # word: p_0b7c0083; node: c2c_p_0b7c0083
    c2c_chu "安心啦，学长，毕竟我刚刚已经观察过你了。"
    # word: p_5c965c2e; node: c2c_p_5c965c2e
    ly "......"

    # word: p_19f4db1b · 音频预留（静音） （BGM淡出）

    # word: p_284416c9 · 差分 （青枫的活动照片依次铺开，在舞团的合照上多停一会儿）
    # TODO 青枫的活动照片：场景及合影剪影占位，只归档定稿里明确发在群里的合影。
    hide c2c_cj
    $ c2b_attachment("qun_qingfeng", "文竹", "c2c_photo_thumb")
    show screen c2c_gallery()
    pause 1.4
    # word: p_33e9b900; node: c2c_p_33e9b900
    "她低头看了看手机，群里文竹发来的活动照片一张接一张跳出来。"

    # word: p_749390be · 差分 （惊讶的表情）
    hide screen c2c_gallery
    show c2c_chujie as c2c_cj at c2c_enter(1188) with chara_trans
    show screen c2b_insert("c2c_dancers", 471, 415, 0.80, dx=-96)
    # word: p_749390be; node: c2c_p_749390be
    c2c_chu "原来大学里真的可以做这些事啊。"
    # word: p_4250e73d; node: c2c_p_4250e73d
    ly "嗯。上课以外的时间，大概就是用来......慢慢变成自己想成为的那种人的吧。"
    # word: p_51b547b2; node: c2c_p_51b547b2
    "这句话说出口后，我自己都愣了一下。"

    # word: p_5a84fc26 · 镜头 （退出手机消息界面，切回树荫下的近景）
    hide screen c2b_insert
    show c2c_chujie as c2c_cj at c2c_step(977, 604, 1.11)
    pause 0.4

    # word: p_5d5f5f9f · 差分 （稍微歪了歪头，语气很认真）
    show c2c_chujie as c2c_cj at c2c_turn(977, 590, -4)
    # word: p_5d5f5f9f; node: c2c_p_5d5f5f9f
    c2c_chu "那学长现在这样，是所谓的“自己”吗？"
    # word: p_1851df30; node: c2c_p_1851df30
    ly "哪样？"
    # word: p_794f7c33; node: c2c_p_794f7c33
    c2c_chu "有想做的事，也有一起做事的人。"
    # word: p_555e2d61; node: c2c_p_555e2d61
    ly "算是吧，不过，应该还有不小的差距。"

    # word: p_73cfb61a · 差分 （故意摆出老师打分的样子）
    show c2c_chujie as c2c_cj at c2c_bob()
    # word: p_73cfb61a; node: c2c_p_73cfb61a
    c2c_chu "那我姑且给学长打个良好吧。"

    # word: p_392a6c70 · 镜头 （切换消息界面，青枫动漫社大群，点开文竹发的舞团视频）
    hide c2c_cj
    $ c2b_attachment("qun_qingfeng", "文竹", "c2c_clip_thumb")
    # TODO 舞团视频以走位、转身的小动画代替，暂不播放音乐或数拍。
    window hide
    show screen c2c_video() with chara_trans

    # word: p_12e89844 · 音频预留（静音） （手机里传来一小段排练的音乐，能听见有人在数拍子）
    pause 2.16
    hide screen c2c_video
    window auto

    call phonemsg_c2c_0413_dance from c2c_after_0413_dance    # 舞团视频

    # 两句均在本地对话框，尤其括号里的感想不是发给大群的内容。
    show screen c2b_context("qun_qingfeng")
    # word: p_4b66bdbe; node: c2c_p_4b66bdbe
    "我眼看着她在几分钟内，把我好几周才慢慢熟悉的人都聊了个遍。"
    # word: p_78d2c09c; node: c2c_p_78d2c09c
    ly "（这就是外向型玩家的初始属性吗......）"

    # word: p_35879c5f · 镜头 （退出消息界面，切回图书馆广场）
    hide screen c2b_context

    # word: p_26695f09 · 差分 （忽然抬头，有点不好意思）
    show c2c_chujie as c2c_cj at c2c_enter(1028) with chara_trans
    # word: p_26695f09; node: c2c_p_26695f09
    c2c_chu "学长，回消息慢了一点，抱歉。"
    # word: p_65529227; node: c2c_p_65529227
    ly "啊，没事没事，现在是休息时间。"

    show c2c_chujie as c2c_cj at c2c_place(1028)
    # word: p_04176d73; node: c2c_p_04176d73
    c2c_chu "但是我一直低着头，把你晾在一边，好像不太好。"

    show c2c_chujie as c2c_cj at c2c_place(1028)
    # word: p_041458e2; node: c2c_p_041458e2
    "我愣了一下。她已经把手机收了起来，抬头看向图书馆门口。"

    # word: p_026b15bb · 差分 （朝落鸢挥挥手，小跑着去找同学）
    show c2c_chujie as c2c_cj at c2c_run
    # word: p_026b15bb; node: c2c_p_026b15bb
    c2c_chu "我先去叫他们集合。群里的视频，回去以后还可以慢慢看。"
    pause 0.28
    hide c2c_cj
    return


# 4月13日 · 窗边与梧桐巷
label C2c_0413_lunch:
    # word: p_6ec933b5 · 镜头 （午餐时间，切换食堂二楼的打菜窗口）
    scene c2c_bg_queue at c2c_day with fade
    show screen c2a_caption("4月13日 · 午餐")

    # word: p_1efb919c · 音频预留（静音） （食堂里嘈杂的说话声、碗筷声，切轻松的日常BGM）
    # word: p_1a29a241; node: c2c_p_1a29a241
    "班主任带学生去了食堂二楼。因为担心大家找不到窗口，我也跟着一起上去。"

    show c2c_extra_adult as c2c_teacher_sprite at c2b_in(922)
    # word: p_7e81e6bf; node: c2c_p_7e81e6bf
    c2c_teacher "落鸢同学，辛苦你了，你也去吃饭吧，午餐时间我看着就可以。"
    # word: p_15a37beb; node: c2c_p_15a37beb
    ly "好的，谢谢老师。"

    # word: p_63ce09fa · 镜头 （切换食堂一个靠窗的位置）
    hide screen c2a_caption
    hide c2c_teacher_sprite
    scene c2c_bg_table at c2c_day with dissolve
    # word: p_1ab5b67f; node: c2c_p_1ab5b67f
    "我端着餐盘找了个角落坐下，本来以为终于能安静几分钟。"

    # word: p_31ba7d04 · 音频预留（静音） （餐盘“咔哒”一声放下，接着是拉椅子的声音）
    pause 0.32

    show c2c_chujie as c2c_cj at c2c_enter(960, 1, 630) with chara_trans
    # word: p_225a0e33; node: c2c_p_225a0e33
    "然后楚婕坐到了我对面。"

    # word: p_72211765 · 差分 （端端正正坐在正对面，笑眯眯地问）
    show c2c_chujie as c2c_cj at c2c_place(960, 630)
    # word: p_72211765; node: c2c_p_72211765
    c2c_chu "学长，这里有人吗？"
    # word: p_51c41d75; node: c2c_p_51c41d75
    ly "现在有了。"

    # word: p_39544929 · 差分 （点点头，开始拆筷子）
    show c2c_chujie as c2c_cj at c2c_bob(960, 630)
    # word: p_39544929; node: c2c_p_39544929
    c2c_chu "那就可以坐。"
    # word: p_035b0ee5; node: c2c_p_035b0ee5
    ly "我的意思是......"

    # word: p_08cd5595 · 差分 （低头，若无其事地把筷子摆好）
    show c2c_chujie as c2c_cj at c2c_bob(960, 642, 25)
    # word: p_08cd5595; node: c2c_p_08cd5595
    c2c_chu "没事，我已经坐下了。"
    # word: p_585fd61c; node: c2c_p_585fd61c
    ly "......"

    show c2c_chujie as c2c_cj at c2c_place(960, 630)
    # word: p_616488a6; node: c2c_p_616488a6
    "她双手合十，很认真地低头。"

    # word: p_00e8eebf · 差分 （双手合十，闭着眼，语气特别诚恳）
    show c2c_chujie as c2c_cj at c2c_bob(960, 630)
    # word: p_00e8eebf; node: c2c_p_00e8eebf
    c2c_chu "那就打扰学长吃饭啦。"
    # word: p_3aa36035; node: c2c_p_3aa36035
    ly "你这礼貌出现得也太晚了。"

    # word: p_6de0df0a · 差分 （睁开一只眼睛偷看落鸢）
    show c2c_chujie as c2c_cj at c2c_turn(960, 630)
    # word: p_6de0df0a; node: c2c_p_6de0df0a
    c2c_chu "嘿嘿......"
    # word: p_5e15ed59; node: c2c_p_5e15ed59
    ly "......"

    # word: p_23d5d5f4 · 音频预留（静音） （日常BGM渐渐收住，留一小会儿食堂的背景音，等楚婕开口时背景音淡出）

    # word: p_6ff43e16 · 差分 （原稿标注不完整，待确认）
    # TODO 原稿黄色备注仅有左括号，暂时抬眼打量落鸢。
    show c2c_chujie as c2c_cj at c2c_place(960, 630)
    # word: p_6ff43e16; node: c2c_p_6ff43e16
    c2c_chu "学长，感觉像是一个从小到大都很认真的人呢。"
    # word: p_673972f2; node: c2c_p_673972f2
    ly "为什么突然说这个？"

    # word: p_175221fa · 差分 （前两句掰着手指数，提到漫画时捂着嘴笑）
    show c2c_chujie as c2c_cj at c2c_turn(960, 630)
    # word: p_175221fa; node: c2c_p_175221fa
    c2c_chu "感觉啊。会认真举牌子的人，小时候应该也会认真写作业，认真收拾书包，认真把漫画藏到课本下面。"
    # word: p_59fe9bd9; node: c2c_p_59fe9bd9
    ly "最后一个和前面不是同类吧。"

    show c2c_chujie as c2c_cj at c2c_bob(960, 630, -17)
    # word: p_0e818d54; node: c2c_p_0e818d54
    c2c_chu "被发现了，欸嘿。"
    # word: p_3ad6ddad; node: c2c_p_3ad6ddad
    "她表现得太自然，我反而不好追问。"

    show c2c_chujie as c2c_cj at c2c_place(960, 630)
    # word: p_5ea61e21; node: c2c_p_5ea61e21
    c2c_chu "说起来，学长是本地人吗？"
    # word: p_7dd5e57d; node: c2c_p_7dd5e57d
    ly "小时候住过一阵子。"

    show c2c_chujie as c2c_cj at c2c_place(960, 630)
    # word: p_778bf20e; node: c2c_p_778bf20e
    c2c_chu "我以前也在这边住过。梧桐巷那边有一家文具店，门口挂着风铃，风一吹就叮叮当当的。"

    # word: p_714ccd72 · 音频预留（静音） （说到“叮叮当当”的时候，响起两声很轻的风铃声）
    # word: p_6e6c8660; node: c2c_p_6e6c8660
    ly "好像有点印象。"

    # word: p_5b919a2b · 差分 （接得很快，目光一直没离开落鸢）
    show c2c_chujie as c2c_cj at c2c_step(960, 645, 1.04)
    # word: p_5b919a2b; node: c2c_p_5b919a2b
    c2c_chu "那家店还会卖星星贴纸和特别便宜的折纸。"
    # word: p_4786a7f4; node: c2c_p_4786a7f4
    ly "这个我倒是记得。"

    # word: p_25222b53 · 差分 （露出松了口气的笑）
    show c2c_chujie as c2c_cj at c2c_bob(960, 630)
    # word: p_25222b53; node: c2c_p_25222b53
    c2c_chu "我就猜学长会记得。"
    # word: p_21217739; node: c2c_p_21217739
    ly "为什么？"

    # word: p_2a699963 · 差分 （很笃定的口气）
    show c2c_chujie as c2c_cj at c2c_place(960, 630)
    # word: p_2a699963; node: c2c_p_2a699963
    c2c_chu "因为你看起来像会买那种折纸的人。"
    # word: p_74c8dc6a; node: c2c_p_74c8dc6a
    ly "这个推理有依据吗？"

    # word: p_7915245c · 差分 （得意，眨眼）
    show c2c_chujie as c2c_cj at c2c_turn(960, 630, -4)
    # word: p_7915245c; node: c2c_p_7915245c
    c2c_chu "女高中生的直觉。"
    # word: p_497543d3; node: c2c_p_497543d3
    "她眨了眨眼，轻轻把话题拨开。"

    show c2c_chujie as c2c_cj at c2c_place(960, 630)
    # word: p_188fd6c7; node: c2c_p_188fd6c7
    c2c_chu "学长，我们下午会经过动漫社的活动区吗？"
    # word: p_0920a943; node: c2c_p_0920a943
    ly "会从旁边走，不能停太久。"

    # word: p_126c85ff · 差分 （轻轻点头）
    show c2c_chujie as c2c_cj at c2c_bob(960, 630)
    # word: p_126c85ff; node: c2c_p_126c85ff
    c2c_chu "看一眼也好。"
    # word: p_0269eb1d; node: c2c_p_0269eb1d
    ly "你真有兴趣的话，以后有公开活动可以来看看。最近先安心准备高考吧。"
    # word: p_1dd7926f; node: c2c_p_1dd7926f
    c2c_chu "嗯，那我记住啦。"

    show c2c_chujie as c2c_cj at c2c_place(960, 630)
    # word: p_0764db37; node: c2c_p_0764db37
    "她笑得很轻，像把什么东西藏进了口袋里。"

    # word: p_42743eaf · 音频预留（静音） （切一首安静的、有一点怀念的BGM，食堂的声音逐渐远下去（这首涉及到好的回忆的时候用））

    show c2c_chujie as c2c_cj at c2c_place(960, 630)
    # word: p_3262ab22; node: c2c_p_3262ab22
    c2c_chu "说起来，梧桐巷以前经常停电，学长知道吗？"
    # word: p_3814cbec; node: c2c_p_3814cbec
    ly "知道呀，我以前就住在那一片，停电的时候，楼道里黑漆漆的一片。"

    # word: p_6782aa02 · 差分 （手里的勺子停在半空）
    show c2c_chujie as c2c_cj at c2c_place(960, 630)
    # word: p_6782aa02; node: c2c_p_6782aa02
    c2c_chu "那学长会怕吗？"
    # word: p_7ef36342; node: c2c_p_7ef36342
    ly "谁小时候不怕黑啊。"

    # word: p_3060d369 · 差分 （低头，嘴角一点点扬起来）
    show c2c_chujie as c2c_cj at c2c_bob(960, 643)
    # word: p_3060d369; node: c2c_p_3060d369
    c2c_chu "也是。"

    show c2c_chujie as c2c_cj at c2c_place(960, 635)
    # word: p_175a8165; node: c2c_p_175a8165
    "总感觉，楚婕是话里有话。可她很快又问起食堂能不能用现金，说刚才有个同学没带手机。我把人工窗口指给她，她认真记下，再没有顺着那个话题往下问。"

    # word: p_6595b008 · 镜头 （从食堂窗户的反光淡入梧桐巷的旧楼梯间）
    hide c2c_cj
    show c2c_glass as c2c_reflection with dissolve

    # word: p_283af9e9 · 差分 （画面很暗，只看得见一小块被手电筒照亮的水泥墙。光斑沿着台阶往旁边挪，刚要照到身边就切回窗户）
    # TODO 午餐时看不清同行的人；光斑刚移到旁边即回到窗边。合照时仍是这一机位。
    show c2c_stairs as c2c_memory
    show c2c_light as c2c_lamp at c2c_searchlight
    with Dissolve(0.38)
    pause 2.06
    hide c2c_lamp
    hide c2c_memory
    with Dissolve(0.28)
    # word: p_3312d972; node: c2c_p_3312d972
    "我盯着窗外发呆，试着回想小时候的那段记忆。楼梯、水泥墙、手电筒的光......还有什么呢？"

    # word: p_59261ab3 · 音频预留（静音） （怀念的BGM淡出）
    hide c2c_reflection with dissolve
    # word: p_3cb92c57; node: c2c_p_3cb92c57
    "隔得太久，一切都有点模糊了。"
    # word: p_0b0764c8; node: c2c_p_0b0764c8
    "......"
    return


# 4月13日 · 门外的半个舞步
label C2c_0413_studio:
    # word: p_72314402 · 镜头 （下午，切换实验楼外的校园背景）
    scene c2c_bg_lab at c2c_day with fade
    show screen c2a_caption("4月13日 · 学院参观")

    # word: p_162538a6 · 音频预留（静音） （切回日常BGM，学生们的脚步声和说笑声）
    # word: p_0363ab6e; node: c2c_p_0363ab6e
    "下午的安排是学院参观和专业宣讲。"

    # word: p_65eae7fc; node: c2c_p_65eae7fc
    "学生们明显比上午更兴奋，尤其是在经过实验楼和社团活动区的时候，队伍好几次差点散开。"
    # word: p_23e29b7b; node: c2c_p_23e29b7b
    ly "队伍不要散，前面的同学稍微慢一点，后面的同学快跟上。"

    # word: p_79a22975; node: c2c_p_79a22975
    c2c_student_b "学长，我们能不能去那边拍一张？"
    # word: p_21d7c29d; node: c2c_p_21d7c29d
    ly "等会儿会有自由活动时间。"

    # word: p_0e3a891c · 差分 （举起手册，学着落鸢招呼同学的样子）
    show c2c_chujie as c2c_cj at c2c_enter(999) with chara_trans
    # word: p_0e3a891c; node: c2c_p_0e3a891c
    c2c_chu "学长你真的好适合当引导员。"

    # word: p_032756ba · 镜头 （切换社团活动区外的背景，透过玻璃门能看见练习室）
    hide screen c2a_caption
    hide c2c_cj
    scene c2c_bg_studio at c2c_day
    with dissolve

    # word: p_18058a8f · 差分 （给青枫的活动室一个特写。门是关着的，镜子里只映出楚婕和身后走过的同学）
    # 关门，玻璃里只保留楚婕的倒影。
    show c2c_chujie as c2c_cj at c2c_reflected
    show c2c_glass as c2c_mirror
    with dissolve
    # word: p_3a08a234; node: c2c_p_3a08a234
    "队伍经过青枫的活动室，那里摆着几个被收起来的展板，玻璃门后能看到练习室的镜子。午后的光落进去，空荡荡的房间像暂时安静下来的舞台。"

    # word: p_1a8e1c24 · 差分 （目光游离，有些心不在焉）
    hide c2c_mirror
    show c2c_chujie as c2c_cj at c2c_place()
    # word: p_1a8e1c24; node: c2c_p_1a8e1c24
    c2c_chu "学长，如果以后我真的来了新屋熊大学，还能进你们社团吗？"
    # word: p_2d2a1f65; node: c2c_p_2d2a1f65
    ly "当然可以，社团又不会嫌新人多。"

    # word: p_56cc421d · 差分 （试探的眼神）
    show c2c_chujie as c2c_cj at c2c_turn()
    # word: p_56cc421d; node: c2c_p_56cc421d
    c2c_chu "那如果新人很麻烦呢？"
    # word: p_686c1cf2; node: c2c_p_686c1cf2
    ly "看是哪种麻烦。"

    # word: p_15ba7aa3 · 差分 （一边说一边数，最后指了指自己）
    show c2c_chujie as c2c_cj at c2c_place()
    # word: p_15ba7aa3; node: c2c_p_15ba7aa3
    c2c_chu "比如话很多，喜欢逗人，还会突然问奇怪问题。"
    # word: p_469f6ec9; node: c2c_p_469f6ec9
    ly "......"

    # word: p_3bec3b32 · 差分 （鼓起脸，佯装生气）
    show c2c_chujie as c2c_cj at c2c_bob(960, 566, -16)
    # word: p_3bec3b32; node: c2c_p_3bec3b32
    c2c_chu "学长沉默了，好过分！"

    show c2c_chujie as c2c_cj at c2c_place()
    # word: p_38a5b097; node: c2c_p_38a5b097
    "她鼓起脸，又很快笑了出来。"

    # word: p_74a65a73 · 音频预留（静音） （日常BGM淡出）

    # word: p_2894e7b1 · 差分 （放下手册，认真看着落鸢）
    show c2c_chujie as c2c_cj at c2c_place()
    # word: p_2894e7b1; node: c2c_p_2894e7b1
    c2c_chu "不过，我会跳舞这件事，学长要记住。"
    # word: p_267fefee; node: c2c_p_267fefee
    ly "已经记住了。"

    # word: p_6df713ea · 差分 （往前探了探身子）
    show c2c_chujie as c2c_cj at c2c_glance
    # word: p_6df713ea; node: c2c_p_6df713ea
    c2c_chu "真的吗？"
    # word: p_42159d36; node: c2c_p_42159d36
    ly "嗯。如果以后社团有宅舞排练，我会跟你说的。"

    # word: p_52518514 · 差分 （像是松了口气，点头）
    show c2c_chujie as c2c_cj at c2c_bob()
    # word: p_52518514; node: c2c_p_52518514
    c2c_chu "那就够了。"
    # word: p_6f99c461; node: c2c_p_6f99c461
    "她的声音低了一点。"

    # word: p_5e639726 · 差分 （凑近了一些，立绘放大，眼睛闪烁得好像在发光，很认真的样子）
    show c2c_chujie as c2c_cj at c2c_step(953, 644, 1.26)
    show c2c_shine at c2c_glow:
        pos (1075, 258)
    # word: p_5e639726; node: c2c_p_5e639726
    c2c_chu "一定要记住哦。"

    hide c2c_shine
    show screen c2c_roster()
    # word: p_4b3f1429; node: c2c_p_4b3f1429
    "我不知道该怎么接，只能低头看流程表。该死，怎么感觉脸有点红啊......"

    # word: p_44297f4d · 镜头 （短暂黑屏，学院参观和宣讲结束后，回到社团活动区）
    hide screen c2c_roster
    hide c2c_cj
    scene black with Dissolve(0.32)
    # word: p_690d2143; node: c2c_p_690d2143
    "......"

    scene c2c_bg_studio at c2c_day with dissolve
    # word: p_461bcfaa; node: c2c_p_461bcfaa
    "专业宣讲结束后，我们在活动区附近多停了一会儿。老师让大家在限定的范围内拍照，十分钟后集合。"

    # word: p_6dd763f2 · 音频预留（静音） （背景有门里传来的，隐隐约约的音乐声）
    show c2c_glass as c2c_mirror:
        xoffset 760
    show c2c_chujie as c2c_cj at c2c_nods(763)
    # word: p_6dd763f2; node: c2c_p_6dd763f2
    "活动室的门半开着，里面有人正在跟音乐数拍子。我怕影响排练，示意学生们别堵在门口。楚婕却停在了稍远的地方，脚尖跟着节奏轻轻点了两下。"
    # word: p_4fa686ff; node: c2c_p_4fa686ff
    ly "想进去看看？"

    # word: p_0fc946bc · 差分 （回过头来，比了个“嘘”的手势）
    show c2c_chujie as c2c_cj at c2c_turn(753, 566, -5)
    # word: p_0fc946bc; node: c2c_p_0fc946bc
    c2c_chu "看得到就好。他们好像在排节目，不能打扰嘛。"

    # word: p_0c79bb2d · 镜头 （切换练习室外楚婕的特殊立绘）
    hide c2c_cj
    hide c2c_mirror

    # word: p_242c6354 · 差分 （落鸢侧后方的视角。楚婕站在门外那一小块阳光里，手里还握着卷起来的手册。玻璃上映着她另一侧的脸）
    # TODO 特殊立绘缺失，沿用文竹剪影和反向倒影。
    show screen c2c_special() with dissolve

    # word: p_1da4429f · 差分 （这个，具体动作我也不是很清楚，总之尽可能画的优雅漂亮，落落大方一点吧）
    # word: p_1da4429f; node: c2c_p_1da4429f
    "她把手册卷起来，跟着音乐很小幅度地转了一下手腕。"
    # word: p_2a63d738; node: c2c_p_2a63d738
    "动作只做了一半，肩膀和目光的方向却已经有了变化。刚才还在逗我的女孩，忽然变得十分专注，而且，有点美......"

    # word: p_006caaa4 · 镜头 （切回活动区门外的背景）
    hide screen c2c_special
    show c2c_chujie as c2c_cj at c2c_place(946)
    with dissolve
    # word: p_4c61a499; node: c2c_p_4c61a499
    ly "你们大佬都喜欢说自己练过“一点点”吗？"

    # word: p_40d0e806 · 差分 （回头，晃晃手里的手册，笑着等评价）
    show c2c_chujie as c2c_cj at c2c_turn(946)
    # word: p_40d0e806; node: c2c_p_40d0e806
    c2c_chu "学长觉得怎么样？"
    # word: p_11bcd869; node: c2c_p_11bcd869
    ly "不太懂，但感觉很好看。"

    # word: p_62280114 · 差分 （把手册背到身后，笑着抬起下巴）
    show c2c_chujie as c2c_cj at c2c_bob(946, 566, -14)
    # word: p_62280114; node: c2c_p_62280114
    c2c_chu "再夸下去，下次就得请学长当观众了，给你留最前面的位置。"

    # word: p_60123e94 · 音频预留（静音） （同学从远处喊了一声“班长！”。门里的音乐声随着两个人走远慢慢淡出）

    show c2c_chujie as c2c_cj at c2c_step(1420, 550, 0.89)
    # word: p_679e0c61; node: c2c_p_679e0c61
    "旁边的同学举着手机叫她一起拍照，她应了一声，走出去两步，又回头提醒我。"

    # word: p_009c755e · 差分 （人已经走出去两步了，又转回来朝落鸢招手）
    show c2c_chujie as c2c_cj at c2c_bob(1354, 555, -12)
    # word: p_009c755e; node: c2c_p_009c755e
    c2c_chu "学长，等会儿合照你也过来。"
    # word: p_19c56d0c; node: c2c_p_19c56d0c
    ly "我又不是你们班的。"

    # word: p_08ec08db · 差分 （说得很自然，往身旁空出来的地方指了指）
    show c2c_chujie as c2c_cj at c2c_place(1354, 555)
    # word: p_08ec08db; node: c2c_p_08ec08db
    c2c_chu "但你是今天带我们参观的人呀。"

    # word: p_75ad9cac · 镜头 （切换活动区外合影的位置，树干在画面边缘）
    hide c2c_cj
    scene c2c_bg_photo
    show c2c_tree as c2c_trunk
    show c2c_extra_mc as c2c_ly at c2b_at(356, 938)
    show c2c_chujie as c2c_cj at c2c_place(872)
    with dissolve

    show c2c_chujie as c2c_cj at c2c_give_way
    show c2c_extra_mc as c2c_ly at c2b_shift(495)
    # word: p_7da4407d; node: c2c_p_7da4407d
    "我一时没找到反驳的理由。最后还是在老师的招呼下，站到了照片最边上。楚婕朝我这边挪了一小步，给我留出了不会被树干挡住的位置。"
    call C2c_0413_chujie from c2c_after_chujie
    return


# 4月13日 · 楚婕视角
label C2c_0413_chujie:
    # word: p_09c0ce07 · 镜头 （视角切换：楚婕）
    $ renpy.dynamic(contact_phone_available=False)
    hide c2c_cj
    show c2c_extra_mc as c2c_ly at c2b_shift(623)
    show screen c2a_caption("4月13日 · 楚婕")
    with dissolve

    # word: p_0cf78e25 · 音频预留（静音） （人群的说笑声放轻，切换怀念的BGM）
    # word: p_02d8cad4; node: c2c_p_02d8cad4
    "已经可以确定了。"

    show screen c2c_sign()
    # word: p_3ecc3f1f; node: c2c_p_3ecc3f1f
    "风落鸢，就是“他”。"

    # word: p_10ff4363 · 音频预留（静音） （伴着两声风铃的声音，这一次很清楚）

    hide screen c2a_caption
    # word: p_31c8505f; node: c2c_p_31c8505f
    "小时候住在梧桐巷，记得那家挂着风铃的文具店，记得便宜的星星折纸，也记得停电时漆黑的楼道。"
    # word: p_12065976; node: c2c_p_12065976
    "但是现在，他会在别人靠近时下意识后退，然后努力用一本正经的语气把场面圆过去。"

    # word: p_7b63b67a · 差分 （蹙着眉，神色复杂）
    show c2c_chujie as c2c_cj at c2c_enter(1297) with chara_trans
    # word: p_7b63b67a; node: c2c_p_7b63b67a
    c2c_chu "（这点和以前差了好多。）"

    # word: p_43f5df86 · 镜头 （切换儿时停电的楼梯间，沿用午饭时落鸢闪回的画面）
    hide screen c2c_sign
    hide c2c_cj
    hide c2c_ly
    hide c2c_trunk
    scene c2c_stairs
    show c2c_light as c2c_lamp at c2c_searchlight
    with Dissolve(0.5)
    # word: p_2bd59211; node: c2c_p_2bd59211
    "以前的他明明更爱笑，也更敢说话。看见我被别的小孩抢走贴纸，会气呼呼地冲过去讲道理。"

    # word: p_6ecf8d61 · 差分 （嘟着嘴，有些生气）
    # 此处是现在的楚婕在回忆。
    show c2c_chujie as c2c_cj at c2c_place(1400, 570, 0.9)
    with chara_trans
    # word: p_6ecf8d61; node: c2c_p_6ecf8d61
    c2c_chu "（停电的时候明明自己也怕得要命，还要装作大哥哥，坐在楼梯口陪我等家里人回来，现在全被他忘光了！）"

    # word: p_715b1dde · 镜头 （回到活动区外，楚婕的视角）
    hide c2c_cj
    hide c2c_lamp
    scene c2c_bg_photo
    show c2c_tree as c2c_trunk
    show c2c_extra_mc as c2c_ly at c2b_at(520, 925)
    with dissolve
    # word: p_0fb64988; node: c2c_p_0fb64988
    "现在的风落鸢变得更加沉默寡言，像把自己收进了厚厚的壳里。"
    # word: p_66d46b24; node: c2c_p_66d46b24
    c2c_chu "（可他认真起来的样子没有变）"
    # word: p_69f3c272; node: c2c_p_69f3c272
    "他会一遍遍清点人数，会把群里的提醒记在心上，也会在我说想看社团时，真的放慢脚步，让我从活动区门口多看一眼。"

    # word: p_47a13706 · 差分 （低声嘀咕，带一点不甘心）
    show c2c_chujie as c2c_cj at c2c_enter(1225) with chara_trans
    # word: p_47a13706; node: c2c_p_47a13706
    c2c_chu "明明我都提示了这么多呢......"

    # word: p_1f0a34f1 · 音频预留（静音） （附近同学的声音一下子清楚起来）

    hide c2c_cj
    hide c2c_ly
    # word: p_4a11c47d; node: c2c_p_4a11c47d
    c2c_class_a "班长，你在嘀咕啥呢？"

    # word: p_41d3d682 · 差分 （立刻转过头，故作深沉）
    show c2c_extra_mc as c2c_ly at c2b_at(520, 925)
    show c2c_chujie as c2c_cj at c2c_turn(1087) with chara_trans
    # word: p_41d3d682; node: c2c_p_41d3d682
    c2c_chu "没什么，在思考人生。"

    hide c2c_cj
    hide c2c_ly
    # word: p_651a88e0; node: c2c_p_651a88e0
    c2c_class_b "思考新屋熊怎么样，好不好考？"

    # word: p_3c71bdc9 · 差分 （笑了一下，目光又往旁边撇了撇）
    show c2c_extra_mc as c2c_ly at c2b_at(520, 925)
    show c2c_chujie as c2c_cj at c2c_place(1087) with chara_trans
    # word: p_3c71bdc9; node: c2c_p_3c71bdc9
    c2c_chu "差不多吧。"
    # word: p_55c9c4db; node: c2c_p_55c9c4db
    "确实差不多。"
    # word: p_4b001f18; node: c2c_p_4b001f18
    "如果想重新走到他身边，考进他在的大学大概是最堂堂正正的路线。"

    # word: p_6d4e27bd · 音频预留（静音） （相机发出第一声倒计时提示音，接下来的回忆里暂时听不见倒计时）
    show screen c2c_sign()
    show screen c2c_countdown()
    pause 0.72

    hide screen c2c_countdown
    # word: p_5db926fb; node: c2c_p_5db926fb
    "相机倒计时响起的时候，学长仍然把手里的参观牌拿得很直。"

    show c2c_chujie as c2c_cj at c2c_turn(1087, 566, -4)
    # word: p_75c9605b; node: c2c_p_75c9605b
    c2c_chu "（中间发生了什么呢？）"
    # word: p_6cf9a629; node: c2c_p_6cf9a629
    "我很想问，但看着他努力对镜头笑的样子，又把话咽了回去。"

    show c2c_chujie as c2c_cj at c2c_place(1087)
    # word: p_7af61567; node: c2c_p_7af61567
    "今天问得已经够多了。他能这样站在旁边，我应该先高兴一下。"
    # word: p_730bcbbd; node: c2c_p_730bcbbd
    c2c_teacher "楚婕，看镜头，别只看旁边。"

    show c2c_chujie as c2c_cj at c2c_bob(1087, 566, -12)
    # word: p_5dfdf254; node: c2c_p_5dfdf254
    c2c_chu "知道啦！"

    # word: p_5dd18682 · 音频预留（静音） （快门声响，BGM淡出）
    with Fade(0.05, 0.08, 0.32, color="#fff")
    # word: p_7d1be321; node: c2c_p_7d1be321
    "我赶紧转回头。心跳却没有像动作那么听话。"
    hide screen c2c_sign
    hide c2c_ly
    hide c2c_cj
    hide c2c_trunk
    return


# 4月13日 · 车窗上的纸鹤
label C2c_0413_bus:
    # word: p_7bf681d3 · 镜头 （视角切换：风落鸢）
    # return 已恢复落鸢的手机及视角。

    # word: p_31f0a41d · 镜头 （傍晚，切换南大门背景，和早晨相同）
    scene c2c_bg_gate at c2c_evening with fade
    show screen c2a_caption("4月13日 · 傍晚")
    # word: p_13ecd0e2; node: c2c_p_13ecd0e2
    "一天的时间过得比想象中快。"

    show c2c_extra_adult as c2c_teacher_sprite at c2b_in(465)
    # word: p_30c36758; node: c2c_p_30c36758
    "傍晚时，大巴重新停在校门口。附中的学生们陆续上车，老师一边清点人数，一边向我们道谢。"
    # word: p_7cc07419; node: c2c_p_7cc07419
    c2c_teacher "今天辛苦你了，落鸢同学。"
    # word: p_37a156b0; node: c2c_p_37a156b0
    ly "没有，应该的。"

    # word: p_46829174 · 差分 （原稿标注不完整，待确认）
    # TODO 原稿黄色备注只剩顿号，先依下句笑着点头。
    show c2c_extra_adult as c2c_teacher_sprite at c2b_nod(465)
    # word: p_46829174; node: c2c_p_46829174
    c2c_teacher "咱们班没有一个学生乱跑走丢，你确实很可靠。"
    # word: p_1b3e5f70; node: c2c_p_1b3e5f70
    ly "老师您也辛苦了。"

    hide screen c2a_caption
    show c2c_extra_adult as c2c_teacher_sprite at c2b_out(-1)
    # word: p_169ccdc9; node: c2c_p_169ccdc9
    "老师笑了笑，转身准备去做最后的人数核对。"

    # word: p_60d084a9 · 差分 （等前面的学生都上了车，才露出站在车门旁边的楚婕。她手里的手册已经卷弯了）
    hide c2c_teacher_sprite
    pause 0.45
    show c2c_chujie as c2c_cj at c2c_place(1129, 582, 0.93) with dissolve
    # word: p_3a38560f; node: c2c_p_3a38560f
    "其他学生陆陆续续上车，楚婕却迟迟没有作出行动。"
    # word: p_5db2db53; node: c2c_p_5db2db53
    ly "楚婕同学，上车了。"

    # word: p_77b86b34 · 差分 （站得笔直，这次叫得很规矩）
    show c2c_chujie as c2c_cj at c2c_place(1129)
    # word: p_77b86b34; node: c2c_p_77b86b34
    c2c_chu "学长。"
    # word: p_1410130c; node: c2c_p_1410130c
    ly "嗯？"

    # word: p_558c0133 · 音频预留（静音） （切楚婕的个人曲，车门边的人声稍微放远）

    show c2c_chujie as c2c_cj at c2c_place(1129)
    # word: p_0a376b87; node: c2c_p_0a376b87
    c2c_chu "今天谢谢你。"
    # word: p_3449d6e5; node: c2c_p_3449d6e5
    ly "如果是引导的话，不用谢，这是我的工作。"

    # word: p_48ea57ba · 差分 （往落鸢这边走近一点）
    show c2c_chujie as c2c_cj at c2c_step(979, 589, 1.06)
    # word: p_48ea57ba; node: c2c_p_48ea57ba
    c2c_chu "也谢谢你把我拉进动漫社大群。"
    # word: p_1586fd20; node: c2c_p_1586fd20
    ly "这个倒是举手之劳，学姐也说可以邀请感兴趣的同学。"

    # word: p_559cea42 · 差分 （抬起头，认认真真地看着落鸢）
    show c2c_chujie as c2c_cj at c2c_place(979, 589, 1.06)
    # word: p_559cea42; node: c2c_p_559cea42
    c2c_chu "还有，谢谢你今天愿意和我聊这么多。"
    # word: p_0ecfe5b0; node: c2c_p_0ecfe5b0
    ly "不是你一直在问吗？"

    # word: p_1b533a12 · 差分 （学着落鸢板着脸说“不知道”，说完自己先笑了）
    show c2c_chujie as c2c_cj at c2c_turn(969, 566, -3)
    # word: p_1b533a12; node: c2c_p_1b533a12
    c2c_chu "那学长也可以一直回答“不知道”或者装作没听见呀。"

    show c2c_chujie as c2c_cj at c2c_bob()
    # word: p_7b5041a7; node: c2c_p_7b5041a7
    ly "我没有那么敷衍吧。"

    # word: p_7adb937a · 差分 （笑着，轻轻点了点头）
    show c2c_chujie as c2c_cj at c2c_bob()
    # word: p_7adb937a; node: c2c_p_7adb937a
    c2c_chu "嗯，没有。"

    # word: p_0f15cab9 · 音频预留（静音） （车里传来同学催促的声音）

    show c2c_chujie as c2c_cj at c2c_step(1120)
    # word: p_54d7f366; node: c2c_p_54d7f366
    "她笑得很轻。车上的同学在催她，她应了一声，却又停下来，把那本参观手册朝我扬了扬。"

    # word: p_6e5fe9a4 · 差分 （朝落鸢晃了晃手里的册子）
    show c2c_chujie as c2c_cj at c2c_turn(1120)
    # word: p_6e5fe9a4; node: c2c_p_6e5fe9a4
    c2c_chu "我会把它留好的。"
    # word: p_4ef0ba62; node: c2c_p_4ef0ba62
    ly "招生信息以学校之后发布的为准，手册有些内容......"

    # word: p_6c699096 · 差分 （打断，哭笑不得的表情）
    show c2c_chujie as c2c_cj at c2c_bob(1120, 566, -14)
    # word: p_6c699096; node: c2c_p_6c699096
    c2c_chu "学长！"
    # word: p_0eafa2d0; node: c2c_p_0eafa2d0
    ly "啊？"

    # word: p_7751ef02 · 差分 （叹了口气，又忍不住笑出来）
    show c2c_chujie as c2c_cj at c2c_bob(1120)
    # word: p_7751ef02; node: c2c_p_7751ef02
    c2c_chu "这种时候可以不用这么认真。"

    # word: p_557f7b40 · 差分 （回头挥手告别，语气很坚定）
    show c2c_chujie as c2c_cj at c2c_step(1260, 564, 0.92)
    # word: p_557f7b40; node: c2c_p_557f7b40
    c2c_chu "那么，风落鸢学长，下次见。"
    # word: p_2987eaf8; node: c2c_p_2987eaf8
    ly "下次？"

    # word: p_689e1144 · 差分 （笑着点点头）
    show c2c_chujie as c2c_cj at c2c_bob(1260)
    # word: p_689e1144; node: c2c_p_689e1144
    c2c_chu "嗯，下次。"

    # word: p_09648b68 · 音频预留（静音） （车门合上，发动机声渐渐变响）
    show c2c_chujie as c2c_cj at c2b_out(1)
    pause 0.4
    hide c2c_cj

    # word: p_68cec13e · 镜头 （切换大巴车窗的立绘）
    # TODO 大巴专用立绘缺失。临时近景用人物、车窗和指绘轨迹叠合。
    show c2c_chujie as c2c_cj at c2c_place(1086, 669, 1.18)
    show c2c_window as c2c_bus
    with dissolve

    # word: p_489ab753 · 差分 （这个直接画张立绘呗）
    show c2c_crane as c2c_bird at c2c_trace:
        pos (380, 239)
    # word: p_489ab753; node: c2c_p_489ab753
    "大巴缓缓启动。隔着车窗，我看到她坐在靠窗的位置，抬手在玻璃上画了一个歪歪扭扭的形状。"
    # word: p_74ae8bf0; node: c2c_p_74ae8bf0
    "像鸟，又像纸鹤。"

    # word: p_494c0280 · 镜头 （切回傍晚的南大门，沿用早晨等待集合的空镜）
    show c2c_crane as c2c_bird at c2c_depart
    show c2c_chujie as c2c_cj at c2c_depart
    show c2c_window as c2c_bus at c2c_depart
    pause 1.32
    hide c2c_bird
    hide c2c_bus
    hide c2c_cj
    with dissolve

    # word: p_7e83aa41 · 音频预留（静音） （车声渐远，楚婕的个人曲在这里淡出）
    # word: p_76987dd6; node: c2c_p_76987dd6
    "我站在原地看着那辆车离开，直到它消失在路口。"
    # word: p_03d858f1; node: c2c_p_03d858f1
    ly "总感觉......今天发生的事，比普通研学活动要复杂很多。"
    # word: p_1e6a9544; node: c2c_p_1e6a9544
    "但具体哪里复杂，我又说不上来。"
    return


# 4月13日夜 · 网友A与小野寺日向
label C2c_0413_night:
    # word: p_2a7e6dd3 · 镜头 （当天晚上，切换宿舍背景）
    scene c2c_bg_night with fade
    show screen c2a_caption("4月13日 · 夜")

    # word: p_2762bb1c · 音频预留（静音） （切平时宿舍用的BGM）
    # word: p_0190f229; node: c2c_p_0190f229
    "回到宿舍后，我洗完澡，整个人像被耗尽了社交电量。"
    # word: p_4667d400; node: c2c_p_4667d400
    ly "感觉今天比跑两千四还累......主要是心累。"
    # word: p_25bf2c84; node: c2c_p_25bf2c84
    "我瘫在椅子上，打开电脑，习惯性点开聊天软件。"

    # word: p_15622864 · 音频预留（静音） （小号专用的消息提示音）
    hide screen c2a_caption

    # 电脑上是落鸢自己的小号，聊天记录仍归 hinata_alt。
    $ renpy.dynamic(c2c_earlier_menu=quick_menu, quick_menu=False)
    show screen c2c_desktop()
    # word: p_6f638f25; node: c2c_p_6f638f25
    "我切到平时冲浪的小号。“网友A”的窗口刚亮起来，就收到了一连串劈里啪啦的消息。"

    # word: p_64782dbf · 镜头 （切换消息界面）
    hide screen c2c_desktop

    call phonemsg_c2c_0413_surprise from c2c_after_0413_surprise    # 意外的人

    # word: p_6bd21fb5 · 差分 （聊天框上方显示“对方正在输入......”，中途消失一次，又重新出现）
    show screen c2c_pc_wait(typing=True)
    pause 1.69
    # word: p_44368479; node: c2c_p_44368479
    "屏幕对面沉默了几秒，然后消息像连珠炮一样连续跳出来。"
    hide screen c2c_pc_wait

    call phonemsg_c2c_0413_leader from c2c_after_0413_leader    # 巷子里的孩子王

    # word: p_091dc8d7 · 音频预留（静音） （键盘声停戛然而止，聊天BGM音量压低）
    show screen c2c_pc_wait()
    # word: p_51194542; node: c2c_p_51194542
    "我看着这几行字，手指停在键盘上。"
    # word: p_0974a5cc; node: c2c_p_0974a5cc
    "研学活动，大学，引导员。"
    # word: p_105f0117; node: c2c_p_105f0117
    "这几个词今天已经出现过太多次了。"
    hide screen c2c_pc_wait

    call phonemsg_c2c_0413_hints from c2c_after_0413_hints    # 克制的提示

    # word: p_49830243 · 镜头 （镜头从电脑的聊天窗口移到桌角，屏幕的光落在名单上）
    show screen c2c_desktop()
    pause 0.28
    show screen c2c_roster(night=True)
    with dissolve
    # word: p_45338d0f; node: c2c_p_45338d0f
    "我下意识看向桌边。"
    # word: p_09029737; node: c2c_p_09029737
    "那里放着今天研学用的流程表，底下压着附中三班的名单。"
    # word: p_57d8f842; node: c2c_p_57d8f842
    "“楚婕”两个字旁边，还留着我早上打的那个勾。"

    # word: p_62252961 · 镜头 （切回消息界面，和小野寺日向的私聊）
    hide screen c2c_roster
    hide screen c2c_desktop

    call phonemsg_c2c_0413_ask from c2c_after_0413_ask    # 他认出你了吗

    # word: p_527c385a · 音频预留（静音） （这次连聊天BGM也停了，只留背景里电脑风扇的声音）

    # word: p_787f60a6 · 差分 （上一条消息在右边停着。等玩家再点一下，左边才冒出回复）
    # 上句靠右保留。玩家读完 443 的旁白，点击才看到左边的回答。
    show screen c2c_pc_wait()
    # word: p_3d0f4e7a; node: c2c_p_3d0f4e7a
    "这次，小野寺日向过了好一会儿才回复。"
    hide screen c2c_pc_wait

    call phonemsg_c2c_0413_reply from c2c_after_0413_reply    # 没有，完全没有

    show screen c2c_pc_wait()
    # word: p_5d177800; node: c2c_p_5d177800
    "我下意识摸了摸自己的脸。不知道为什么，这个描述有点微妙。"
    hide screen c2c_pc_wait

    call phonemsg_c2c_0413_club from c2c_after_0413_club    # 动漫社

    show screen c2c_pc_wait()
    # word: p_79c4d74f; node: c2c_p_79c4d74f
    "我盯着屏幕，后背慢慢僵住。"
    # word: p_3103c1e3; node: c2c_p_3103c1e3
    "大学，研学，引导员。现在又多了个动漫社。"
    # word: p_6a385182; node: c2c_p_6a385182
    "......这要是巧合，也巧得有点过分了吧。"
    hide screen c2c_pc_wait

    call phonemsg_c2c_0413_again from c2c_after_0413_again    # 重新接近他

    show screen c2c_pc_wait()
    # word: p_2ac62d02; node: c2c_p_2ac62d02
    "我看着这句话，忽然不知道该怎么回复。"

    show screen c2c_roster(night=True)
    # word: p_14b40ac5; node: c2c_p_14b40ac5
    "屏幕上的光落在桌面上，旁边是今天附中活动留下的流程表。"
    # word: p_230e3901; node: c2c_p_230e3901
    "我想了想，最终决定还是问一句。"

    # word: p_71be4fb6 · 差分 （输入框里先打出“你今天去的学校是”，删掉。再重新打出下面这句）
    hide screen c2c_roster
    hide screen c2c_pc_wait
    # 等输入框重打出原句再发送，草稿只在屏幕里显示。
    window hide
    show screen c2c_rewrite("你说的那个人，叫什么名字？")
    pause 3.38
    hide screen c2c_rewrite
    window auto

    call phonemsg_c2c_0413_name from c2c_after_0413_name    # 那个人的名字

    # word: p_4e4f198d · 音频预留（静音） （消息发出去的声音。等了一会儿，才接到对面的回复）
    show screen c2c_pc_wait()
    # word: p_10c8411c; node: c2c_p_10c8411c
    "消息发出去后，我忽然有些后悔。"
    # word: p_0cbee5db; node: c2c_p_0cbee5db
    "好在对面似乎沉浸在自己的情绪里，没有立刻察觉异常。"
    hide screen c2c_pc_wait

    call phonemsg_c2c_0413_wish from c2c_after_0413_wish    # 女高中生的神秘学

    # word: p_026fee48 · 镜头 （退出全屏消息界面，切回宿舍，电脑上的聊天窗口还开着）
    show screen c2c_desktop()

    # word: p_12763448 · 音频预留（静音） （聊天BGM停下，电脑风扇声和舍友那边偶尔响起的鼠标、键盘声）
    # word: p_2a36721a; node: c2c_p_2a36721a
    "我没有立刻关掉窗口。"

    # word: p_1b5bd445 · 差分 （小号的聊天窗口还在电脑上，落鸢点亮手机，翻到白天加的好友名片。让两个不同的头像在画面里并排停一会儿）
    $ quick_menu = c2c_earlier_menu
    show screen c2c_desktop(compare=True)
    pause 0.85
    # word: p_7890ad7c; node: c2c_p_7890ad7c
    "小野寺的头像暗了下去。我翻出白天刚加上的“小楚不想上学”。"
    # word: p_13806e01; node: c2c_p_13806e01
    "昵称、头像，哪儿都对不上。"
    # word: p_11724282; node: c2c_p_11724282
    ly "可我自己的小号也没顶着个“风落鸢”到处跑啊......"
    # word: p_1a354f91; node: c2c_p_1a354f91
    ly "要不要直接问“你是不是叫楚婕啊”？"
    # word: p_4ab795d1; node: c2c_p_4ab795d1
    "手指停在键盘上，好半天没按下去。"
    # word: p_59623fc2; node: c2c_p_59623fc2
    "猜错了，大半夜突然问人家真名，多不礼貌啊。"
    # word: p_32eb029b; node: c2c_p_32eb029b
    "......可万一猜对了呢？"
    # word: p_46eb3bc1; node: c2c_p_46eb3bc1
    "那她刚才跟我说的那些话，我要怎么装作没听见啊！"
    # word: p_7deb5ee3; node: c2c_p_7deb5ee3
    ly "......算了。就当是巧合吧。"

    show screen c2c_desktop()
    # word: p_10120f30; node: c2c_p_10120f30
    "我把今天的流程表收进书里，想着下次聊天时，再找个合适的机会问问。"

    show c2c_extra_ml as c2c_ml at c2b_in(1490, 1)
    # word: p_202378e8; node: c2c_p_202378e8
    ml "哈基鸢，记得关灯。"
    # word: p_0d4bf26a; node: c2c_p_0d4bf26a
    ly "收到。"

    # word: p_21649cec · 音频预留（静音） （鼠标轻响，接关灯的声音。这里不用再进BGM）

    # word: p_44796f5b · 镜头 （切黑屏）
    $ renpy.dynamic(quick_menu=False)
    hide c2c_ml
    hide screen c2c_desktop
    scene black with Dissolve(0.6)
    # word: p_2d97f43b; node: c2c_p_2d97f43b
    "电脑也熄了。我躺在床上，过了一会儿，却又想起她念我名字时，忽然慢下来的那一声。"

    # word: p_2c3c3706 · 音频预留（静音） （有配音的话，直接用早上校门口第一次念名字的那一条，留一点当时的风声，尾音落下后再出最后一句旁白）
    pause 0.45
    # word: p_08cedae2; node: c2c_p_08cedae2
    c2c_chu "风落鸢......"
    # word: p_0713d1b7; node: c2c_p_0713d1b7
    "像是在确认一个已经很久没有叫出口的名字。"

    # word: p_087af9ad · 差分 （最后一句旁白留到玩家点击，文本框淡出，黑屏结束）
    # 最后一句沿用普通点击推进，不设自动跳过。
    window hide Dissolve(0.65)
    window auto
    return
