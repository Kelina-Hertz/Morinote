# 第二章第二节 · 萌歌会海报与 live boom 合练
# 来源：C2-2（剧本）（按C1-3格式·保留原色）.docx
# Word SHA-256: 23404ed6fa59cea6b5a4a1d28079b2e66809e51dbc3e16ed0fed23357e61c9dc
# 入口：call C2b；各日可从 C2b_MMDD 单独进入。消息正文在 message.rpy 末尾。
# 插图、特写和草稿动画在 c2b_inserts.rpy。word 是原稿段落，node 是正文节点。
# 默认静音。蓝色指示就地保留为“音频预留”，不播放音乐、音效和配音。
# 文稿末段台词“现在都快3月底了”与 4 月 9 日场次不一致，按定稿保留两者。

define c2b_coach = Character("体育老师", what_prefix="「", what_suffix="」")
define c2b_keys = Character("键盘手", what_prefix="「", what_suffix="」")
define c2b_leader = Character("团子", what_prefix="「", what_suffix="」")
define c2b_star = Character("星兰", what_prefix="「", what_suffix="」")
define c2b_lx_slow = Character("蓝雪", what_prefix="「", what_suffix="」", what_slow_cps=8)
define c2b_member = Character("成员A", what_prefix="「", what_suffix="」")

# TODO 缺失 · 临时替代。保留可读标签，正式稿在素材库按名称换绑即可。
# 文竹、蓝雪沿用各自原图的缩放；其他人用无五官的深色剪影，不借用供体身份。
image c2b_spring = "creator_virtual_3cf8aa007a16433d9b10"   # 二月底的校园／枝头新芽 → block
image c2b_field = "creator_virtual_cb87bab1de1b4cfb9571"   # 西操场看台／日间远景 → westcorch2
image c2b_shade = "creator_virtual_8e19318aea0b438d9e3d"   # 西操场看台／树荫下双人机位 → westcorch
image c2b_hall = "creator_virtual_6ae0e28399e248c49b20"   # 轻音部排练室外／门口走廊 → c2a_club_door
image c2b_band = "creator_virtual_a2045a3e25f645c08ba2"   # 轻音部排练室／乐队正面 → room1
image c2b_door = "creator_virtual_165eedd11d684285a75b"   # 排练室／从门口望进去 → room3
image c2b_piano = "creator_virtual_5d8162bd12df42e2a33f"   # 排练室／电子琴旁 → room4
image c2b_late = "creator_virtual_31597d49315f463ab663"   # 排练结束／窗外天色暗下 → room2
image c2b_corner = "creator_virtual_3cd13a4ef7084b9e8aeb"   # 楼梯转角／走廊反打 → w12_2
image c2b_night = "creator_virtual_7bb623672a8947718e78"   # 宿舍／夜晚 → c2a_dorm_night
image c2b_dormmate = "creator_virtual_9de737db176542c299f9"   # 梦龙／宿舍日常服 → c2a_senior_placeholder
image c2b_pe_silhouette = "creator_virtual_b068f0e84f2b476db347"   # 体育老师／点名册／集合 → c2a_senior_placeholder
image c2b_keys_silhouette = "creator_virtual_700e133793f447389bb6"   # 键盘手／坐姿／谱架前 → c2a_nanxi_placeholder
image c2b_exit = "creator_virtual_21555e58ac53457fa6dd"   # 键盘手／起身／离场 → c2a_nanxi_placeholder
image c2b_leader_silhouette = "creator_virtual_403af4671a034ff19a8f"   # 团子／黑色贝斯背带／站姿 → c2a_senior_placeholder
image c2b_guitar = "creator_virtual_6b5e90e818f24f868e5e"   # 星兰／吉他／翻谱 → c2a_moxi_placeholder
image c2b_back = "creator_virtual_6281a573f0de4bf584e2"   # 蓝雪／背琴包／背影 → c2a_moxi_placeholder
image c2b_w_draw = "creator_virtual_2b1a100f0e124fd38f86"   # 文竹／浅灰运动外套·看台坐姿／低头画画 → wenzhu2
image c2b_w_up = "creator_virtual_4105c6faf79d48aba86d"   # 文竹／浅灰运动外套·看台坐姿／惊讶抬头 → wenzhu_surprise
image c2b_w_shy = "creator_virtual_a4eb1a64fe084e0597fa"   # 文竹／浅灰运动外套·看台坐姿／害羞／把平板收回 → wenzhu_shame
image c2b_w_plain = "creator_virtual_afb27be06035454e8e68"   # 文竹／浅灰运动外套·看台坐姿／平常／对视 → wenzhu
image c2b_w_tilt = "creator_virtual_ec0a22fdab8940cfa676"   # 文竹／浅灰运动外套·看台坐姿／疑惑／歪头 → wenzhu_doubt
image c2b_w_smile = "creator_virtual_3488f48dfb724e84b9ed"   # 文竹／浅灰运动外套·看台坐姿／嘴角扬起 → wenzhu_smile
image c2b_w_laugh = "creator_virtual_a79c618bd05f42bea90c"   # 文竹／浅灰运动外套·看台坐姿／得意／捂嘴笑 → wenzhu_smile2
image c2b_w_look = "creator_virtual_1a4e66e7e07a4d129c29"   # 文竹／浅灰运动外套·看台坐姿／拿笔思考 → wenzhu_doubt
image c2b_w_cup = "creator_virtual_4e3e2f04d91a4bffa7fc"   # 文竹／浅灰运动外套·看台坐姿／俯身收杯子 → wenzhu_shame
image c2b_w_far = "creator_virtual_02508f09a2ba483ba583"   # 文竹／浅灰运动外套·看台坐姿／远处偷笑、别过脸 → wenzhu_smile2
image c2b_l_still = "creator_virtual_00a13f16f0b44dc89e5e"   # 蓝雪／白衬衫·马尾·吉他／平静 → lanxue
image c2b_l_brow = "creator_virtual_33667395cfc8453984ae"   # 蓝雪／白衬衫·马尾·吉他／微皱眉 → lanxue_oko
image c2b_l_away = "creator_virtual_76e16e34adf248848439"   # 蓝雪／白衬衫·马尾·吉他／视线游移 → lanxue_shame
image c2b_l_ask = "creator_virtual_e489ea573dc84bb7a745"   # 蓝雪／白衬衫·马尾·吉他／真诚疑问 → lanxue_curious
image c2b_l_sure = "creator_virtual_2bdcef0fe54b451aa163"   # 蓝雪／白衬衫·马尾·吉他／理直气壮 → lanxue_relax
image c2b_l_cold = "creator_virtual_3cbf1aec25054b2c922a"   # 蓝雪／白衬衫·马尾·吉他／脸色阴沉 → lanxue_angry
image c2b_l_regret = "creator_virtual_7e75ae5b0e8b44ba8183"   # 蓝雪／白衬衫·马尾·吉他／咬唇后悔 → lanxue_worry
image c2b_l_strings = "creator_virtual_56465a1ca2294911b11b"   # 蓝雪／白衬衫·马尾·吉他／坐姿／拨弦 → lanxue
image c2b_k_plain = "creator_virtual_0e9241a8d7fc4c07813c"   # 蓝雪／白衬衫·马尾·琴凳坐姿／平静 → lanxue
image c2b_k_ask = "creator_virtual_7884fff211674743bf26"   # 蓝雪／白衬衫·马尾·琴凳坐姿／抬眉 → lanxue_curious
image c2b_k_look = "creator_virtual_88a5185a80de4008851c"   # 蓝雪／白衬衫·马尾·琴凳坐姿／抬眼坚定 → lanxue_oko2
image c2b_k_down = "creator_virtual_20ee0070a2b34d64a408"   # 蓝雪／白衬衫·马尾·琴凳坐姿／低头调音色 → lanxue_shame2
image c2b_k_shrug = "creator_virtual_c411644d43064d96a324"   # 蓝雪／白衬衫·马尾·琴凳坐姿／无辜／摊手 → lanxue_relax2
image c2b_k_reach = "creator_virtual_bfc5a73e282f4e27b9a8"   # 蓝雪／白衬衫·马尾·琴凳坐姿／伸手指谱 → lanxue_oko
image c2b_k_pause = "creator_virtual_7f20ea8386d34419879b"   # 蓝雪／白衬衫·马尾·琴凳坐姿／迟疑／缩回手 → lanxue_worry
image c2b_k_relief = "creator_virtual_ec4e1ac555bb4a6c8115"   # 蓝雪／白衬衫·马尾·琴凳坐姿／如释重负 → lanxue_relax
image c2b_k_solo = "creator_virtual_394258cc34da4089b5ff"   # 蓝雪／白衬衫·马尾·琴凳坐姿／键盘间奏／侧脸特写 → lanxue
image c2b_h_dark = "creator_virtual_2b77c5306f9547a5a0de"   # 蓝雪／排练结束·背琴包／看手机／阴沉 → lanxue_angry
image c2b_h_polite = "creator_virtual_03aca66439f44029b76f"   # 蓝雪／排练结束·背琴包／勉强的礼貌微笑 → lanxue_smile
image c2b_h_dodge = "creator_virtual_05595782ac444d8a961a"   # 蓝雪／排练结束·背琴包／眼神闪躲 → lanxue_shame
image c2b_h_plain = "creator_virtual_bcffe045976a43e19521"   # 蓝雪／排练结束·背琴包／自然 → lanxue
image c2b_h_alert = "creator_virtual_f4b50ab098354aab96d2"   # 蓝雪／排练结束·背琴包／眯眼／警觉 → lanxue_oko
image c2b_h_icy = "creator_virtual_1373c7772a874b669ecc"   # 蓝雪／排练结束·背琴包／生气侧身 → lanxue_angry
image c2b_h_blame = "creator_virtual_8c34060bd37b4f0e9d26"   # 蓝雪／排练结束·背琴包／自责垂眼 → lanxue_shame2
image c2b_h_pain = "creator_virtual_0b0112d9410048228743"   # 蓝雪／排练结束·背琴包／痛苦 → lanxue_worry
image c2b_h_sigh = "creator_virtual_d285f545e58f489181d7"   # 蓝雪／排练结束·背琴包／无奈／叹气 → lanxue_relax2
image c2b_h_soft = "creator_virtual_5a4860601e4e4037b5d2"   # 蓝雪／排练结束·背琴包／淡淡的笑 → lanxue_smile

# 纵坐标沿用 settings.rpy；scale 只用于有景深变化的镜头，不重复应用原图缩放。
transform c2b_at(x, y=960, scale=1.0):
    anchor (0.5, 0.5) pos (x, y)
    offset (0, 0) alpha 1.0 zoom scale rotate None
    matrixcolor IdentityMatrix()

transform c2b_in(x, side=-1, y=960):
    c2b_at(x, y)
    alpha 0.0 xoffset 100 * side
    easeout 0.35 alpha 1.0 xoffset 0

transform c2b_out(side=1):
    easein 0.38 xoffset 370 * side alpha 0.0

transform c2b_shift(x, y=960):
    anchor (0.5, 0.5) alpha 1.0 rotate None
    matrixcolor IdentityMatrix()
    ease 0.35 xpos x ypos y xoffset 0 yoffset 0

transform c2b_nod(x, y=960):
    c2b_at(x, y)
    ease 0.18 yoffset 14
    ease 0.19 yoffset 0

transform c2b_no(x, y=960):
    c2b_at(x, y)
    ease 0.12 xoffset -13
    ease 0.2 xoffset 12
    ease 0.12 xoffset 0

transform c2b_tilt(x, y=960):
    c2b_at(x, y)
    ease 0.3 rotate 3.0

transform c2b_flinch(x, y=960):
    c2b_at(x, y)
    easeout 0.10 yoffset -18
    ease 0.20 yoffset 0

transform c2b_lower(x, y=960):
    c2b_at(x, y)
    easein 0.34 yoffset 26

transform c2b_cold(x):
    c2b_at(x, lx_chara_ypos)
    ease 0.4 matrixcolor TintMatrix("#abb3d5") * BrightnessMatrix(-0.10)

transform c2b_walk(x):
    c2b_at(x, lx_chara_ypos)
    ease 0.44 yoffset 8
    ease 0.44 yoffset 0
    repeat

transform c2b_into_distance:
    ease 0.9 xpos 1460 ypos 760 zoom 0.75 alpha 0.0

transform c2b_pan:
    align (0.5, 0.5) zoom 1.13 xoffset 113
    ease 2.0 xoffset -110

transform c2b_hall_pan:
    align (0.5, 0.5) zoom 1.16 xoffset -135
    linear 9.0 xoffset 132

transform c2b_light:
    alpha 0.0
    ease 1.0 alpha 0.55
    ease 2.0 alpha 0.0

image c2b_beam = Solid("#ffdaa373")
image c2b_flower = Transform("c2b_draft", crop=(0, 256, 258, 300), xysize=(486, 564))

# word: p_594c1844  Chapter2-2
label C2b:
    nvl clear
    call C2b_0227 from c2b_after_0227    # 开学、体育课与看台
    call C2b_0303 from c2b_after_0303    # 线稿
    call C2b_0307 from c2b_after_0307    # 铺色和删掉的问候
    call C2b_0312 from c2b_after_0312    # 加油
    call C2b_0322 from c2b_after_0322    # 海报初审
    call C2b_0409 from c2b_after_0409    # 排练、走廊、夜谈

    jump C2c


# 2月27日 · 西操场的文竹
label C2b_0227:
    stop music
    stop sound
    stop voice

    # word: p_51dbd5db · 镜头 （2月27日，切换春天的校园背景）
    $ c2b_prepare_contacts()
    scene c2b_spring with Dissolve(0.8)
    show screen c2a_caption("2月27日 · 第二章 第二节")

    # word: p_148f0279 · 音频预留（静音） （切轻快的校园日常BGM）
    # word: p_6072b8d9; node: c2b_p_6072b8d9
    "寒假结束后，校园里的树慢慢冒出了新芽。"

    # word: p_5b18a8cf · 镜头 （切换宿舍背景）
    scene c2a_dorm_day with dissolve

    # word: p_7c8e8851 · 差分 （电脑上显示出排得密密麻麻的课表）
    show screen c2b_schedule()
    # word: p_59e398f8; node: c2b_p_59e398f8
    "课程表也像跟着发芽似的，比上学期长得茂盛了不少。"

    # TODO 梦龙立绘与趴桌动作缺失，用宿舍剪影和下沉动作占位。
    show c2b_dormmate as c2b_ml at c2b_in(474)
    # word: p_294207ad; node: c2b_p_294207ad
    ml "以前我觉得大学生活就应该是打游戏，谈恋爱，偶尔上课。"
    # word: p_75a21009; node: c2b_p_75a21009
    ly "现在呢？"

    show c2b_dormmate as c2b_ml at c2b_lower(474)
    # word: p_5fa112e3; node: c2b_p_5fa112e3
    ml "现在的大学生活是写作业，复习考试，天天上课。呃啊......"

    hide screen c2b_schedule
    hide c2b_ml
    with chara_trans
    # word: p_28b4813d; node: c2b_p_28b4813d
    "我深表赞同，随后系好鞋带，准备去上体育课。"
    # word: p_7139e8c7; node: c2b_p_7139e8c7
    "风芩组那边的手书已经彻底完工，我原本以为能稍微清闲几天。"
    # word: p_007500c1; node: c2b_p_007500c1
    "事实证明，组织部的“清闲”是一种不能随便说出口的东西。"

    # word: p_56212478 · 镜头 （切换操场背景）
    hide screen c2a_caption
    scene westcorch with fade

    # word: p_2475fb24 · 音频预留（静音） （远处传来集合的哨声，夹着几声篮球落地的声音）
    # word: p_4f117832; node: c2b_p_4f117832
    ly "真不妙啊，马上还有体育课......"

    # word: p_352b9391 · 音频预留（静音） （手机消息提示音，切换成组织部工作时的、轻快的BGM）

    # word: p_24f0acb8 · 镜头 （切换消息界面，和渡鸥学姐的私聊）
    # 手机只是叠层，切回后仍是西操场。

    call phonemsg_c2b_0227_offer from c2b_after_0227_offer    # 渡鸥交办海报

    show screen c2b_context("duou")
    # word: p_478dd095; node: c2b_p_478dd095
    "邦邦前辈，就是绘画组的部长，名字很可爱的绘画糕手。"
    hide screen c2b_context

    call phonemsg_c2b_0227_artist from c2b_after_0227_artist    # 确认绘画组负责人

    show screen c2b_context("duou")
    # word: p_4e446c40; node: c2b_p_4e446c40
    "看到这个名字，我在脑海里搜索了一下。"
    # word: p_28870bcc; node: c2b_p_28870bcc
    "很快，社员大会上那个坐在我旁边的文静身影浮现了出来。"

    # word: p_7e485284 · 镜头 （画面短暂切换社员大会上文竹低着头的样子，随后切回）
    hide screen c2b_context
    # 闪回单独盖在操场上，保留主场景。文竹穿上一学期的服装。
    show room2 as c2b_memory
    show c2a_memory_shade
    show wenzhu2 as c2b_wz at c2b_lower(1060)
    with dissolve
    pause 0.85
    hide c2b_wz
    hide c2a_memory_shade
    hide c2b_memory
    with chara_trans

    call phonemsg_c2b_0227_class from c2b_after_0227_class    # 体育课前的叮嘱

    # word: p_3b4224a3 · 镜头 （从青枫的群成员列表点开文竹的头像，切换到临时会话。（这个目前暂时存疑，因为我不清楚手机系统做到什么程度））
    # 主角从群成员里点开头像。这里是既定操作，不给玩家多加一道选择。
    call screen c2b_request(members=True)

    call phonemsg_c2b_0227_temp from c2b_after_0227_temp    # 文竹 · 临时会话

    # word: p_587f851f · 镜头 （退出消息界面，切换西操场背景）
    with chara_trans

    # word: p_316d835f · 音频预留（静音） （工作BGM停，体育老师的声音从画外传来）
    # word: p_1c5780be; node: c2b_p_1c5780be
    c2b_coach "点名签到，签完以后先绕操场慢跑两圈。"

    # word: p_05cca606 · 音频预留（静音） （跑步声由近到远，画面淡出，再淡入时加入点喘气声）
    scene black with Dissolve(0.45)
    pause 0.35
    scene westcorch2 with Dissolve(0.65)
    # word: p_68e521d2; node: c2b_p_68e521d2
    "两圈慢跑跑完，我趁分组休息的工夫，往操场四周看了一圈。"

    # word: p_5541373f · 镜头 （切换消息界面，文竹的临时会话）
    # 从同一临时会话的记录继续，不加入好友列表。

    call phonemsg_c2b_0227_seat from c2b_after_0227_seat    # 看台旁的树荫

    # word: p_5352f824 · 镜头 （退出消息界面，镜头转向西操场的看台）
    # TODO 缺少西操场看台近景，以跑道侧景和树影分两次推进。
    scene c2b_field at c2b_pan with dissolve
    # word: p_691756b8; node: c2b_p_691756b8
    "我随意扫了一眼，就在操场旁边的看台阴影下看到了一个熟悉的身影。"

    # word: p_1d7ec9de · 差分 （这边可以在文竹立绘的周围插几个小画面，展示她的随身物品，如果能做到的话，这个描述就可以删掉）
    show c2b_w_draw as c2b_wz at c2b_in(1310, 1)
    show screen c2b_insert("c2b_desk", 545, 409, 1.05, dx=-90)
    with chara_trans
    # word: p_1d7ec9de; node: c2b_p_1d7ec9de
    "她坐在台阶边缘，膝盖上放着平板。数位笔在屏幕上快速移动，旁边还摆着一本速写本和一个保温杯。"
    # word: p_00002260; node: c2b_p_00002260
    "咖啡色的发辫垂在脸侧，随着她低头的动作轻轻晃动。"

    # word: p_2e7cfb23 · 音频预留（静音） （脚步声走近，数位笔轻轻点在屏幕上的声音停了）
    hide screen c2b_insert
    show c2b_w_plain as c2b_wz at c2b_shift(1120)
    with chara_trans
    # word: p_2e7cfb23; node: c2b_p_2e7cfb23
    "我朝看台走了过去。文竹似乎听到了我的脚步声，抬起头来。"

    # word: p_579a437e · 差分 （抬头，眼睛微微睁大）
    show c2b_w_up as c2b_wz at c2b_flinch(1120) with chara_trans
    # word: p_579a437e; node: c2b_p_579a437e
    wz "落，落鸢同学？"
    # word: p_6da80b6d; node: c2b_p_6da80b6d
    ly "果然是你。"

    show c2b_w_tilt as c2b_wz at c2b_at(1120) with chara_trans
    # word: p_10316985; node: c2b_p_10316985
    wz "你怎么过来了？"
    # word: p_2fdb7e61; node: c2b_p_2fdb7e61
    ly "我想看看你是怎么设计海报的。"

    # word: p_7d8d4163 · 差分 （有点不好意思，低头）
    show c2b_w_shy as c2b_wz at c2b_lower(1120) with chara_trans
    # word: p_7d8d4163; node: c2b_p_7d8d4163
    wz "其实......也没有什么好看的。"

    # TODO 抱板手势缺失，平板从画面中央向她怀里收回。
    show screen c2b_insert("c2b_desk", 1110, 635, 0.50, dx=-280)
    # word: p_3f955259; node: c2b_p_3f955259
    "她下意识把平板往自己怀里收了一点。这个动作让我想起了文竹在社员大会上的样子，她似乎很不习惯别人注视的目光。"

    # word: p_5b85a54c · 音频预留（静音） （切换轻松一点的日常音乐，背景有一些操场上的声音）

    hide screen c2b_insert
    show c2b_w_plain as c2b_wz at c2b_at(1120) with chara_trans
    # word: p_54295ab1; node: c2b_p_54295ab1
    ly "没事，我只是有点好奇，你为什么能在体育课上画画。"
    # word: p_10dc8621; node: c2b_p_10dc8621
    wz "因为我在B班上体育课。"
    # word: p_5ddf5682; node: c2b_p_5ddf5682
    ly "体质增强班？我只是听说过，有什么特殊的地方吗？"
    # word: p_744e5aaa; node: c2b_p_744e5aaa
    wz "就是保健性质的课，和普通班的要求不一样。"

    # word: p_1fb8c51c · 差分 （语气很平常，好像很熟练）
    show c2b_w_plain as c2b_wz at c2b_nod(1120)
    # word: p_1fb8c51c; node: c2b_p_1fb8c51c
    wz "我身体一直不太好，医生建议不要做太剧烈的运动。老师安排过适合我们的活动，做完就可以在旁边休息。"
    # word: p_1d86b809; node: c2b_p_1d86b809
    ly "原来如此。"

    show c2b_w_tilt as c2b_wz at c2b_at(1120) with chara_trans
    # word: p_6bb8f209; node: c2b_p_6bb8f209
    wz "你也是来休息的吗？"
    # word: p_467e32b7; node: c2b_p_467e32b7
    ly "我是来贯彻新时代大学生的自主精神的。"

    # word: p_5ab2a787 · 差分 （歪头，没听懂）
    show c2b_w_tilt as c2b_wz at c2b_tilt(1120)
    # word: p_5ab2a787; node: c2b_p_5ab2a787
    wz "......？"
    # word: p_40702654; node: c2b_p_40702654
    ly "换句话说，呃，就是来摸鱼的。"

    # word: p_37c0c66b · 差分 （忍着笑，看了一眼跑道那边）
    show c2b_w_smile as c2b_wz at c2b_at(1120) with chara_trans
    # word: p_37c0c66b; node: c2b_p_37c0c66b
    wz "那你等会儿还要回去吗？"
    # word: p_0b72120a; node: c2b_p_0b72120a
    ly "老师说可以休息几分钟，等会儿还得回去练习。"

    # word: p_0a1d0608 · 差分 （立绘往旁边闪了一点）
    show c2b_w_smile as c2b_wz at c2b_shift(1370)
    # word: p_0a1d0608; node: c2b_p_0a1d0608
    wz "那你坐吧，我这里还有位置。"

    # word: p_4f8fccd8 · 镜头 （切换到看台旁树荫下）
    hide c2b_wz
    scene c2b_shade
    show c2a_memory_shade
    show c2b_w_draw as c2b_wz at c2b_at(1340, 1020)
    with dissolve

    # word: p_50b959c2 · 音频预留（静音） （日常BGM淡出，近处是风吹树叶的声音，远处偶尔传来篮球声）
    # word: p_74525493; node: c2b_p_74525493
    "我在她旁边坐了下来。看台附近很安静，远处偶尔传来篮球落地的声音。风从操场另一边吹过来，带着一点青草和橡胶跑道的味道，还有一股陌生的香味。"

    # word: p_78d7a3d1 · 差分 （这里也许可以做一张看台的特殊立绘。文竹坐在画面右边，平板搭在膝盖上，左下角露出落鸢撑在台阶上的手。数位板放在两人中间）
    # TODO 看台双人特殊立绘：暂用右侧文竹坐姿替代，膝上平板在两人中间；缺左下撑地的手。
    show screen c2b_insert("c2b_desk", 900, 590, 0.72)

    show c2b_w_draw as c2b_wz at c2b_nod(1340, 1020)
    # word: p_642e53b4; node: c2b_p_642e53b4
    "文竹重新低下头，在屏幕上添了几笔。"

    # word: p_37f6f86c · 镜头 （切到海报草稿的特写）
    hide screen c2b_insert
    # TODO 草稿压住的花瓣和画框裂缝用同一张线稿，之后从原图裁切放大。
    show screen c2b_insert("c2b_draft", 620, 385, 0.93, dx=-660)
    with chara_trans

    # word: p_7c1243a9 · 音频预留（静音） （切文竹的个人曲，开头轻一点，旋律随着画面铺开）
    # word: p_4d85e0e5; node: c2b_p_4d85e0e5
    "那是一片正在盛放的花海。"

    # word: p_58308d3d · 差分 （落鸢坐在文竹右侧，海报的草稿，也就是数位板上的画面，可以从屏幕的左侧缓缓插入，具体不好说，看效果吧）
    # word: p_58308d3d; node: c2b_p_58308d3d
    "她在花瓣旁标了红、橙和亮黄几种颜色，层层叠叠的轮廓像一团燃烧的火焰。花海中央站着一个抱着画框的少女，裙摆被风吹起，向四面八方延伸出大片明亮的线条。"
    # word: p_58f0e2ad; node: c2b_p_58f0e2ad
    "勾出的花朵还没有上色，却已经有一种强烈的生命力扑面而来。"
    # word: p_4c73c4b7; node: c2b_p_4c73c4b7
    ly "......很漂亮。"

    # word: p_60b5b8ea · 镜头 （切回看台旁的背景）
    hide screen c2b_insert
    show c2b_w_draw as c2b_wz at c2b_at(1190, 1000) with dissolve
    # word: p_5545d016; node: c2b_p_5545d016
    "文竹握笔的手停了一下。"

    # word: p_270d34cb · 差分 （嘴角稍微扬起来一点）
    show c2b_w_smile as c2b_wz at c2b_at(1190, 1000) with chara_trans
    # word: p_270d34cb; node: c2b_p_270d34cb
    wz "谢谢。"
    # word: p_3062c189; node: c2b_p_3062c189
    wz "邦邦学长说，这次想让风小芩带大家走进萌歌会。画里抱着画框的就是她。"
    # word: p_5b3b0f6a; node: c2b_p_5b3b0f6a
    ly "可以介绍一下你的设计思路吗？"

    # word: p_2360a780 · 差分 （作思考状，随后轻轻点头）
    show c2b_w_look as c2b_wz at c2b_nod(1190, 1000) with chara_trans
    # word: p_2360a780; node: c2b_p_2360a780
    wz "我也不知道该怎么说，就是......希望大家看到以后，会觉得很开心，会感觉到希望与温暖。"
    # word: p_2113a81b; node: c2b_p_2113a81b
    ly "那看起来，这张海报效果还不错，预备上色的颜色很热闹，像马上要从纸上跑出来一样。"

    show c2b_w_tilt as c2b_wz at c2b_tilt(1190, 1000) with chara_trans
    # word: p_1a356d08; node: c2b_p_1a356d08
    wz "跑出来......"
    # word: p_5fae3d15; node: c2b_p_5fae3d15
    ly "我说得可能不太准确。"

    # word: p_68d8c39f · 差分 （摇了摇头）
    show c2b_w_smile as c2b_wz at c2b_no(1190, 1000)
    # word: p_68d8c39f; node: c2b_p_68d8c39f
    wz "没有，很准确。"
    # word: p_7634da61; node: c2b_p_7634da61
    "她的声音比刚才稍微大了一点。"

    show c2b_w_laugh as c2b_wz at c2b_at(1190, 1000) with chara_trans
    # word: p_1f052c3a; node: c2b_p_1f052c3a
    wz "我......很喜欢有生命力的画面。人物要像真的在呼吸，风也要像真的会吹过来。"
    # word: p_00ebc48a; node: c2b_p_00ebc48a
    ly "所以你想让这张画很明亮，很......热闹。"

    # word: p_6f7c64d8 · 差分 （认真地想了想）
    show c2b_w_look as c2b_wz at c2b_tilt(1190, 1000) with chara_trans
    # word: p_6f7c64d8; node: c2b_p_6f7c64d8
    wz "因为，我不太擅长画安静的东西。"
    # word: p_6645e2d9; node: c2b_p_6645e2d9
    ly "可是你本人很安静。"

    # word: p_0ff9a5bc · 差分 （瞥了落鸢一眼，随后又低下头）
    show c2b_w_shy as c2b_wz at c2b_lower(1190, 1000) with chara_trans
    # word: p_0ff9a5bc; node: c2b_p_0ff9a5bc
    wz "......画画的时候可以把想说的话都画出来。"
    # word: p_28d19d23; node: c2b_p_28d19d23
    ly "把想说的话都画出来......"
    # word: p_33e31379; node: c2b_p_33e31379
    "对于不擅长言语表达的她来说，画面大概就是另一种语言。"
    # word: p_569de4f0; node: c2b_p_569de4f0
    ly "说起来，我好像见过你的画。"

    # word: p_46347808 · 音频预留（静音） （文竹的个人曲戛然而止（这里存疑，我不确定这样效果怎样，一般来说这里会停））

    show c2b_w_up as c2b_wz at c2b_flinch(1190, 1000)
    # word: p_25bb6d3b; node: c2b_p_25bb6d3b
    "文竹的肩膀明显绷紧了。"

    # word: p_71fb8a33 · 差分 （神色慌张）
    show c2b_w_shy as c2b_wz at c2b_no(1190, 1000) with chara_trans
    # word: p_71fb8a33; node: c2b_p_71fb8a33
    wz "在，在哪里？"
    # word: p_1d7a3871; node: c2b_p_1d7a3871
    ly "网上，我没猜错的话，你的账号叫“竹间风”，对吗？"

    # TODO 缺发尾摆动差分，树影扫过代风。
    show c2b_beam at c2b_light
    # word: p_4f7409a9; node: c2b_p_4f7409a9
    "风从操场上吹过去，她的发尾轻轻飘起。"

    # word: p_16fc7a30 · 差分 （惊讶，声音放得很轻）
    show c2b_w_up as c2b_wz at c2b_at(1190, 1000) with chara_trans
    # word: p_16fc7a30; node: c2b_p_16fc7a30
    wz "你......认识这个账号？"
    # word: p_382e6fca; node: c2b_p_382e6fca
    ly "高中时就关注了。"
    # word: p_0595f3c2; node: c2b_p_0595f3c2
    ly "你的颜色很特别。明明画的是同人图，人物却总像刚刚从原作里挣脱出来，跑到了另一个更明亮的世界。"

    # word: p_57bd857b · 差分 （不再低着头，开始直视落鸢）
    hide c2b_beam
    show c2b_w_plain as c2b_wz at c2b_shift(1060, 975) with chara_trans
    # word: p_57bd857b; node: c2b_p_57bd857b
    wz "你看过哪些画？"
    # word: p_588a2c9a; node: c2b_p_588a2c9a
    ly "你画过的那几张主角群像，还有一张夏日祭的插画。那张图下面的评论区都在“膜拜大佬”。"

    # word: p_2588c875 · 音频预留（静音） （文竹的个人曲重新开始）

    show c2b_w_laugh as c2b_wz at c2b_nod(1060, 975) with chara_trans
    # word: p_6a9784b5; node: c2b_p_6a9784b5
    "她没有忍住，扑哧一声笑了出来。"
    # word: p_54044420; node: c2b_p_54044420
    ly "我还给你发过私信，你当时发了一张To签给我。你看"

    # word: p_582d77ad · 镜头 （切换消息界面，落鸢和“竹间风”在网站上的聊天记录（可能需要我们自己设计一个小网站，应该不难））
    # 网站私信仅为旧记录镜头，不写入落鸢的手机。To签内容待补。
    window hide
    show screen c2b_old_mail() with dissolve

    # word: p_00497756 · 差分 （聊天记录往上翻，停在那张To签上。）
    pause 1.8

    # word: p_2553bf33 · 镜头 （退出消息界面，切回看台，两人还靠在一起看手机）
    hide screen c2b_old_mail
    show c2b_w_smile as c2b_wz at c2b_at(1040, 985)
    with dissolve
    window auto
    # word: p_0cbead47; node: c2b_p_0cbead47
    ly "没想到“竹间风”就在我身边。"

    # word: p_1a96df08 · 差分 （眼睛瞪大，有些不敢相信）
    show c2b_w_up as c2b_wz at c2b_at(1040, 985) with chara_trans
    # word: p_1a96df08; node: c2b_p_1a96df08
    wz "我也没想到你会记得。"
    # word: p_23323191; node: c2b_p_23323191
    ly "这种程度的关注者，应该算不上什么吧。"

    # word: p_5bc7675f · 差分 （说完又重新低下头）
    show c2b_w_draw as c2b_wz at c2b_lower(1040, 985) with chara_trans
    # word: p_5bc7675f; node: c2b_p_5bc7675f
    wz "对我来说，已经很重要了。"
    # word: p_66cee729; node: c2b_p_66cee729
    "她的声音低得快要被风吹散，我侧过头看她，却只看见她认真画画的侧脸。"

    show c2b_w_shy as c2b_wz at c2b_at(1040, 1011) with dissolve
    # word: p_5624efed; node: c2b_p_5624efed
    "不知道是因为阳光，还是因为刚才那句话，她的耳朵有些发红。"
    # word: p_4212165e; node: c2b_p_4212165e
    "......"

    # word: p_3d287c63 · 镜头 （切换海报草稿特写，这次放大画框的边角）
    show c2b_w_draw as c2b_wz at c2b_shift(1330, 1000)
    show screen c2b_insert("c2b_flower", 568, 391, dx=-120)
    with dissolve
    # word: p_23fcb6ef; node: c2b_p_23fcb6ef
    "我凑近看了一点，才发现那片花海并不十分整齐。"
    # word: p_06cd1b78; node: c2b_p_06cd1b78
    "有的花被风吹弯了，花瓣也不完整。最边缘的一朵从画框的裂缝里伸出来，细细的茎拐了个弯，还是向着上方。"
    # word: p_624de4b4; node: c2b_p_624de4b4
    ly "这朵为什么不画直一点？"

    # word: p_46b1ceea · 差分 （用笔抵着嘴思考）
    # TODO 无笔抵嘴动作，歪头思索占位。
    show c2b_w_look as c2b_wz at c2b_tilt(1330, 1000) with chara_trans
    # word: p_46b1ceea; node: c2b_p_46b1ceea
    wz "唔，如果全都长得很顺利，就感觉少了一点什么。"

    # word: p_38f197ef · 镜头 （切回看台树荫下）
    hide screen c2b_insert
    show c2b_w_draw as c2b_wz at c2b_at(1210, 1010)
    with dissolve
    # word: p_693ef4de; node: c2b_p_693ef4de
    ly "我可能就是因为这个关注你的。"

    show c2b_w_tilt as c2b_wz at c2b_at(1210, 990) with chara_trans
    # word: p_01333a68; node: c2b_p_01333a68
    "文竹抬起头，似乎没听清。"
    # word: p_62b8aec4; node: c2b_p_62b8aec4
    ly "看起来很累，也没有很轻松，但还是想往前走。你以前画的画里，也多次出现这样的主题。"

    show screen c2b_insert("c2b_draft", 739, 555, 0.48, dx=365)
    # word: p_45f79c36; node: c2b_p_45f79c36
    "她的笔停了下来。过了一会儿，才慢慢把平板往我这边挪了一点。"

    # word: p_5a398f25 · 差分 （抬眼，小心翼翼地确认）
    show c2b_w_up as c2b_wz at c2b_at(1210, 990) with chara_trans
    # word: p_5a398f25; node: c2b_p_5a398f25
    wz "这种细节，你也注意到了？"
    # word: p_38bd5749; node: c2b_p_38bd5749
    ly "嗯，当时还以为是你忘了画好，后来出现了很多次，才发现你是故意的。"

    # word: p_4d684d17 · 差分 （有点得意，捂着嘴笑）
    show c2b_w_laugh as c2b_wz at c2b_nod(1210, 990) with chara_trans
    # word: p_4d684d17; node: c2b_p_4d684d17
    wz "那个，我当时考虑了一会儿。"
    # word: p_2daaabd8; node: c2b_p_2daaabd8
    ly "原来是这样，差点就被我这个外行锐评了。"
    # word: p_0cb865ec; node: c2b_p_0cb865ec
    "她笑了，笑声很轻，像怕惊动了什么。"

    hide screen c2b_insert
    # TODO 杯子倒下、手指相碰的双人手部 CG 缺失。用随身物特写及文竹猛地缩手的节奏占位。
    show screen c2b_insert("c2b_desk", 575, 485, 0.96)
    show c2b_w_up as c2b_wz at c2b_flinch(1210, 990)
    # word: p_6750a017; node: c2b_p_6750a017
    "风把文竹放在旁边的保温杯吹倒了，我伸手去扶，文竹的指尖也碰过来，碰到我的手背又很快缩回去。"

    hide screen c2b_insert
    show c2b_w_cup as c2b_wz at c2b_lower(1210, 990) with chara_trans
    # word: p_44ec58e5; node: c2b_p_44ec58e5
    wz "谢谢。我把杯子收起来......"

    # word: p_730db0bc · 差分 （药盒在她俯身时露出一角，这边用插入小画面给个特写）
    show screen c2b_insert("c2b_medicine", 736, 516, dx=75)
    # word: p_1ccbc525; node: c2b_p_1ccbc525
    "文竹的口袋里露出一盒没见过的药，她把它往里面推了推，没有解释。"

    # word: p_772cb597 · 音频预留（静音） （一声短哨打断文竹的BGM）
    hide screen c2b_insert
    show c2b_w_up as c2b_wz at c2b_at(1210, 990) with chara_trans
    # word: p_7e4c1e72; node: c2b_p_7e4c1e72
    "远处传来体育老师的哨声。"
    # word: p_754489b1; node: c2b_p_754489b1
    c2b_coach "还在休息的同学准备集合，马上进行第二项练习！"

    # word: p_5a8ab7b4 · 差分 （小声提醒）
    show c2b_w_smile as c2b_wz at c2b_at(1210, 990) with chara_trans
    # word: p_5a8ab7b4; node: c2b_p_5a8ab7b4
    wz "要集合了。"
    # word: p_00628ab0; node: c2b_p_00628ab0
    ly "那我得回去了，初稿还没确认完，等下课再接着聊吧。"

    show c2b_w_smile as c2b_wz at c2b_nod(1210, 990)
    # word: p_2e58b90f; node: c2b_p_2e58b90f
    "文竹点了点头，像是认可了这个理由。"

    # word: p_322aa709 · 音频预留（静音） （第二声哨响）
    # word: p_350a048a; node: c2b_p_350a048a
    c2b_coach "风落鸢！人呢？"

    # word: p_7ed64462 · 镜头 （切回跑道旁，画面轻晃一下）
    hide c2b_wz
    hide c2a_memory_shade
    scene westcorch2 with hpunch
    # word: p_3d966c66; node: c2b_p_3d966c66
    ly "糟了！到！"

    show c2b_pe_silhouette as c2b_pe at c2b_in(945)
    # word: p_3aa1b9f3; node: c2b_p_3aa1b9f3
    "体育老师看了我一眼，一副看穿我的样子，没有多说什么。"
    # word: p_64a344b7; node: c2b_p_64a344b7
    c2b_coach "休息结束了，下次早点归队。"
    # word: p_4932c555; node: c2b_p_4932c555
    ly "好的......"

    # word: p_4fb8033d · 音频预留（静音） （切换校园日常BGM）
    hide c2b_pe with chara_trans

    # word: p_49af9a96 · 差分 （远处文竹低头捂住嘴偷笑，随后马上把脸转向另一边）
    show c2b_w_far as c2b_wz at c2b_at(1450, 716, 0.64) with dissolve
    pause 0.45
    show c2b_w_far as c2b_wz at c2b_out(1)
    pause 0.38
    hide c2b_wz
    # word: p_1ed8fc8c; node: c2b_p_1ed8fc8c
    "没办法，体育课剩下的时间里，我也不好再溜号了。倒也不是突然认识到了锻炼的重要性，只是不想被记旷课，而且被体育老师安排最后去还球......"

    # word: p_2664c063 · 镜头 （切换消息界面）
    show screen c2b_request() with chara_trans
    # word: p_4732d0ba; node: c2b_p_4732d0ba
    "下课前，手机里多了一条好友申请。"
    # word: p_28792b3d; node: c2b_p_28792b3d
    "验证消息只有两个字：文竹"

    hide screen c2b_request
    $ contact_add_friend("wenzhu")
    $ c2b_attachment("wenzhu", "文竹", "c2b_brush")
    show screen c2b_context("wenzhu")
    # word: p_0b8c0b10; node: c2b_p_0b8c0b10
    "我点了通过，很快收到了一个抱着画笔的卡通小人，似乎是“你好”的意思。"
    hide screen c2b_context

    call phonemsg_c2b_0227_brush from c2b_after_0227_brush    # 抱画笔的小人

    # word: p_512bde91 · 音频预留（静音） （切换轻快的工作BGM）

    scene black with dissolve
    # word: p_461c92be; node: c2b_p_461c92be
    "几天后。"
    return


# 3月3日 · 海报线稿
label C2b_0303:
    # word: p_70b50379 · 镜头 （3月3日，切换消息界面（这种日期后面直接接消息节目的，日期可以直接在消息节目上体现））
    $ c2b_prepare_contacts(after_class=True)
    scene c2a_dorm_day

    call phonemsg_c2b_0303_line from c2b_after_0303_line    # 文字和伸出来的手

    show screen c2b_context("wenzhu")
    # word: p_482f1201; node: c2b_p_482f1201
    "......"
    hide screen c2b_context
    return


# 3月7日 · 删掉的问候
label C2b_0307:
    # word: p_099a835d · 镜头 （3月7日晚，切换消息界面，文竹发来上完底色的海报）
    $ c2b_prepare_contacts(after_class=True)
    scene c2b_night

    call phonemsg_c2b_0307_base from c2b_after_0307_base    # 底色与校医院

    # word: p_7aff4c66 · 差分 （输入框里一个字一个字打出“严不严重”，再删干净。）
    show screen c2b_context("wenzhu", "严不严重")
    # word: p_1648f397; node: c2b_p_1648f397
    "我看着这句话，刚打了“严不严重”，又删掉。"
    # word: p_5f477a5e; node: c2b_p_5f477a5e
    "之前在操场上，她只是说身体不太好，我也不方便深入问。"
    hide screen c2b_context

    call phonemsg_c2b_0307_rest from c2b_after_0307_rest    # 早点休息

    show screen c2b_context("wenzhu")
    # word: p_74550294; node: c2b_p_74550294
    "......"
    hide screen c2b_context
    return


# 3月12日 · 加油
label C2b_0312:
    # word: p_2b316b69 · 镜头 （3月12日，切换消息界面，文竹的私聊）
    $ c2b_prepare_contacts(after_class=True)
    scene c2a_dorm_day

    call phonemsg_c2b_0312_run from c2b_after_0312_run    # 两千四

    $ c2b_attachment("wenzhu", "文竹", "c2b_cheer")
    show screen c2b_context("wenzhu")
    # word: p_19c65ed9; node: c2b_p_19c65ed9
    "过了几秒，屏幕上又出现那个抱着画笔的小人。这次头顶多了两个字：加油。"

    show screen c2b_insert("c2b_cheer", 1550, 300, 1.4)
    # word: p_379c9e50; node: c2b_p_379c9e50
    "我盯着它看了一会儿，顺手保存下来。"

    hide screen c2b_insert
    # word: p_7b268296; node: c2b_p_7b268296
    "......"

    # word: p_4f59897c · 差分 （还是以消息界面为主背景，各个角落插入不同的图片把画面填满，有一种充实的感觉）
    show screen c2b_album()
    # word: p_7ffa3793; node: c2b_p_7ffa3793
    "之后的日子里，文竹发来的图片渐渐把聊天记录填满。中间也夹着食堂新出的菜、哪条路的玉兰开了、以及某间教室的光线很好。"
    hide screen c2b_album
    hide screen c2b_context
    return


# 3月22日 · 海报初审
label C2b_0322:
    # word: p_3f661e6c · 镜头 （3月22日，海报初审，切换宿舍背景）
    $ c2b_prepare_contacts(after_class=True)
    scene c2a_dorm_day with fade
    show screen c2a_caption("3月22日 · 海报初审")

    # word: p_631a0925 · 音频预留（静音） （工作BGM淡出）
    # word: p_1874c1a0; node: c2b_p_1874c1a0
    "约定的时间之前，文竹果然把海报的初版文件发了过来。"

    # word: p_0943c22a · 镜头 （切换海报的画面）
    hide screen c2a_caption
    show screen c2b_insert("c2b_first", 960, 384, 0.98) with dissolve
    pause 0.8

    # word: p_0073058f · 音频预留（静音） （切换成文竹的个人曲）
    # word: p_37a97927; node: c2b_p_37a97927
    "图片加载完成的瞬间，我差点以为自己点开了哪部动画的宣传图。"
    # word: p_3e9fb568; node: c2b_p_3e9fb568
    "花海、画框、颜料和飞舞的纸张被她重新组织到了一起。画面中央的风小芩伸出手，像是在邀请屏幕外的人一起走进那片耀眼的色彩。"
    # word: p_68fa17ed; node: c2b_p_68fa17ed
    "原本只是草稿里的明亮，在板绘完成以后变得更加鲜活。"
    # word: p_68f08fad; node: c2b_p_68f08fad
    "每一种颜色都很大胆，却没有互相争抢。阳光从画面上方落下来，花瓣和颜料颗粒朝四周飞散，像有一阵看不见的风将整个画面吹得活了起来。"
    # word: p_60833070; node: c2b_p_60833070
    "海报下方写着青枫动漫社的名字，字样干净利落，和画面里热烈的颜色形成了很好的平衡。"

    # word: p_50cf85bc · 镜头 （收起图片，切换消息界面）
    hide screen c2b_insert

    call phonemsg_c2b_0322_first from c2b_after_0322_first    # 收到海报初版

    show screen c2b_context("wenzhu")
    # word: p_26c3a45f; node: c2b_p_26c3a45f
    "过了一会儿，她又发来一条消息。"
    hide screen c2b_context

    call phonemsg_c2b_0322_thanks from c2b_after_0322_thanks    # 谢谢你喜欢

    show screen c2b_context("wenzhu")
    # word: p_7a9acb46; node: c2b_p_7a9acb46
    "这个女孩似乎不太擅长直接接受夸奖，却会把每一句肯定都认真记下来。"
    hide screen c2b_context

    call phonemsg_c2b_0322_praise from c2b_after_0322_praise    # 收下夸奖

    # word: p_0bcea28d · 镜头 （退出消息界面，切换海报画面）
    show screen c2b_insert("c2b_first", 960, 382, 0.94) with dissolve

    # word: p_58009c8a · 音频预留（静音） （切换正式的工作BGM）
    # word: p_38e32372; node: c2b_p_38e32372
    "不过，好看是一回事，能不能直接用又是另一回事。"

    # word: p_51c8761b · 差分 （把海报缩到手机大小，下面的字挤在了一起。放大，分别圈出小字和入口信息）
    hide screen c2b_insert
    show screen c2b_insert("c2b_marked", 960, 383, 0.94, "review")
    # word: p_771f4f25; node: c2b_p_771f4f25
    "我把海报缩到手机上，发现下方的小字有些挤。再对照场地消息，才发现最新确定的入口和初版要求不一样。我把需要改的两处圈出来，连同确认过的文字一起发了过去。"

    # word: p_4773887b · 镜头 （切换消息界面，把图片发过去）
    hide screen c2b_insert

    call phonemsg_c2b_0322_marks from c2b_after_0322_marks    # 圈出需要改动的地方

    # word: p_7b12535a · 镜头 （退出消息界面，切到电脑上的审核表）
    $ c2b_attachment("wenzhu", "文竹", "c2b_final_thumb")

    # word: p_7212eba0 · 差分 （修改稿里日期已经挪开，新的入口信息和下方留白一起入画。“待审核”变成“通过”）
    show screen c2b_approval() with dissolve
    # word: p_60002f8b; node: c2b_p_60002f8b
    "她很快又发来修改稿，我把确认后的文件交给渡鸥学姐，看着表格里的“待审核”变成了“通过”。"

    hide screen c2b_approval
    show screen c2b_insert("c2b_final", 960, 380, 0.95) with chara_trans
    # word: p_7dbfb76e; node: c2b_p_7dbfb76e
    "海报很快被打印了出来，大家都对海报给出了极高的评价，汐泉姐更是在群里连续发了十几个表情。"

    # word: p_0c7d4128 · 镜头 （切换消息界面）
    hide screen c2b_insert

    # word: p_4a4543bc · 音频预留（静音） （切群轻快的工作BGM，接两声紧挨着的消息提示音）

    call phonemsg_c2b_0322_group from c2b_after_0322_group    # 青枫群 · 海报通过

    # word: p_687bf1bd · 镜头 （退出消息界面）
    show screen c2b_insert("c2b_final", 960, 380, 0.95) with dissolve

    # word: p_6ad7ded7 · 音频预留（静音） （工作BGM淡出）
    # word: p_75e95d5a; node: c2b_p_75e95d5a
    "我想，这次经历之后，文竹会更加喜欢青枫的。"

    hide screen c2b_insert
    scene black with Dissolve(0.8)
    # word: p_68aa86ee; node: c2b_p_68aa86ee
    "......"
    return


# 4月9日 · 排练室门外
label C2b_0409:
    # word: p_5fb07fb4 · 镜头 （4月9日，切换轻音部排练室外的走廊）
    $ c2b_prepare_contacts(after_class=True)
    # TODO 缺排练室走廊，暂用教学楼大厅。敲门前不出现室内立绘。
    scene c2b_hall with fade
    show screen c2a_caption("4月9日 · 轻音部")
    # word: p_26cd96e2; node: c2b_p_26cd96e2
    "海报的事告一段落后，我的下一项工作，是跟进轻音部下属乐队live boom的排练。"
    # word: p_073c8074; node: c2b_p_073c8074
    "只不过，和他们的第一次接触，似乎就不太普通。"

    # word: p_22ad9108 · 音频预留（静音） （隔着门先听见一小段合奏。然后表现出就是，大概是键盘手慢了一拍，然后再传出人声，有那种隔着门的模糊）
    pause 0.55

    # word: p_0acd19ba · 音频预留（静音） （切平静，稍微有些凝重的音乐）
    # word: p_0acd19ba · 镜头 (这边场景不需要给到排练室内部，依旧是男主的视角)
    # word: p_02b6fc6b; node: c2b_p_02b6fc6b
    lx "停一下。"
    # word: p_0a450939; node: c2b_p_0a450939
    lx "从间奏前面两小节开始，再来一次吧。"
    # word: p_33b0d738; node: c2b_p_33b0d738
    c2b_keys "又来？这已经多少遍了啊......"
    # word: p_6f982a36; node: c2b_p_6f982a36
    c2b_keys "能不能先把后面排完？我们今天到现在，连一次结尾都没合过。"
    # word: p_4340f657; node: c2b_p_4340f657
    lx "但是前面的问题还没有解决。"
    # word: p_0b147dc9; node: c2b_p_0b147dc9
    c2b_keys "我知道，我知道这里有问题。"

    hide screen c2a_caption
    # word: p_3c39311e; node: c2b_p_3c39311e
    "我抬起准备敲门的手，犹豫了一下。"
    # word: p_27c984a6; node: c2b_p_27c984a6
    ly "（呃......我好像来得不太是时候？）"

    call C2b_0409_band from c2b_0409_band_done    # 乐队的分歧
    call C2b_0409_decision from c2b_0409_decision_done    # 空下来的琴凳
    call C2b_0409_rehearsal from c2b_0409_rehearsal_done    # 蓝雪试奏与合练
    call C2b_0409_hall from c2b_0409_hall_done    # 走廊的界限
    call C2b_0409_lanxue from c2b_0409_lanxue_done    # 蓝雪视角
    call C2b_0409_night from c2b_0409_night_done    # 落鸢的宿舍夜谈
    return


# 4月9日 · 乐队的分歧
label C2b_0409_band:
    # word: p_724fe354 · 镜头 （切换排练室内部的背景，这里开始就是乐队众人的视角了）
    # 乐队众人的视角，不能在这里打开落鸢的手机。这个作用域在回到走廊时结束。
    $ renpy.dynamic(contact_phone_available=False)
    # TODO 排练室、电子琴前坐姿、团子贝斯背带及键盘手差分缺失，暂用教室和剪影。
    scene c2b_band
    show c2b_keys_silhouette as c2b_kb at c2b_at(419, 1000)
    show c2b_l_still as c2b_lx at c2b_at(1465, lx_chara_ypos)
    show c2b_leader_silhouette as c2b_tz at c2b_in(924, 1)
    with dissolve
    # word: p_7f5837fb; node: c2b_p_7f5837fb
    c2b_leader "要不先休息5分钟吧，大家都累了。"

    show c2b_leader_silhouette as c2b_tz at c2b_out(-1)
    pause 0.32
    hide c2b_tz
    show c2b_keys_silhouette as c2b_kb at c2b_shift(554, 1000)
    show c2b_l_still as c2b_lx at c2b_shift(1326, lx_chara_ypos)
    # word: p_61a7f463; node: c2b_p_61a7f463
    c2b_keys "蓝雪，我上次就说过了，这一段我可能还需要一点时间。而且我也练了很久了......"

    # word: p_0939b9cb · 差分 （出言打断，稍微有点皱眉）
    show c2b_l_brow as c2b_lx at c2b_at(1326, lx_chara_ypos) with chara_trans
    # word: p_0939b9cb; node: c2b_p_0939b9cb
    lx "那为什么在这里还是会出错？"

    show c2b_keys_silhouette as c2b_kb at c2b_flinch(554, 1000)
    # word: p_71761a06; node: c2b_p_71761a06
    c2b_keys "你......因为我没你那么厉害，行了吧？"

    # word: p_1dcff3d8 · 差分 （平静，但眼神有些游离）
    show c2b_l_away as c2b_lx at c2b_at(1326, lx_chara_ypos) with chara_trans
    # word: p_1dcff3d8; node: c2b_p_1dcff3d8
    lx "我不是这个意思。"

    show c2b_keys_silhouette as c2b_kb at c2b_lower(554, 1000)
    # word: p_517d8cdb; node: c2b_p_517d8cdb
    c2b_keys "我知道你没这个意思，唉......"
    # word: p_57384a23; node: c2b_p_57384a23
    c2b_keys "我这周有两份实验报告，昨天晚上十一点多才从实验室出来。"
    # word: p_5ac824f2; node: c2b_p_5ac824f2
    c2b_keys "回去以后练到宿舍熄灯，还要被室友说键盘太吵。"
    # word: p_1105b8ad; node: c2b_p_1105b8ad
    c2b_keys "我已经，尽量在挤出时间来练习了，只是效果一直不理想。"

    show c2b_l_ask as c2b_lx at c2b_at(1326, lx_chara_ypos) with chara_trans
    # word: p_424376b6; node: c2b_p_424376b6
    lx "那明天晚上呢？"
    # word: p_150544fa; node: c2b_p_150544fa
    c2b_keys "......什么？"

    # word: p_68a05bfa · 差分 （歪头，真诚发问）
    show c2b_l_ask as c2b_lx at c2b_tilt(1326, lx_chara_ypos)
    # word: p_68a05bfa; node: c2b_p_68a05bfa
    lx "明天晚上我有空，可以陪着你单独练这一段。"

    show c2b_keys_silhouette as c2b_kb at c2b_no(554, 1000)
    # word: p_4c9f0117; node: c2b_p_4c9f0117
    c2b_keys "我想休息。"
    # word: p_4056184b; node: c2b_p_4056184b
    lx "那后天呢？"
    # word: p_773ab7b0; node: c2b_p_773ab7b0
    c2b_keys "蓝雪，你有没有听懂我在说什么？"

    # word: p_3ce73668 · 差分 （有些无辜的点头）
    show c2b_l_sure as c2b_lx at c2b_nod(1326, lx_chara_ypos) with chara_trans
    # word: p_3ce73668; node: c2b_p_3ce73668
    lx "你说没有时间，嗯。"
    # word: p_51f7d008; node: c2b_p_51f7d008
    c2b_keys "对，我没有时间。我也想有一天晚上，什么都不用做，回宿舍以后躺在床上玩玩手机。"
    # word: p_4d0f8133; node: c2b_p_4d0f8133
    c2b_keys "我当初来轻音部，就是觉得和大家一起练习、演奏，一起哭一起笑挺开心的。"
    # word: p_493fd050; node: c2b_p_493fd050
    c2b_keys "可是现在，我必须时刻关注自己哪里又弹的不好，哪里还需要练习。"

    show c2b_keys_silhouette as c2b_kb at c2b_shift(345, 1000)
    show c2b_l_still as c2b_lx at c2b_shift(1550, lx_chara_ypos)
    show c2b_leader_silhouette as c2b_tz at c2b_in(960)
    # word: p_763407c8; node: c2b_p_763407c8
    c2b_leader "那个，大家最近确实都比较忙，排练的安排也可以再商量......"
    # word: p_714bbbc5; node: c2b_p_714bbbc5
    c2b_keys "我上次也建议把这里改简单一点，你也不同意。"

    show c2b_l_brow as c2b_lx at c2b_at(1550, lx_chara_ypos) with chara_trans
    # word: p_70e47543; node: c2b_p_70e47543
    lx "可是，那一段是这首曲子最重要的部分。"
    # word: p_183cfb51; node: c2b_p_183cfb51
    c2b_keys "我知道。"

    # word: p_7ae43c0c · 差分 （没有察觉气氛不对，还有些理直气壮的表情）
    show c2b_l_sure as c2b_lx at c2b_nod(1550, lx_chara_ypos) with chara_trans
    # word: p_7ae43c0c; node: c2b_p_7ae43c0c
    lx "而且，曲子是我们一起选的。"

    # word: p_0d7f0eb2 · 差分 （这边给她的乐谱一个特写，比如密密麻麻的记号，圈起来的重点之类的）
    # TODO 密记乐谱特写，手写圈记占位。
    show screen c2b_insert("c2b_score", 850, 397, 1.08, dx=-175)
    # word: p_0d7f0eb2; node: c2b_p_0d7f0eb2
    c2b_keys "我知道！"

    # word: p_6cec5275 · 音频预留（静音） （乐谱被重重拍在琴架上的声音）
    with hpunch
    pause 0.24
    hide screen c2b_insert

    show c2b_keys_silhouette as c2b_kb at c2b_flinch(345, 1000)
    # word: p_3d883fb4; node: c2b_p_3d883fb4
    c2b_keys "可这只是个社团活动啊！"

    # “不是正事”落到下一句时切脸，原台词不拆成额外点击。
    hide c2b_kb
    hide c2b_tz
    show c2b_l_still as c2b_lx at c2b_at(960, lx_chara_ypos)
    with chara_trans
    # word: p_383f73f9; node: c2b_p_383f73f9
    c2b_keys "我总不能为了这个，连自己的学业都不管了吧？这又不是正事！"

    # word: p_448aa3d8 · 差分 （“不是正事”说出口的时候就切到蓝雪，蓝雪的脸阴沉下去，有点吓人）
    show c2b_l_cold as c2b_lx at c2b_cold(960) with Dissolve(0.12)
    # word: p_448aa3d8; node: c2b_p_448aa3d8
    lx "......不是正事？"
    # word: p_34aeb324; node: c2b_p_34aeb324
    c2b_keys "我还有课，还要复习，还有实验......"

    # word: p_1d289aee · 差分 （冷冰冰的，神色有点愤怒）
    show c2b_l_cold as c2b_lx at c2b_at(960, lx_chara_ypos) with chara_trans
    # word: p_1d289aee; node: c2b_p_1d289aee
    lx "那我们现在在做什么？"

    show c2b_l_cold as c2b_lx at c2b_shift(1410, lx_chara_ypos)
    show c2b_keys_silhouette as c2b_kb at c2b_in(487, -1, 1000)
    # word: p_14340c0c; node: c2b_p_14340c0c
    c2b_keys "......"
    # word: p_4cad4827; node: c2b_p_4cad4827
    lx "如果你觉得这件事没有那么重要，就应该早点告诉大家。"

    # word: p_2843aa08 · 差分 （直视对方，脸色依旧难看，声音冷得像块冰）
    show c2b_l_cold as c2b_lx at c2b_cold(1410)
    # word: p_2843aa08; node: c2b_p_2843aa08
    lx "这样我们也有时间找其他人。"

    # word: p_3f766ef6 · 差分 （话说出口意识到说重了，神色后悔，紧要嘴唇，两只手手指紧紧缠在一起）
    # TODO 缺咬唇、双手交缠的后悔差分，暂以垂眼和退后表现。
    show c2b_l_regret as c2b_lx at c2b_lower(1504, lx_chara_ypos) with chara_trans
    pause 0.38

    show c2b_keys_silhouette as c2b_kb at c2b_shift(342, 1000)
    show c2b_leader_silhouette as c2b_tz at c2b_in(940)
    # word: p_404c4578; node: c2b_p_404c4578
    c2b_leader "蓝雪！"

    show c2b_keys_silhouette as c2b_kb at c2b_lower(342, 1000)
    # word: p_5d331ebb; node: c2b_p_5d331ebb
    c2b_keys "......也是。"
    # word: p_26253af6; node: c2b_p_26253af6
    c2b_keys "换个厉害一点的人，你们也能轻松不少。"

    # word: p_6534d6b4 · 差分 （欲言又止，眉头紧锁）
    show c2b_l_away as c2b_lx at c2b_at(1504, lx_chara_ypos) with chara_trans
    # word: p_6534d6b4; node: c2b_p_6534d6b4
    lx "我......"

    show c2b_leader_silhouette as c2b_tz at c2b_shift(815)
    # word: p_5b8f22bf; node: c2b_p_5b8f22bf
    c2b_leader "等等，她不是那个意思，我们可以再......"
    # word: p_133f2819; node: c2b_p_133f2819
    c2b_keys "团子，抱歉啊。"
    # word: p_540ad3ee; node: c2b_p_540ad3ee
    c2b_keys "我前几天就想和你说这件事了，一直没好意思开口。"

    show c2b_exit as c2b_kb at c2b_shift(333, 938) with chara_trans
    # word: p_657aea8c; node: c2b_p_657aea8c
    c2b_keys "这次萌歌会，我还是不参加了，以后也不用喊我了。"

    show c2b_exit as c2b_kb at c2b_out(-1)
    # word: p_5371e1fb; node: c2b_p_5371e1fb
    c2b_keys "节目单上记得把我的名字删掉。琴是轻音部的，我放在这里就好。"
    hide c2b_lx
    hide c2b_tz
    hide c2b_kb
    return


# 4月9日 · 空下来的琴凳
label C2b_0409_decision:
    # word: p_40197aad · 镜头 （切换排练室外走廊，落鸢的视角）
    # 回到落鸢视角，门外机位与敲门前相同。
    scene c2b_hall with dissolve

    show c2b_exit as c2b_kb at c2b_in(1000, 1)
    # word: p_79aa5bab; node: c2b_p_79aa5bab
    "一个女生打开门走了出来，我连忙往旁边让了让。"

    show c2b_exit as c2b_kb at c2b_lower(1000)
    # word: p_4b18b94b; node: c2b_p_4b18b94b
    c2b_keys "......不好意思。"

    show c2b_exit as c2b_kb at c2b_out(-1)
    # word: p_3ed8e70f; node: c2b_p_3ed8e70f
    "她低着头，快步从我身边走了过去。"

    # word: p_6ee92f5c · 音频预留（静音） （急促的脚步声远去，排练室里只剩下音箱的电流底噪，BGM停止）
    hide c2b_kb

    show c2b_leader_silhouette as c2b_tz at c2b_in(1060, 1)
    # word: p_01315093; node: c2b_p_01315093
    "一个挂着黑色贝斯背带的男生从排练室里追了出来。他额头上全是汗，神色慌张，手紧紧握成拳。"
    # word: p_195548e5; node: c2b_p_195548e5
    ly "那个，你好，我记得你是live boom的负责人？"

    show c2b_leader_silhouette as c2b_tz at c2b_nod(1060)
    # word: p_384a198e; node: c2b_p_384a198e
    c2b_leader "啊？对，没错，叫我团子就好。"
    # word: p_296e1faf; node: c2b_p_296e1faf
    ly "正好，我是组织部的，我们部长让我来......"
    # word: p_401fdd26; node: c2b_p_401fdd26
    c2b_leader "抱歉，你应该也看到了，live boom这边，出了一些问题。"

    # word: p_2b154bc1 · 差分 （镜头扫过坐立不安的几个人，最后停在蓝雪身上（其他人可以就不给正脸））
    hide c2b_tz
    scene c2b_door at c2b_pan
    # 担心的队员留剪影，窗边星兰不露正脸。相同门口机位在后面复用。
    show c2a_senior_placeholder as c2b_m1 at c2b_at(240, 766, 0.72)
    show c2a_senior_placeholder as c2b_m2 at c2b_at(572, 780, 0.78)
    show c2b_guitar as c2b_xl at c2b_at(953, 695, 0.69)
    show c2b_l_strings as c2b_lx at c2b_at(1490, 790, 0.82)
    with dissolve
    # word: p_4f68a882; node: c2b_p_4f68a882
    "我探头朝live boom的排练室里看了一眼。两个男生神色焦虑，坐立不安，一个女生在靠窗的位置默默发着消息。"

    # word: p_21cc67d3 · 差分 （这边给蓝雪一个特写，我有个想法是特写要尤其突出蓝雪的手其实也在微微颤抖，她的内心没有表现出来的那样平静）
    hide c2b_m1
    hide c2b_m2
    hide c2b_xl
    show c2b_l_strings as c2b_lx at c2b_at(1260, 904)
    # TODO 手部原画未到；本次在琴弦上的手轻轻发颤，稍后键盘上的同机位不抖。
    show screen c2b_insert("c2b_strings", 610, 490, 0.88, "tremble")
    with dissolve
    # word: p_21cc67d3; node: c2b_p_21cc67d3
    "只有一个长头发的女生，安静地坐在那里，轻轻拨弄着怀中的吉他，仿佛周遭的一切嘈杂都与她无关。"

    # word: p_0bb13e0d · 音频预留（静音） （两声很轻的吉他单音）
    pause 0.52

    hide screen c2b_insert
    show c2b_l_still as c2b_lx at c2b_at(1260, 904) with chara_trans
    # word: p_61338d38; node: c2b_p_61338d38
    "那个长头发的女生是蓝雪，我记得，社员大会那天，就是她递给我轻音部的传单。"
    # word: p_1e74d54e; node: c2b_p_1e74d54e
    "只是她在群里话不多，我还没有和她认真聊过。"

    hide c2b_lx
    scene c2b_hall
    show c2b_leader_silhouette as c2b_tz at c2b_at(1000)
    with dissolve
    # word: p_1d159603; node: c2b_p_1d159603
    c2b_leader "不好意思，你第一次来就碰上这种事。"
    # word: p_70bf74a0; node: c2b_p_70bf74a0
    ly "刚才......我听到了一些。"

    show c2b_leader_silhouette as c2b_tz at c2b_lower(1000)
    # word: p_03498257; node: c2b_p_03498257
    c2b_leader "我会再联系她，但......估计有点悬，这首曲子的间奏又离不开键盘。"
    # word: p_6422aae5; node: c2b_p_6422aae5
    ly "能找其他人帮忙吗？"

    show c2b_leader_silhouette as c2b_tz at c2b_no(1000)
    # word: p_14dbfb6a; node: c2b_p_14dbfb6a
    c2b_leader "别的乐队也要排节目，借不到人。换曲子也许还来得及，再拖就真的没法安排了。"
    # word: p_506f4e68; node: c2b_p_506f4e68
    "他说得很艰难，像是已经做足了心理准备。"
    # word: p_0eca17b4; node: c2b_p_0eca17b4
    c2b_leader "这首曲子，是大家准备了很久的，可继续下去也只会让所有人一起难堪。与其在台上出问题，不如现在就早做决断。"
    # word: p_5d194075; node: c2b_p_5d194075
    "我还没有回答，排练室里先传来了一个清冷的声音。"

    # word: p_6d0df0b2 · 差分 （冷冷的，但是很坚定）
    # 蓝雪的第一句从门内传来，镜头仍在团子身上。
    show c2b_leader_silhouette as c2b_tz at c2b_flinch(1000)
    # word: p_6d0df0b2; node: c2b_p_6d0df0b2
    lx "我不同意。"
    # word: p_68eb88ed; node: c2b_p_68eb88ed
    "那声音并不大，却让原本有些嘈杂的排练室安静了一瞬。"

    # word: p_7d543642 · 镜头 （切换排练室内背景，沿用刚才从门口看进去的方向）
    hide c2b_tz
    scene c2b_door
    show c2b_leader_silhouette as c2b_tz at c2b_at(523)
    show c2b_l_cold as c2b_lx at c2b_at(1400, lx_chara_ypos)
    with dissolve
    # word: p_764d142f; node: c2b_p_764d142f
    c2b_leader "蓝雪，现在的情况你也看到了。我们没有键盘手，也找不到替补。你要怎么演？"

    # word: p_5d170bd4 · 差分 （平复情绪，回到那张冷冰冰的脸）
    show c2b_l_still as c2b_lx at c2b_at(1400, lx_chara_ypos) with chara_trans
    # word: p_5d170bd4; node: c2b_p_5d170bd4
    lx "先试一试。"
    # word: p_3ceaea00; node: c2b_p_3ceaea00
    c2b_leader "这首曲子离不开键盘，间奏总不能直接空着。"

    show c2b_l_still as c2b_lx at c2b_shift(1285, lx_chara_ypos)
    # word: p_4b2a81c7; node: c2b_p_4b2a81c7
    lx "我说的是，我来试。"

    # TODO 卸吉他、拉琴凳、坐下缺动作差分。立绘移近后降低视线，让琴身入画。
    show c2b_k_plain as c2b_lx at c2b_shift(1120, 949)
    show c2b_leader_silhouette as c2b_tz at c2b_shift(391)
    show screen c2b_insert("c2b_keyboard", 1170, 652, 0.64)
    with chara_trans
    # word: p_5085a620; node: c2b_p_5085a620
    "她走到电子琴前，把身后的吉他放下，拉开琴凳坐了下来。"

    show c2b_leader_silhouette as c2b_tz at c2b_flinch(391)
    # word: p_02c703aa; node: c2b_p_02c703aa
    "团子和其他成员都愣住了。"

    # word: p_22d7eb24 · 差分 （微微抬眉，不解的神情）
    show c2b_k_ask as c2b_lx at c2b_tilt(1120, 949) with chara_trans
    # word: p_22d7eb24; node: c2b_p_22d7eb24
    lx "怎么，还有问题吗？"
    # word: p_53191496; node: c2b_p_53191496
    c2b_leader "你会弹电子琴？什么时候的事？"

    show c2b_k_plain as c2b_lx at c2b_at(1120, 949) with chara_trans
    # word: p_2f27d0e1; node: c2b_p_2f27d0e1
    lx "很久以前弹过。"
    # word: p_60ab0b60; node: c2b_p_60ab0b60
    "她说得干脆，似乎这几个字已经是她愿意提供的全部说明。"

    # word: p_79814e41 · 差分 （这里再给一个手部的特写，和前面颤抖的手呼应，蓝雪的心情已经平复下来）
    hide screen c2b_insert
    show c2b_leader_silhouette as c2b_tz at c2b_out(-1)
    show c2b_k_down as c2b_lx at c2b_at(1260, 904)
    show screen c2b_insert("c2b_keyboard", 610, 490, 0.88)
    with dissolve
    # word: p_79814e41; node: c2b_p_79814e41
    "我注意到，她把手放在琴键上时，动作非常自然。没有试探，也没有犹豫，指尖落下的第一个音干净得不像临时起意。"

    hide c2b_tz
    hide screen c2b_insert
    show c2b_k_plain as c2b_lx at c2b_at(960, 935)
    show c2b_leader_silhouette as c2b_tz at c2b_in(340)
    with chara_trans
    # word: p_4a8df829; node: c2b_p_4a8df829
    "几个成员互相看了看，表情依旧不太放心。"

    show c2b_guitar as c2b_xl at c2b_in(1550, 1, lx_chara_ypos)
    # word: p_52407be3; node: c2b_p_52407be3
    c2b_star "那段独奏的难度不低。"
    # word: p_25f0356f; node: c2b_p_25f0356f
    lx "我知道。"
    # word: p_61c5bfdd; node: c2b_p_61c5bfdd
    c2b_leader "蓝雪，演出的事大家可以再商量，大家也没有怪你的意思，你没必要把责任都揽过去。"
    # word: p_07d6f7d7; node: c2b_p_07d6f7d7
    lx "我没有。"
    # word: p_77d345b5; node: c2b_p_77d345b5
    c2b_leader "那你为什么一定要继续？"

    # word: p_3a8ce042 · 差分 （这句话稍微放慢一点，视线从乐队成员身上转过一圈）
    show c2b_k_look as c2b_lx at c2b_at(960, 935) with chara_trans
    pause 0.3
    # word: p_3a8ce042; node: c2b_p_3a8ce042
    c2b_lx_slow "我们已经准备了这么久，我想把它演完。"

    hide c2b_xl with chara_trans
    # word: p_1a60bb73; node: c2b_p_1a60bb73
    "团子沉默了，剩下三个成员小声交谈着。"
    # word: p_4f50d28a; node: c2b_p_4f50d28a
    lx "她可以离开，可决定留下来的人还在这里。"

    # word: p_301717ab · 差分 （语气坚定，但神色复杂，似乎想起了什么）
    show c2b_k_down as c2b_lx at c2b_lower(960, 935) with chara_trans
    # word: p_301717ab; node: c2b_p_301717ab
    lx "没有人有权替别人放弃。"
    # word: p_0e91164d; node: c2b_p_0e91164d
    "她说这句话的时候，声音仍旧没有什么起伏。所有人都看着她，包括我，却没有人说些什么。"

    show c2b_k_plain as c2b_lx at c2b_shift(1240, 935)
    show c2b_leader_silhouette as c2b_tz at c2b_shift(550)
    # word: p_2d660dda; node: c2b_p_2d660dda
    ly "如果还没试过，要不要先试一遍？"
    # word: p_4002ea80; node: c2b_p_4002ea80
    c2b_leader "可是......"
    # word: p_5925f466; node: c2b_p_5925f466
    ly "反正现在也没有定好换什么，先看看效果，真的不行，再一起想别的办法。"
    # word: p_23bbf0e3; node: c2b_p_23bbf0e3
    ly "还有时间。今天本来就是确认进度，还没到最后提交的时候。"

    # word: p_53b8c7cf · 差分 （看向落鸢，微微皱眉）
    show c2b_k_look as c2b_lx at c2b_at(1240, 935) with chara_trans
    # word: p_53b8c7cf; node: c2b_p_53b8c7cf
    lx "这算什么？我不需要你的保证。"
    # word: p_482a840e; node: c2b_p_482a840e
    ly "呃，我不是在给你保证，我也保证不了什么。"
    # word: p_58888e5b; node: c2b_p_58888e5b
    "她看了我一眼。我有点紧张，但这句话确实没有说错。"
    # word: p_740284e1; node: c2b_p_740284e1
    ly "我只是觉得，试完再决定，应该会更好一点。"

    # TODO 团子松开贝斯背带手部差分缺失，暂以肩膀放松和点头代替。
    show c2b_leader_silhouette as c2b_tz at c2b_lower(550)
    # word: p_36290845; node: c2b_p_36290845
    "团子学长慢慢松开了攥着贝斯背带的手。"

    show c2b_leader_silhouette as c2b_tz at c2b_nod(550)
    # word: p_3c71c695; node: c2b_p_3c71c695
    c2b_leader "行。那就试一遍。"

    show c2b_leader_silhouette as c2b_tz at c2b_shift(349)
    show c2b_k_plain as c2b_lx at c2b_shift(960, 935)
    # word: p_65a70aec; node: c2b_p_65a70aec
    c2b_leader "星兰，蓝雪要负责键盘的话，你帮忙一下吉他，应该没问题吧。"

    # word: p_2429e596 · 差分 （原稿仅有左括号，待确认）
    # TODO 本段黄色备注只有左括号。暂按接过吉他、上前回应处理。
    show c2b_guitar as c2b_xl at c2b_in(1540, 1, lx_chara_ypos)
    # word: p_2429e596; node: c2b_p_2429e596
    c2b_star "当然，学妹都这么有勇气了，我可不能掉链子啊。"

    # word: p_25530647 · 差分 （低着头，声音很轻）
    show c2b_k_down as c2b_lx at c2b_nod(960, 935) with chara_trans
    # word: p_25530647; node: c2b_p_25530647
    lx "谢谢学姐。"
    # word: p_26e45c54; node: c2b_p_26e45c54
    "她说得很小声，但我听见了。"
    return


# 4月9日 · 蓝雪试奏与合练
label C2b_0409_rehearsal:
    # word: p_78de1fdb · 音频预留（静音） （一些准备、调试设备时的杂音）

    # word: p_680af368 · 镜头 （切换电子琴旁、落鸢旁观排练的视角）
    hide c2b_tz
    hide c2b_xl
    hide c2b_lx
    scene c2b_piano
    show c2b_k_plain as c2b_lx at c2b_at(909, 930)
    with dissolve
    # word: p_2117dc2e; node: c2b_p_2117dc2e
    "趁着调试设备的工夫，我忍不住凑到蓝雪跟前。"
    # word: p_6133075e; node: c2b_p_6133075e
    ly "你有没有想过，如果自己搞砸了怎么办？"

    show c2b_k_ask as c2b_lx at c2b_at(909, 930) with chara_trans
    # word: p_27eb93af; node: c2b_p_27eb93af
    "蓝雪看了我一眼。"

    # word: p_385b46b8 · 差分 （迎上落鸢的视线，回答得很干脆）
    show c2b_k_look as c2b_lx at c2b_at(909, 930) with chara_trans
    # word: p_385b46b8; node: c2b_p_385b46b8
    lx "那就承担失败。"
    # word: p_2bf00616; node: c2b_p_2bf00616
    ly "出乎意料的爽快。"
    # word: p_3927e197; node: c2b_p_3927e197
    lx "因为没有别的答案。"

    # word: p_61f97200 · 差分 （低头调音色，手指在按键上停了一下）
    show c2b_k_down as c2b_lx at c2b_lower(909, 930) with chara_trans
    show screen c2b_insert("c2b_keyboard", 1010, 643, 0.70)
    # word: p_61f97200; node: c2b_p_61f97200
    lx "我不想让别人替我决定该不该继续。"
    # word: p_0882f585; node: c2b_p_0882f585
    "这句话听起来像在回答我，也像是在回答之前所有的质疑。"

    # word: p_4e66cf1a · 音频预留（静音） （蓝雪电子琴试音的声音）

    show c2b_k_down as c2b_lx at c2b_nod(909, 930)
    # word: p_610730ef; node: c2b_p_610730ef
    "她选好音色，试了几个和弦，低头听了听，又把音量往下调了一点。"

    # word: p_7cf87686 · 差分 （从落鸢站的位置看过去，蓝雪的侧脸在画面左上方，双手和琴键占下半部分。）
    # TODO 无电子琴侧脸特写，以左上半身和下方琴键拼成临时机位。
    hide screen c2b_insert
    show c2b_k_solo as c2b_lx at c2b_at(670, 892, 1.08)
    show screen c2b_insert("c2b_keyboard", 978, 612, 0.99)
    with dissolve

    # word: p_2bf05ef6 · 音频预留（静音） （电子琴单独弹前奏的声音）
    # word: p_318e45d4; node: c2b_p_318e45d4
    "下一刻，流畅的前奏从电子琴里流了出来。"
    # word: p_2ac76886; node: c2b_p_2ac76886
    "蓝雪弹得很稳，连换手的地方都听不出一点迟疑。"
    # word: p_0143974f; node: c2b_p_0143974f
    "电子琴的音色从她的指尖流出去，明亮而清晰，让原本还有些嘈杂的排练室安静下来。"

    # word: p_77da8692 · 音频预留（静音） （前奏停住后，乐队其他人因为愣神没有跟上，声音戛然而止）
    hide screen c2b_insert
    pause 0.6

    show c2b_k_plain as c2b_lx at c2b_at(940, 934)
    show c2b_leader_silhouette as c2b_tz at c2b_at(337)
    show c2b_guitar as c2b_xl at c2b_at(1560, lx_chara_ypos)
    with dissolve
    # word: p_4a67373a; node: c2b_p_4a67373a
    "前奏结束，乐队的其他成员和我，都有些愣神。"
    # word: p_4407a369; node: c2b_p_4407a369
    c2b_star "这就是你说的，先试一试？"

    # word: p_4b952451 · 差分 （点头，一脸理所当然）
    show c2b_k_shrug as c2b_lx at c2b_nod(940, 934) with chara_trans
    # word: p_4b952451; node: c2b_p_4b952451
    lx "嗯。"
    # word: p_7f477858; node: c2b_p_7f477858
    c2b_leader "蓝雪，你以前到底学了多久？"

    show c2b_k_plain as c2b_lx at c2b_at(940, 934) with chara_trans
    # word: p_15cdac38; node: c2b_p_15cdac38
    lx "不重要。"

    show c2b_guitar as c2b_xl at c2b_shift(1460, lx_chara_ypos)
    show screen c2b_insert("c2b_score", 1230, 589, 0.64, dx=140)
    # word: p_3262847f; node: c2b_p_3262847f
    "星兰学姐把吉他的谱往前翻了几页，和蓝雪确认了原本她分担的声部。"
    # word: p_5bf8764e; node: c2b_p_5bf8764e
    c2b_star "这里我还比较熟，不过后面叠在一起那段，要稍微改一下。"

    show c2b_k_reach as c2b_lx at c2b_shift(1030, 934) with chara_trans
    # word: p_72fce322; node: c2b_p_72fce322
    lx "我用键盘补底，主旋律给你。"

    # word: p_69aad5e3 · 音频预留（静音） （切换蓝雪乐队的乐队曲（其实也可以同时作为蓝雪的个人曲？））

    # word: p_695384be · 镜头 （场景不变，视角给到蓝雪特写）
    hide screen c2b_insert
    hide c2b_tz
    hide c2b_xl
    show c2b_k_down as c2b_lx at c2b_at(836, 962, 1.13)
    show screen c2b_insert("c2b_keyboard", 963, 636, 0.79)
    with dissolve
    # word: p_47f6b5d6; node: c2b_p_47f6b5d6
    "蓝雪的节奏很好。她的动作并不夸张，手腕始终保持着很小的幅度，每一个音都像经过计算。"

    show c2b_leader_silhouette as c2b_tz behind c2b_lx at c2b_in(1490, 1)
    # word: p_36613521; node: c2b_p_36613521
    "站在她旁边的团子偶尔看她一眼，似乎还没有完全从刚才的惊讶中恢复。"
    # word: p_7d675939; node: c2b_p_7d675939
    "眼看就要到间奏了，也就是刚才在门外听见的那一段。"

    # word: p_2a472146 · 镜头 （切换蓝雪弹琴的特殊立绘）
    # TODO 正式演奏 CG 缺失，键盘亮键、人物特写及光斑分别占位。
    hide c2b_tz
    hide screen c2b_insert
    show c2b_k_solo as c2b_lx at c2b_at(684, 1004, 1.18)
    show screen c2b_insert("c2b_solo", 1096, 587, 1.06, dx=184)
    with dissolve
    # word: p_7059fbf0; node: c2b_p_7059fbf0
    "我下意识屏住了呼吸。"

    # word: p_198bbea1 · 差分 （间奏响起时暂时隐去文本框，过几秒钟后，等到下一句旁白再出来）
    window hide
    $ renpy.dynamic(c2b_saved_quick=quick_menu, quick_menu=False)
    show c2b_beam at c2b_light
    pause 3.0
    hide c2b_beam
    $ quick_menu = c2b_saved_quick
    window auto
    # word: p_67629709; node: c2b_p_67629709
    "和刚才测试时相比，她的演奏变得更加锋利。电子琴的声音从安静的铺垫里抬起，穿过鼓点和贝斯，像是一束突然从云层里落下的光。"

    # word: p_04d4d368 · 镜头 （切回排练室全景）
    hide screen c2b_insert
    hide c2b_lx
    scene c2b_band
    show c2b_leader_silhouette as c2b_tz at c2b_at(362)
    show c2b_k_plain as c2b_lx at c2b_at(943, 940)
    show c2b_guitar as c2b_xl at c2b_at(1540, lx_chara_ypos)
    with dissolve

    show c2b_leader_silhouette as c2b_tz at c2b_lower(362)
    # word: p_4bbbcb28; node: c2b_p_4bbbcb28
    "曲子结束，团子松开贝斯，长长地呼出一口气。"
    # word: p_4a8c0405; node: c2b_p_4a8c0405
    c2b_leader "可以。"

    # 成员A画外接话。下一句切回蓝雪和星兰。
    hide c2b_tz
    hide c2b_lx
    hide c2b_xl
    with chara_trans
    # word: p_6f4f719c; node: c2b_p_6f4f719c
    c2b_member "何止可以。"

    show c2b_k_plain as c2b_lx at c2b_at(943, 940)
    show c2b_guitar as c2b_xl at c2b_flinch(1540, lx_chara_ypos)
    with chara_trans
    # word: p_338c06f0; node: c2b_p_338c06f0
    c2b_star "我的天呐蓝雪，你以前为什么没说过自己会弹琴？"

    # word: p_11a3c0bc · 差分 （摊手，表情很无辜）
    show c2b_k_shrug as c2b_lx at c2b_tilt(943, 940) with chara_trans
    # word: p_11a3c0bc; node: c2b_p_11a3c0bc
    lx "你们没问。"

    # word: p_3023722a · 差分 （探身指了指星兰面前的吉他谱子）
    show screen c2b_insert("c2b_score", 1284, 590, 0.52)
    show c2b_k_reach as c2b_lx at c2b_shift(1085, 940) with chara_trans
    # word: p_3023722a; node: c2b_p_3023722a
    lx "这里，要再来......"

    # word: p_643a7759 · 差分 （表情很犹豫，手不自觉地缩了回来）
    show c2b_k_pause as c2b_lx at c2b_shift(943, 940) with chara_trans
    # word: p_643a7759; node: c2b_p_643a7759
    lx "......"

    # word: p_51878e27 · 差分 （脸上没有刚才的自信）
    show c2b_k_pause as c2b_lx at c2b_lower(943, 940)
    # word: p_51878e27; node: c2b_p_51878e27
    lx "这边好像还有点问题，我们要不，再来一遍？"

    show c2b_guitar as c2b_xl at c2b_nod(1540, lx_chara_ypos)
    # word: p_0c1aee28; node: c2b_p_0c1aee28
    c2b_star "从前面一点开始，完整地把这一段再过一遍吧，从这边突然开始我可能找不到感觉。"

    # word: p_36681713 · 差分 （如释重负的表情）
    hide screen c2b_insert
    show c2b_k_relief as c2b_lx at c2b_nod(943, 940) with chara_trans
    # word: p_36681713; node: c2b_p_36681713
    lx "嗯，好。"

    # 音频预留：从星兰选的前一段接起，回到间奏。
    show screen c2b_insert("c2b_solo", 928, 638, 0.74)
    # word: p_32a0e030; node: c2b_p_32a0e030
    "重新接起来时，琴声从低处铺开，原本空掉的间奏像忽然有了主心骨。"
    # word: p_22060ab7; node: c2b_p_22060ab7
    "我低下头，和渡鸥学姐的私聊里，还存着那条待发送的，变更节目的消息"

    # word: p_6f6f05f5 · 镜头 （切换到消息界面，给一个待发送对话框里“因为特殊原因，可能要更改节目”的消息被删掉的特写）
    hide screen c2b_insert
    show screen c2b_context("duou", "因为特殊原因，可能要更改节目", erase_only=True) with chara_trans
    # word: p_7ced48b7; node: c2b_p_7ced48b7
    ly "（看来这条消息可以删掉了。）"

    # 团子在画外宣布，留在刚刚删空的输入框。
    # word: p_6d42b197; node: c2b_p_6d42b197
    c2b_leader "不换曲子了。"

    # word: p_6b0a7065 · 镜头 （切换排练室场景）
    hide screen c2b_context
    show c2b_leader_silhouette as c2b_tz at c2b_in(365)
    with dissolve
    # word: p_5472e6a9; node: c2b_p_5472e6a9
    c2b_leader "后面的合练得重新排。蓝雪，你负责键盘，星兰调整吉他，我们今晚把空闲时间发出来。"

    show c2b_k_plain as c2b_lx at c2b_nod(943, 940) with chara_trans
    # word: p_0c3dbea7; node: c2b_p_0c3dbea7
    lx "可以。"

    # TODO 缺松开琴身的手指特写，琴键插镜慢慢退场。
    show screen c2b_insert("c2b_keyboard", 985, 645, 0.69)
    # word: p_71ced5e8; node: c2b_p_71ced5e8
    "她的回答仍然很短，原本紧扣着琴身边缘的手指却松开了。"

    hide screen c2b_insert with dissolve
    # word: p_6d576d9c; node: c2b_p_6d576d9c
    "我把新的分工记下来，又请团子学长确认设备需求。直到这时才发现，自己的手心也出了一层汗。"
    # word: p_716d0689; node: c2b_p_716d0689
    ly "（好紧张，怎么感觉我也像是乐队的一员一样。）"
    return


# 4月9日 · 走廊的界限
label C2b_0409_hall:
    # word: p_3c4dd00a · 镜头 （排练结束后，窗外的天色暗下来）
    hide c2b_tz
    hide c2b_lx
    hide c2b_xl
    scene c2b_late
    show c2a_wait_shade
    show c2b_leader_silhouette as c2b_tz at c2b_at(850)
    with fade

    # word: p_74eaed88 · 音频预留（静音） （切换轻松的日常BGM）
    # word: p_53b0164e; node: c2b_p_53b0164e
    c2b_leader "落鸢同学，今天麻烦你了。第一次对接，就让你碰上这种麻烦。"
    # word: p_76496da2; node: c2b_p_76496da2
    ly "已经说过一次了。"
    # word: p_48fcd7e0; node: c2b_p_48fcd7e0
    c2b_leader "刚才是说耽误时间，现在是正式道歉。"
    # word: p_50208cc3; node: c2b_p_50208cc3
    c2b_leader "要是没有你的坚持，我们说不定就换曲子了。"
    # word: p_7a3f7294; node: c2b_p_7a3f7294
    ly "是蓝雪同学坚持留下来的。"

    show c2b_leader_silhouette as c2b_tz at c2b_shift(787)
    # word: p_2cf8a858; node: c2b_p_2cf8a858
    "学长听到这个名字，停下了手里的动作。"
    # word: p_6dd03df9; node: c2b_p_6dd03df9
    c2b_leader "说起来，我们也是第一次知道她还藏了这一手。"
    # word: p_46af861a; node: c2b_p_46af861a
    c2b_leader "我们以前只知道她吉他弹得不错，没想到电子琴也能弹成这样。"
    # word: p_4cec69c7; node: c2b_p_4cec69c7
    ly "而且看起来，她弹电子琴的水平比吉他还高。那她为什么会选择弹吉他？"

    show c2b_leader_silhouette as c2b_tz at c2b_no(787)
    # word: p_44697b44; node: c2b_p_44697b44
    "学长听到这个问题面露难色，最后只是摇了摇头。"

    # word: p_08749a16 · 差分 （原稿仅有左括号，待确认）
    # TODO 本段黄色备注仅有左括号，按前文“面露难色”暂作避开视线。
    show c2b_leader_silhouette as c2b_tz at c2b_lower(787)
    # word: p_08749a16; node: c2b_p_08749a16
    c2b_leader "她自己选的......你想知道的话，得问她本人。"

    # word: p_30d7b7ac · 音频预留（静音） （日常BGM淡出）

    # word: p_7637b173 · 差分 （不耐烦的表情，脸色阴沉）
    hide c2b_tz
    show c2b_h_dark as c2b_lx at c2b_cold(1290)
    with chara_trans
    # word: p_7637b173; node: c2b_p_7637b173
    lx "......啧"

    show c2b_beam at c2b_light
    # word: p_2096683b; node: c2b_p_2096683b
    "我望向门口。蓝雪已经把吉他装好，正低头查看手机消息。"

    hide c2b_beam
    show c2b_h_dark as c2b_lx at c2b_out(1)
    # word: p_4cdc0d09; node: c2b_p_4cdc0d09
    "我想了想，却还是跟了上去。"

    # word: p_30d4ef89 · 镜头 （切换排练室外的走廊背景）
    hide c2b_lx
    hide c2a_wait_shade
    scene c2b_hall
    show c2b_back as c2b_lx at c2b_at(1330, 760, 0.84)
    with dissolve

    # word: p_377e9958 · 音频预留（静音） （走廊里有人说话，落鸢的脚步声追上来）
    # word: p_6198716d; node: c2b_p_6198716d
    ly "蓝雪同学，等一下。"

    # word: p_603dc53e · 差分 （停下，转过半边身子，脸色依旧阴沉，摆出一个礼貌的微笑）
    show c2b_h_polite as c2b_lx at c2b_cold(1250) with chara_trans
    # word: p_603dc53e; node: c2b_p_603dc53e
    lx "怎么了？"
    # word: p_291b5785; node: c2b_p_291b5785
    ly "刚才你弹得很好。"

    # word: p_0a13efa6 · 差分 （很轻地点了一下头，转身准备继续往前走）
    show c2b_h_polite as c2b_lx at c2b_nod(1250, lx_chara_ypos)
    # word: p_0a13efa6; node: c2b_p_0a13efa6
    lx "嗯。"

    show c2b_hall behind c2b_lx at c2b_hall_pan
    show c2b_h_plain as c2b_lx at c2b_walk(1185)
    # word: p_25e6316f; node: c2b_p_25e6316f
    "对话好像到这里就应该结束，但我脑海里还留着那段琴声，脚步也没有停下。"
    # word: p_2ba231f8; node: c2b_p_2ba231f8
    ly "琴......你以前学过很久吗？"

    # word: p_7a6f22c7 · 差分 （眼神闪躲，“几年”之前停顿了一下）
    show c2b_h_dodge as c2b_lx at c2b_walk(1185) with chara_trans
    # word: p_7a6f22c7; node: c2b_p_7a6f22c7
    lx "弹过......几年。"
    # word: p_3af88764; node: c2b_p_3af88764
    ly "感觉比吉他还熟练。那为什么入队的时候没有选键盘？"

    # word: p_2e99428c · 差分 （很自然地回答）
    show c2b_h_plain as c2b_lx at c2b_walk(1185) with chara_trans
    # word: p_2e99428c; node: c2b_p_2e99428c
    lx "想弹吉他。"
    # word: p_2834d870; node: c2b_p_2834d870
    "她的语气很平，没有不耐烦，于是我理所当然把那个简短的回答，当成了还可以继续问的许可。"
    # word: p_7e881f90; node: c2b_p_7e881f90
    ly "是因为之前弹琴的时候，有过不太开心的事情吗？"

    # word: p_6ba5b54b · 音频预留（静音） （蓝雪的脚步声先停，落鸢多走了一步才停下来）
    show c2b_back as c2b_lx at c2b_at(1185, lx_chara_ypos)
    pause 0.24
    show c2b_hall behind c2b_lx at truecenter
    with chara_trans

    # word: p_5e6214e8 · 差分 （转过身来，稍微眯起眼睛，语气有些警觉）
    show c2b_h_alert as c2b_lx at c2b_at(1000, lx_chara_ypos) with dissolve
    # word: p_5e6214e8; node: c2b_p_5e6214e8
    lx "这个也是组织部要确认的？"
    # word: p_1e92179c; node: c2b_p_1e92179c
    ly "不是。我只是听你刚才说，不想让别人替你决定......"

    # word: p_2c41a852 · 差分 （收敛笑容，神色冷淡）
    show c2b_h_plain as c2b_lx at c2b_at(1000, lx_chara_ypos) with chara_trans
    # word: p_2c41a852; node: c2b_p_2c41a852
    lx "这句话有什么问题？"

    # word: p_1b7de6b4 · 音频预留（静音） （身后有人笑着喊朋友的名字，脚步声从两人身边经过，慢慢远去）
    show c2a_senior_placeholder as c2b_passer at c2b_cross
    # word: p_0885b5ad; node: c2b_p_0885b5ad
    "走廊里的人来来往往，身后有人笑着喊朋友的名字。我忽然不知道自己的手应该放在哪里。"

    hide c2b_passer
    # 话说到后半句时转身；快进时在下一句开头保证已换背影。
    show c2b_h_plain as c2b_lx at c2b_turn
    show c2b_back as c2b_turned_lx at c2b_turned
    # word: p_65a41f0e; node: c2b_p_65a41f0e
    ly "因为听起来不像临时想到的，你看，你反应也很大。以前也发生过类似的事吗......"

    # word: p_14b19224 · 差分 （落鸢的话还没说完，蓝雪就已经转过身去。）
    hide c2b_turned_lx
    show c2b_back as c2b_lx at c2b_at(1050, lx_chara_ypos) with chara_trans

    # word: p_56c3de2e · 差分 （神色冰冷，已经有些生气）
    # TODO 背对落鸢时只露冷淡侧脸，暂用侧暗光和背影。
    show c2b_h_icy as c2b_lx at c2b_cold(1050) with chara_trans
    # word: p_56c3de2e; node: c2b_p_56c3de2e
    lx "这和你没有关系。"

    # word: p_2242f03d · 差分 （头也不回地离开）
    show c2b_back as c2b_lx at c2b_into_distance with chara_trans
    # word: p_2242f03d; node: c2b_p_2242f03d
    lx "好奇也需要边界，落鸢同学。"

    hide c2b_lx
    # word: p_6cadb884; node: c2b_p_6cadb884
    "她的语气依旧平淡，拒绝却比任何一次都要明确。我张了张嘴，刚才那点想把话说下去的勇气，突然退得干干净净。"

    # word: p_11f43b51 · 差分 （男人叹气声）
    # 音频预留：落鸢叹气。保留省略号，不加配音。
    # word: p_11f43b51; node: c2b_p_11f43b51
    ly "......"

    # word: p_09d2d644 · 音频预留（静音） （接一个人急速走远的脚步声）

    pause 0.42
    # word: p_412ff867; node: c2b_p_412ff867
    "蓝雪把琴包往肩上提了提，转身走了。我站在原地，没有再追。"
    return


# 4月9日 · 蓝雪视角
label C2b_0409_lanxue:
    # word: p_203688d7 · 镜头 （视角切换：蓝雪）
    $ renpy.dynamic(contact_phone_available=False)

    # word: p_5e53fd73 · 镜头 （同一条走廊，切换到靠近楼梯转角的位置）
    scene c2b_corner with Dissolve(0.65)
    show screen c2a_caption("4月9日 · 蓝雪")

    # word: p_3e114fd9 · 音频预留（静音） （接上刚才的脚步声）

    # 锁屏只闪光，不打开蓝雪的私聊，不显示联系人和消息正文。
    show c2b_beam at c2b_light
    # word: p_6a563e2c; node: c2b_p_6a563e2c
    "来消息了，是那个女人。"

    hide c2b_beam
    # word: p_508c0f1f; node: c2b_p_508c0f1f
    "我没有点开手机，直接把它放进外套口袋。"

    # word: p_35ca2f43 · 差分 （垂眼，很是自责）
    show c2b_h_blame as c2b_lx at c2b_in(912, 1, lx_chara_ypos)
    # word: p_35ca2f43; node: c2b_p_35ca2f43
    lx "学姐，好像被我刚刚的话伤的很深......"
    # word: p_31395ae2; node: c2b_p_31395ae2
    "说真的，我宁愿她狠狠骂我一顿，也不想看她那副无力的样子。"

    # word: p_00a9916a · 差分 （表情有些痛苦）
    show c2b_h_pain as c2b_lx at c2b_lower(912, lx_chara_ypos) with chara_trans
    # word: p_00a9916a; node: c2b_p_00a9916a
    lx "可是......"
    # word: p_7e895957; node: c2b_p_7e895957
    "如果连自己喜欢的事情，都不能算作正事的话,那究竟什么才算呢？"

    # word: p_4281c8a3 · 差分 （无奈的表情，长叹一口气）
    show c2b_h_sigh as c2b_lx at c2b_no(912, lx_chara_ypos) with chara_trans
    # word: p_4281c8a3; node: c2b_p_4281c8a3
    lx "......算了。"
    # word: p_6db43375; node: c2b_p_6db43375
    "我果然还是不太擅长这种事情。"
    # word: p_12858de6; node: c2b_p_12858de6
    "......"

    # word: p_5144bf45 · 镜头 （切换场景，镜头停在楼梯转角。身后的走廊空着，画面里只露出琴包的一角）
    hide c2b_lx
    hide screen c2a_caption
    # TODO 楼梯转角、琴包原画缺失，留空走廊与右下角背带轮廓。
    scene c2b_corner at c2b_reverse
    show screen c2b_case_edge()
    with dissolve
    # word: p_7833a654; node: c2b_p_7833a654
    "落鸢没有追上来。"
    # word: p_4bd4842a; node: c2b_p_4bd4842a
    "为什么想弹吉他，为什么不愿意先坐在琴前，根本没那么容易讲清楚。更不想在走廊里，被一个还不熟的人问出来。"

    hide screen c2b_case_edge
    show c2b_back as c2b_lx at c2b_at(1256, lx_chara_ypos) with dissolve
    # word: p_2b6b8e75; node: c2b_p_2b6b8e75
    "我走到楼梯转角，停了一下，重新扶好琴包。"

    # word: p_215d4db3 · 音频预留（静音） （琴包背带重新搭上肩，脚步声接着往楼下去）

    # word: p_307e5fad · 差分 （勉强挤出一个淡淡的笑容）
    show c2b_h_soft as c2b_lx at c2b_nod(1256, lx_chara_ypos) with chara_trans
    # word: p_307e5fad; node: c2b_p_307e5fad
    lx "今天至少保住了这首曲子，其余的，等以后再说。"
    hide c2b_lx with dissolve
    return


# 4月9日 · 落鸢的宿舍夜谈
label C2b_0409_night:
    # word: p_2e2e2000 · 镜头 （视角切换：风落鸢）
    # 上一 label 返回时，renpy.dynamic 已恢复落鸢的手机权限。

    # word: p_3294b523 · 镜头 （当天晚上，切换宿舍背景）
    $ c2b_prepare_contacts(after_class=True)
    scene c2b_night with fade
    show screen c2a_caption("4月9日 · 风落鸢")

    # word: p_5235ce75 · 音频预留（静音） （电脑键盘声）

    # 定稿只描述汇报内容，没有给逐字消息，用工作条目示意，不虚构私聊。
    show screen c2b_report()
    # word: p_7e4eafa4; node: c2b_p_7e4eafa4
    "我把今天的对接结果发给渡鸥学姐。成员变化、设备需求、下一次合练时间，写完之后，又从头检查了一遍。"
    # word: p_76c2b09a; node: c2b_p_76c2b09a
    "蓝雪的事情，没有写进去。那是我自己的冒昧，不能塞进工作汇报里，让别人替我把她的答案问出来。"

    # word: p_55774eb1 · 音频预留（静音） （切换宁静、舒缓的夜晚BGM）

    hide screen c2b_report
    hide screen c2a_caption
    with dissolve
    # word: p_2906c9c0; node: c2b_p_2906c9c0
    "消息发完，我靠在椅背上，看了很久天花板。"

    # word: p_34454b91 · 音频预留（静音） （手机消息提示音）

    # word: p_69025734 · 镜头 （切换消息界面）
    show screen c2b_context("wenzhu")
    # word: p_35ba5d56; node: c2b_p_35ba5d56
    "手机又响了一下。这回是文竹。"
    hide screen c2b_context

    call phonemsg_c2b_0409_sunset from c2b_after_0409_sunset    # 打样与晚霞

    # word: p_5bbaadce · 镜头 （点开晚霞照片，铺满画面）
    # TODO 真实晚霞照片待补。点开后铺满，收起小号后仍然是这张图。
    show c2b_sunset at truecenter, c2b_mural
    with dissolve
    pause 0.85

    # word: p_0a801d46 · 音频预留（静音） （小号的提示音响起，和刚刚大号的区分开）
    # word: p_233d893d; node: c2b_p_233d893d
    ly "谁给我小号发消息了？"

    # word: p_435924e1 · 镜头 （切换消息界面，小号，落鸢这边的昵称显示为“网友A”）
    # 以网友A发言，只将本人的小号聊天存入 hinata_alt。

    # word: p_6cac98d4 · 音频预留（静音） （换一首轻松活泼的聊天BGM）

    call phonemsg_c2b_0409_alt from c2b_after_0409_alt    # 小号 · 二模结束

    $ renpy.dynamic(c2b_main_phone=contact_phone_available, contact_phone_available=False)
    show screen c2b_context("hinata_alt")
    # word: p_435e43c3; node: c2b_p_435e43c3
    "我把今天排练的事大致讲了一遍。说到蓝雪的时候，只说是个平时不怎么说话的女同学。"
    # word: p_49109e95; node: c2b_p_49109e95
    "至于走廊上那几句......我只说自己多问了人家两句，碰了一鼻子灰。"
    hide screen c2b_context
    $ contact_phone_available = c2b_main_phone

    call phonemsg_c2b_0409_night from c2b_after_0409_night    # 小号 · 道晚安

    # word: p_4eed066e · 音频预留（静音） （BGM淡出）

    # word: p_6f7a1f2c · 镜头 （小号的聊天框收起，屏幕上又露出刚才那张照片。画面停一会儿，慢慢暗下去）
    $ renpy.dynamic(quick_menu=False)
    window hide
    pause 1.8
    hide c2b_sunset
    scene black with Dissolve(1.5)
    window auto
    return
