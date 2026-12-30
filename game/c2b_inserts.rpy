# C2-2 的镜头插图与手机特写。正式 CG 到位后可直接替换对应 image，保留时间轴。
# TODO 缺失 · 临时替代：以下均为 Ren'Py 内绘制的构图示意，不依赖外部文件。
init python:
    import math as c2b_math

    class C2bSketch(renpy.Displayable):
        def __init__(self, motif, width, height, **kwargs):
            super().__init__(**kwargs)
            self.motif = motif
            self.w, self.h = width, height

        def render(self, width, height, st, at):
            rv = renpy.Render(self.w, self.h)
            c = rv.canvas()
            ink, paper = (37, 62, 81), (255, 249, 229)
            green, red = (57, 151, 136), (219, 74, 58)
            sun, orange = (255, 204, 78), (247, 129, 55)
            skin, shadow = (255, 221, 194), (202, 135, 114)
            rect, line, dot, poly = c.rect, c.line, c.circle, c.polygon
            kind = self.motif

            def flower(x, y, r, tone, outline=False):
                for k in range(6):
                    a = k * c2b_math.pi / 3.0
                    pos = (x + int(r * c2b_math.cos(a)), y + int(r * c2b_math.sin(a)))
                    dot(ink if outline else tone, pos, r, 2 if outline else 0)
                dot(sun, (x, y), r)

            if kind in ("draft", "line", "base", "first", "marked", "final"):
                draft = kind in ("draft", "line")
                rect(paper if draft else (255, 225, 156), (0, 0, 550, 700))
                if not draft:
                    for i in range(12):
                        a = i * c2b_math.pi / 6.0
                        poly((255, 241, 189), [(275, 270), (275 + int(460*c2b_math.cos(a)), 270 + int(460*c2b_math.sin(a))), (275 + int(460*c2b_math.cos(a+.19)), 270 + int(460*c2b_math.sin(a+.19)))])
                for i in range(26):
                    x, y = 13+(i*91)%540, 311+(i*67)%276
                    flower(x, y, 13+(i*13)%27, (orange,red,sun)[i%3], draft)
                # 画框、风小芩的剪影，以及从左下角裂缝拐向上的花。
                rect(ink,(103,109,345,359),10)
                dot(ink,(277,217),76)
                dot(paper if draft else skin,(276,225),58)
                poly(ink, [(214,206),(273,146),(344,198),(325,229),(288,195),(268,220),(263,197)])
                dot(ink,(254,234),4); dot(ink,(297,234),4)
                poly(ink,[(248,277),(307,277),(414,428),(285,413),(172,452)])
                poly(paper if draft else green,[(252,282),(303,282),(402,420),(283,407),(182,442)])
                line(ink,(251,293),(107,323),28); line(ink,(299,293),(442,224),28)
                line(paper if draft else skin,(251,293),(107,323),19)
                line(paper if draft else skin,(299,293),(442,224),19)
                dot(ink,(449,220),23); dot(paper if draft else skin,(449,220),19)
                for i in range(4):
                    line(ink,(451,211+i*6),(472+i%2*5,199+i*8),5)
                rect(paper,(94,418,28,15));line(ink,(108,469),(116,427),4)
                line(green,(139,494),(86,420),5);line(green,(86,420),(59,417),5);line(green,(59,417),(59,365),5)
                flower(59,351,13,orange,draft)
                for i,tone in enumerate((red,orange,sun)): dot(tone,(46,47+i*33),12)
                rect(paper,(0,554,550,146))
                if kind in ('first','marked','final'):
                    final = kind == 'final'
                    for j in range(4):
                        rect(ink,(195,639+j*(11 if final else 7),125+j*5,3))
                    if kind=='marked':
                        dot(red,(259,648),48,4);dot(red,(430,644),50,4)
            elif kind=='sunset':
                # TODO 文竹拍的晚霞，手机缩略图、点开和收黑用同一幅。
                for y in range(1080):
                    t = min(1.0,y/790.)
                    rgb = tuple(int(a+(b-a)*t) for a,b in zip((56,67,130),(255,160,98)))
                    line(rgb,(0,y),(1920,y),2)
                dot((255,224,158),(1210,605),124)
                for i in range(11):
                    x=(i*431)%1980-130; y=205+(i*77)%456
                    poly((241,153,135),[(x-260,y+3),(x+90,y-12),(x+155,y-32),(x+198,y-8),(x+442,y+3)])
                    line((255,194,128),(x-160,y+4),(x+376,y+4),3)
                for i in range(28):
                    x=i*76-26; h=(i*61)%116
                    rect((92,79,119),(x,827-h,114,380))
                    rect((62,57,89),(x,890-h,92,320))
                    for j in range(i%4): rect((255,194,123),(x+18,920-h+34*j,16,10))
                for x in (65,180,302,1650,1815,1910):
                    line(ink,(x,1010),(x,468),19)
                    for i in range(18):dot(ink,(x-154+(i*97)%310,418+(i*47)%287),58+i*3)
                rect(ink,(0,1003,1920,77));rect(ink,(0,885,1920,19))
                for x in range(20,1920,120):rect(ink,(x,885,10,120))
            elif kind=='score':
                # 空谱纸只画排练用的圈记、划线和翻页痕迹。
                rect(paper,(0,0,680,420))
                for y in (72,163,254,345):
                    for j in range(5):line((105,126,139),(32,y+j*8),(647,y+j*8),1)
                    for j in range(6):line(ink,(34+j*122,y),(34+j*122,y+32),2)
                    for j in range(11):
                        x=58+53*j;dy=(j*11+y)%20
                        line((97,106,128),(x,y+dy),(x+23,y+dy-4),3)
                for x,y in ((133,92),(284,182),(479,271),(561,272)):
                    dot(red,(x,y),38,3);line(red,(x-26,y+45),(x+42,y+41),3)
                line(red,(404,216),(618,216),5)
            elif kind in ('keys','solo','strings'):
                # TODO 手部CG：拨弦时的轻颤与换到电子琴后的稳定落键，保持相同景别。
                rect(ink,(0,0,940,268))
                if kind=='strings':
                    dot((148,62,54),(205,165),183);dot(ink,(224,136),75)
                    rect((134,89,68),(306,60,634,136))
                    for i in range(6):line(paper,(0,76+21*i),(940,76+21*i),2)
                    for x in range(336,930,49):line(shadow,(x,61),(x,194),4)
                else:
                    for i in range(20):
                        rect((254,247,226) if kind!='solo' or i not in (6,13) else sun,(12+i*46,49,43,203))
                        if i<19 and i%7 not in (2,6):rect((21,38,54),(42+i*46,49,28,121))
                    for i in range(9):dot(green if i!=3 else orange,(40+i*21,24),5)
                for x in ((256,) if kind=='strings' else (246,658)):
                    rect(skin,(x-35,0,73,68));dot(skin,(x,79),57)
                    for j in range(5):
                        xx=x+(j-2)*30;yy=132+(2-abs(j-2))*22
                        line(skin,(x+(j-2)*16,90),(xx,yy),20);dot(skin,(xx,yy),10)
            elif kind=='desk':
                rect((225,237,230),(0,0,620,350))
                rect(paper,(36,48,186,260));rect(ink,(48,58,4,240))
                for y in range(86,283,23):line((164,184,186),(62,y),(203,y),2)
                rect(ink,(191,74,303,223));rect(paper,(203,86,279,199))
                flower(340,180,35,orange,True);line(ink,(256,256),(459,104),10)
                rect(green,(520,88,65,208));rect(ink,(516,60,73,45));rect((151,208,194),(527,106,9,182))
            elif kind=='medicine':
                rect((151,164,170),(0,0,382,218));rect(paper,(86,33,199,131));rect(green,(86,39,199,26))
                rect(green,(115,78,30,9));rect(green,(126,68,9,29))
                poly((113,131,142),[(0,148),(382,92),(382,218),(0,218)])
                line((235,236,222),(0,151),(382,95),3)
            elif kind=='brush':
                dot(ink,(74,63),53);dot(paper,(74,67),43)
                dot(ink,(60,61),4);dot(ink,(89,61),4)
                line(red,(69,74),(79,74),4);rect(green,(43,99,63,48))
                line(orange,(65,142),(140,42),12);poly(ink,[(130,50),(150,20),(148,51)])
                dot(skin,(77,116),13);dot(skin,(106,92),13)
            return rv

image c2b_draft = C2bSketch("draft", 550, 700)
image c2b_sunset = C2bSketch("sunset", 1920, 1080)
image c2b_sunset_thumb = Transform("c2b_sunset", xysize=(304, 171))
image c2b_desk = C2bSketch("desk", 620, 350)
image c2b_medicine = C2bSketch("medicine", 382, 218)
image c2b_score = C2bSketch("score", 680, 420)
image c2b_strings = C2bSketch("strings", 940, 268)
image c2b_keyboard = C2bSketch("keys", 940, 268)
image c2b_solo = C2bSketch("solo", 940, 268)
image c2b_brush = C2bSketch("brush", 162, 154)
image c2b_cheer = Composite((162, 194), (0, 40), "c2b_brush", (43, 0), Text("加油", style="contact_title", color="#aa532a"))
image c2b_pleased = Text("(￣▽￣)", style="contact_text", size=22)
image c2b_tease = Text("(¬‿¬)", style="contact_text", size=22)
image c2b_pout = Text("(＞﹏＜)", style="contact_text", size=22)
# TODO 缺失 · 临时替代：风小芩海报各阶段共用画框与小花。日期、场地尚无定稿，不编造具体信息。
init python:
    def c2b_poster_phase(phase):
        parts = [(0, 0), C2bSketch(phase, 550, 700)]
        if phase != "base":
            parts.extend([(170, 27), Text("萌歌会", style="contact_title", size=52)])
        if phase == "line":
            parts.extend([(399, 210), Text("活动日期", style="contact_title", size=29, color="#b44230")])
        elif phase in ("first", "marked", "final"):
            approved = phase == "final"
            parts.extend([(187, 563), Text("青枫动漫社", style="contact_title", size=32),
                          (184, 607), Text("活动日期", style="contact_text", size=21 if approved else 16),
                          (382, 605 if approved else 627), Text("新入口  →" if approved else "入口  ←", style="contact_text", size=21 if approved else 17)])
        return Composite((550, 700), *parts)

image c2b_line_sheet = c2b_poster_phase("line")
image c2b_base_sheet = c2b_poster_phase("base")
image c2b_first = c2b_poster_phase("first")
image c2b_marked = c2b_poster_phase("marked")
image c2b_final = c2b_poster_phase("final")
image c2b_line_thumb = Transform("c2b_line_sheet", xysize=(176, 224))
image c2b_base_thumb = Transform("c2b_base_sheet", xysize=(176, 224))
image c2b_first_thumb = Transform("c2b_first", xysize=(176, 224))
image c2b_marked_thumb = Transform("c2b_marked", xysize=(176, 224))
image c2b_final_thumb = Transform("c2b_final", xysize=(176, 224))

transform c2b_insert_in(delay=0.0, dx=0):
    alpha 0.0 xoffset dx yoffset 20
    pause delay
    easeout 0.38 alpha 1.0 xoffset 0 yoffset 0

transform c2b_flip_up:
    yoffset 230
    ease 0.76 yoffset 0

transform c2b_close_hand:
    xoffset 0
    linear 0.09 xoffset -3
    linear 0.08 xoffset 3
    linear 0.1 xoffset 0
    repeat 4

transform c2b_review_zoom:
    zoom 0.96
    ease 0.55 zoom 0.45
    pause 0.55
    ease 0.48 zoom 1.0

transform c2b_mural:
    zoom 0.94 alpha 0.1
    ease 0.6 zoom 1.0 alpha 1.0

# 立绘上方的插镜不接收点击，保留画面下方 ADV 对话区。
screen c2b_insert(subject, cx=640, cy=385, scale=1.0, effect="in", dx=0):
    zorder 17
    frame:
        pos (cx, cy)
        anchor (0.5, 0.5)
        padding (10, 10)
        background contact_panel("#fffcf5")
        if effect == "tremble":
            at c2b_close_hand
        elif effect == "review":
            at c2b_review_zoom
        else:
            at c2b_insert_in(0.0, dx)
        add Transform(subject, zoom=scale)

screen c2b_schedule():
    zorder 15
    frame:
        at contact_appear
        pos (870, 134)
        xysize (845, 540)
        padding (38, 30)
        background contact_panel("#f8fcfb")
        vbox:
            spacing 12
            text "本学期课表" style "contact_title"
            hbox:
                spacing 10
                for d, day in enumerate(("一", "二", "三", "四", "五")):
                    vbox:
                        spacing 8
                        text ("周" + day) style "contact_hint" xalign 0.5
                        for slot in range(5):
                            $ sports = (d, slot) == (2, 3)
                            frame:
                                at c2b_insert_in(0.022 * (slot*5+d))
                                padding (0, 0)
                                xysize (142, 68)
                                background contact_panel("#ffd280" if sports else ("#e0f1ec", "#dde6f1", "#e9e4f6")[(slot+d)%3])
                                if sports:
                                    text "体育课" style "contact_text" align (0.5, 0.5)
                                else:
                                    vbox:
                                        align (0.5, 0.5)
                                        spacing 8
                                        add Solid("#66819455") xysize (92, 7)
                                        add Solid("#66819435") xysize (61, 6)

# 旧网站的私信是回忆。只呈现已知署名和插画卡，不向手机或历史添加不存在的私信。
screen c2b_old_mail():
    zorder 19
    add Solid("#071a32a6")
    frame:
        at contact_appear
        align (0.5, 0.45)
        xysize (1080, 780)
        padding (42, 32)
        background contact_panel("#fff9ef")
        text "私信    /    竹间风" style "contact_title"
        add Solid("#e9d8b9") ypos 70 xysize (990, 2)
        viewport:
            ypos 98
            xysize (985, 600)
            vbox:
                at c2b_flip_up
                spacing 18
                for j in range(3):
                    add Solid("#e5decb") xysize (250+j*100, 18) xalign (1.0 if j == 1 else 0.0)
                frame:
                    xsize 620
                    padding (26, 20)
                    background contact_panel("#e6f0ec")
                    vbox:
                        spacing 12
                        # TODO 旧 To 签缺失，用现有校园景和署名卡暂代，不提前展示海报。
                        add Transform("block", xysize=(568, 318))
                        text "To 签" style "contact_text"
                        text "竹间风" style "contact_title" xalign 1.0

screen c2b_request(members=False):
    zorder -1
    if members:
        # 既定操作。可点文竹头像，也可等待自动打开，快进时不阻断剧情。
        timer 1.35 action Return()
        key "K_SPACE" action Return()
    add Solid("#09233580")
    frame:
        at contact_appear
        pos (960, 370)
        anchor (0.5, 0.5)
        xysize (698, 460)
        padding (38, 30)
        background contact_panel("#f9fcfc")
        vbox:
            xsize 622
            spacing 16
            text ("青枫动漫社  /  群成员" if members else "好友申请") style "contact_title"
            add Solid("#dce9eb") xysize (620, 2)
            if members:
                for name in ("一二里", "文竹", "邦邦"):
                    frame:
                        xysize (615, 84)
                        padding (12, 8)
                        background (contact_panel("#ceeee5") if name == "文竹" else None)
                        hbox:
                            spacing 22
                            if name == "文竹":
                                button:
                                    id "c2b_member_wenzhu"
                                    style "contact_button"
                                    xysize (64, 64)
                                    action Return()
                                    use contact_avatar(name, 64)
                            else:
                                use contact_avatar(name, 64)
                            text name style "contact_text" yalign 0.5
                            if name == "文竹":
                                text "临时会话   ›" style "contact_hint" yalign 0.5
            else:
                hbox:
                    spacing 28
                    use contact_avatar("文竹", 92)
                    vbox:
                        spacing 12
                        text "文竹" style "contact_title"
                        text "验证消息：文竹" style "contact_hint"
                null height 38
                frame:
                    xalign 0.5
                    padding (76, 14)
                    background contact_panel("#277e79")
                    text "通过" style "contact_text" color "#ffffff"

# 旁白插入时冻结消息区，避免 ADV 被 NVL 遮住。只读、不可发送；仍用通讯录的头像和气泡。
screen c2b_context(key, draft=None, erase_only=False):
    zorder -1
    $ lines = contact_history.get(key, [])
    $ title = contact_registry[key]["name"]
    add Solid("#09233599")
    frame:
        xalign 0.5
        ypos 46
        xysize (1200, 670)
        padding (0, 0)
        background contact_panel("#f9fcfc")
        text title style "contact_title" xalign 0.5 ypos 12
        text contact_short_status(contact_subtitle(key), 38) style "contact_hint" xalign 0.5 ypos 58 substitute False
        add Solid("#dce9eb") pos (30, 98) xysize (1140, 2)
        viewport:
            pos (32, 110)
            xysize (1134, 431 if draft else 535)
            yinitial 1.0
            vbox:
                xsize 1110
                spacing 18
                for i, (speaker, content) in enumerate(lines[-5:]):
                    if speaker is None:
                        text content style "contact_hint" xalign 0.5 substitute False
                    else:
                        use contact_bubble(i, speaker, content, compact=True)
        if draft:
            use c2b_erasing(draft, erase_only)

screen c2b_erasing(draft, erase_only):
    default tick = 0
    $ n = len(draft)
    $ typing = 0 if erase_only else n * 2
    $ hold = typing + 8
    $ visible = tick // 2 if tick < typing else max(0, n - max(0, tick - hold))
    if tick < hold + n:
        timer 0.085 repeat True action SetLocalVariable("tick", tick + 1)
    frame:
        pos (42, 562)
        xysize (1116, 78)
        padding (22, 18)
        background contact_panel("#e5f0ee")
        text (draft[:visible]+"│") style "contact_text" substitute False

screen c2b_album():
    zorder 8
    # TODO 食堂新菜、玉兰和教室采光原照缺失。照片从聊天框四角依次铺进来。
    for i, (subject,x,y,angle) in enumerate((("c2b_line_sheet", 306, 232, -7), ("c2b_base_sheet", 1590, 250, 6), ("c2a_canteen_queue", 389, 540, 5), ("block", 1490, 539, -7), ("room3", 890, 293, 3))):
        fixed:
            pos (x, y)
            anchor (0.5, 0.5)
            xysize (400, 265)
            at c2b_insert_in(i * 0.24)
            add Transform(Composite((400, 265), (0, 0), Solid("#fff9e9"), (10, 10), Transform(subject, xysize=(380, 234), fit="cover")), rotate=angle) align (0.5, 0.5)

screen c2b_approval():
    zorder -1
    default passed = False
    timer 1.1 action SetScreenVariable("passed", True)
    add Solid("#09233580")
    frame:
        at contact_appear
        pos (960, 383)
        anchor (0.5, 0.5)
        padding (36, 30)
        background contact_panel("#f9fcfc")
        hbox:
            spacing 54
            add Transform("c2b_final", zoom=0.84)
            vbox:
                yalign 0.4
                spacing 33
                text "萌歌会  /  海报初审" style "contact_title"
                for caption in ("主海报", "活动日期", "入口信息"):
                    add Solid("#d1e5e4") xysize (432, 2)
                    text caption style "contact_text"
                frame:
                    padding (38, 13)
                    background contact_panel("#d1f0df" if passed else "#ffe8c3")
                    text ("通过" if passed else "待审核") style "contact_title" color ("#216c52" if passed else "#a55d2f")

transform c2b_reverse:
    align (0.5, 0.5) xzoom -1.0

transform c2b_cross:
    c2b_at(-400, 1010, 1.12)
    alpha 0.53
    linear 1.25 xpos 2350

transform c2b_turn:
    c2b_at(1000, lx_chara_ypos)
    pause 1.35
    ease 0.24 xoffset 50 xzoom 0.2 alpha 0.0

transform c2b_turned:
    c2b_at(1050, lx_chara_ypos)
    xzoom 0.2 alpha 0.0
    pause 1.48
    ease 0.25 xzoom 1.0 alpha 1.0

screen c2b_case_edge():
    zorder -1
    add Transform(Solid("#20293b", xysize=(275, 665)), rotate=24) pos (1570, 528)
    add Transform(Solid("#525865", xysize=(23, 616)), rotate=24) pos (1640, 541)

screen c2b_report():
    zorder 14
    frame:
        at contact_appear
        pos (960, 390)
        anchor (0.5, 0.5)
        padding (44, 38)
        background contact_panel("#f9fcfc")
        vbox:
            spacing 22
            text "live boom    /    排练记录" style "contact_title"
            for i, field in enumerate(("成员变化", "设备需求", "下一次合练时间")):
                hbox:
                    at c2b_insert_in(i*0.35)
                    spacing 28
                    text field style "contact_text" xsize 246
                    add Solid("#c5dfd8") xysize (305, 8) yalign 0.5
