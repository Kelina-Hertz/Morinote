# C2-3 插镜。所有示意图在 gui/c2c 或现成场景里，不需要额外的解码器和音频。
# 1920×1080：照常保留 ADV 的底部 330 像素。动画状态限于当前 screen。
image c2c_salute = Text("敬礼！", style="contact_text", size=21, color="#277e79")
image c2c_invite = Composite((338, 99),
    (0, 0), Solid("#f6fbfa"),
    (15, 17), Transform("gui/contacts/phone.svg", xysize=(60, 60)),
    (89, 11), Text("青枫动漫社", style="contact_title", size=26),
    (90, 53), Text("邀请你加入群聊", style="contact_hint", size=20))

screen c2c_sign(shadow=False):
    zorder -1
    if shadow:
        add Transform(Solid("#2a384c66", xysize=(510, 218)), rotate=-14) pos (1550, -82) at c2c_sway
    else:
        fixed:
            pos (1406, 184)
            xysize (420, 618)
            at c2c_sway
            add Solid("#aa815d") pos (199, 117) xysize (21, 488)
            frame:
                xysize (420, 145)
                padding (10, 10)
                background contact_panel("#287973")
                frame:
                    xfill True
                    yfill True
                    background contact_panel("#fff9eb")
                    text "附中三班" style "contact_title" size 52 kerning 7 align (0.5, 0.5)


# 早晚同一份名单；夜间流程表盖住一角，勾的位置不变。
screen c2c_roster(night=False):
    zorder 18
    fixed:
        at c2c_fall(0, 105)
        pos (292 if night else 176, 115)
        xysize (545, 566)
        if night:
            frame:
                at Transform(rotate=-6)
                pos (262, -15)
                xysize (536, 595)
                padding (41, 34)
                background Solid("#d6dfeb")
                vbox:
                    spacing 30
                    text "研学活动流程表" style "contact_title"
                    for site in ("南大门", "校史馆", "主图书馆", "食堂", "社团活动区"):
                        text site style "contact_text" xoffset 241
            add Solid("#c7d7ff32") pos (-36, -45) xysize (890, 667)
        frame:
            xysize (535, 564)
            background Solid("#f1f4ff" if night else "#fffaf0")
            padding (37, 31)
            vbox:
                spacing 18
                text "附中三班  /  参观名单" style "contact_title"
                for row in range(6):
                    fixed:
                        xysize (460, 53)
                        add Solid("#adbdc5") xysize (458, 1)
                        text ("%02d" % (row + 1)) style "contact_hint" ypos 13
                        if row == 2:
                            text "楚婕" style "contact_title" pos (89, 3)
                            add "c2c_check" at c2c_fall(0.0 if night else 0.53) xysize (56, 42) pos (335, 5)
                        else:
                            add Solid("#bfd0d6") pos (91, 23) xysize (92 + (row%3)*14, 7)

# 上节只描述了发给渡鸥的工作汇报，未给逐字文本。用相同三项示意，不写进聊天。
screen c2c_friends():
    zorder -1
    add Solid("#10203480")
    frame:
        at contact_appear
        pos (960, 380) anchor (0.5, 0.5)
        xysize (840, 562)
        padding (44, 32)
        background contact_panel("#f9fcfc")
        vbox:
            spacing 21
            text "通讯录" style "contact_title"
            viewport:
                xysize (737, 415)
                vbox:
                    at c2c_list_scroll
                    spacing 4
                    for name in ("日向hinata", "汐泉", "文竹", "北谣", "渡鸥"):
                        frame:
                            xysize (730, 105)
                            padding (16, 12)
                            background (contact_panel("#ccefe4") if name == "渡鸥" else None)
                            hbox:
                                spacing 28
                                use contact_avatar(name, 78)
                                text name style "contact_title" yalign 0.5


screen c2c_draw():
    zorder 12
    use c2b_context("c2c_class")
    frame:
        pos (960, 506) anchor (0.5, 0.5)
        padding (46, 30)
        background contact_panel("#e3f2ef")
        hbox:
            spacing 36
            for i, name in enumerate(("××", "××", "风落鸢")):
                frame:
                    at c2c_fall((0.04, 0.25, 0.87)[i])
                    background contact_panel("#ffe09c" if i == 2 else "#f7fcfa")
                    xysize (186, 86)
                    text name style "contact_title" align (0.5, 0.5)

# 两个账号分别取自己的头像。这里不把楚婕映射为小野寺，也不揭晓真实关系。
screen c2c_card(send=True):
    frame:
        at c2c_fall(0, 80)
        pos (1208 if not send else 942, 142)
        xysize (512, 542)
        background contact_panel("#fdfaf6")
        padding (30, 30)
        vbox:
            xsize 452
            spacing 22
            fixed:
                xysize (148, 148)
                xalign 0.5
                use contact_avatar("小楚不想上学", 148)
            text "小楚不想上学" style "contact_title" xalign 0.5
            add Solid("#dae6e7") xysize (452, 2)
            hbox:
                spacing 16
                text "备注" style "contact_hint" yalign 0.5
                text "楚婕" style "contact_text" at c2c_fall(0.46 if send else 0)
            if send:
                add "c2c_invite" at c2c_fall(1.04) xalign 0.5
            else:
                text contact_signature("楚婕") style "contact_hint"

screen c2c_phone_card():
    zorder 17
    use c2c_card()

screen c2c_desktop(compare=False):
    zorder 9
    frame:
        pos (211, 152)
        at contact_appear
        xysize (923, 510)
        padding (20, 19)
        background contact_panel("#202e42")
        frame:
            xfill True
            yfill True
            padding (33, 32)
            background contact_panel("#f5faf9")
            fixed:
                xysize (136, 136)
                if compare:
                    at c2c_fade_avatar
                use contact_avatar("小野寺日向", 136)
            text "小野寺日向" style "contact_title" pos (172, 18)
            text "网友A" style "contact_hint" pos (174, 79)
            vbox:
                ypos 149
                xsize 795
                spacing 13
                for i, (speaker, body) in enumerate(contact_history.get("hinata_alt", [])[-2:]):
                    if speaker:
                        use contact_bubble(i, speaker, body, compact=True)
    if compare:
        use c2c_card(send=False)


screen c2c_pc_wait(typing=False):
    zorder -1
    use c2b_context("hinata_alt")
    if typing:
        default phase = 0
        if phase < 3:
            timer 0.52 repeat True action SetScreenVariable("phase", phase + 1)
        frame:
            pos (960, 118)
            anchor (0.5, 0.5)
            padding (65, 5)
            background Solid("#f9fcfc")
            text ("对方正在输入......" if phase != 2 else "小野寺日向") style "contact_hint"

# 屏幕局部动画。首个问题未发出，不调用 contact_archive。
screen c2c_rewrite(question):
    zorder 7
    default frame_no = 0
    $ draft = "你今天去的学校是"
    $ count = len(draft)
    $ typed = frame_no if frame_no <= count else max(0, count - max(0, frame_no - count - 5))
    $ second = max(0, frame_no - count * 2 - 7)
    if second < len(question):
        timer 0.078 repeat True action SetScreenVariable("frame_no", frame_no + 1)
    use c2b_context("hinata_alt")
    frame:
        pos (389, 600)
        xysize (1142, 97)
        padding (22, 20)
        background contact_panel("#e1eeea")
        text ((draft[:typed] if not second else question[:second]) + "│") style "contact_text"

screen c2c_news(delay=0.0):
    zorder 20
    frame:
        at c2c_fall(delay, 90), c2c_rattle
        background contact_panel("#eaf4f4")
        pos (1283, 72)
        padding (26, 18)
        hbox:
            spacing 16
            use contact_group_icon("c2c_class")
            text "年级群" style "contact_title" yalign 0.5

# 缺失 · 临时替代：舞团合影、排练录像。几张旧活动的场景依次展开，舞团最后盖上来。
screen c2c_gallery():
    zorder -1
    use c2b_context("qun_qingfeng")
    for i, (photo, desc, x, y) in enumerate((("westcorch", "百团", 110, 102), ("room2", "社员大会", 1170, 72), ("c2c_dancers", "舞团合影", 566, 247))):
        frame:
            at c2c_fall(i * 0.44, -60 if i != 1 else 60)
            pos (x, y)
            padding (13, 13)
            background Solid("#fffaf2")
            vbox:
                spacing 6
                add Transform(photo, xysize=(660, 371), fit="cover")
                text desc style "contact_text" xalign 0.5


# 只使用已有的匿名剪影。视频素材补齐时可把 c2c_video 的画面换成静音 Movie。
image c2c_dancers = Composite((800, 450),
    (0, 0), Transform("room3", xysize=(800, 450)),
    (30, 50), Transform("c2a_moxi_placeholder", xysize=(371, 560)),
    (188, 12), Transform("c2a_nanxi_placeholder", xysize=(412, 610)),
    (375, 45), Transform("c2a_senior_placeholder", xysize=(385, 569)))
image c2c_photo_thumb = Transform("c2c_dancers", xysize=(288, 162))
image c2c_clip_thumb = Composite((288, 162), (0, 0), "c2c_photo_thumb",
    (0, 110), Solid("#11243cbc", xysize=(288, 52)),
    (17, 121), Text("舞团排练", style="contact_text", color="#ffffff"))

screen c2c_video():
    zorder 15
    use c2b_context("qun_qingfeng")
    add Solid("#091925af")
    frame:
        align (0.5, 0.5)
        padding (12, 12)
        background contact_panel("#122b3e")
        viewport:
            xysize (1200, 684)
            fixed:
                xysize (1200, 684)
                add Transform("room4", xysize=(1200, 684))
                for i, silhouette in enumerate(("c2a_moxi_placeholder", "c2a_nanxi_placeholder", "c2a_senior_placeholder")):
                    add Transform(silhouette, xysize=(432, 655)) at c2c_practice(238 + 355*i, (97, -58, -92)[i], 0.13 * i)
                add Solid("#0e1f37b3") pos (0, 603) xysize (1200, 81)
                text "青枫动漫社    /    舞团排练" style "contact_text" color "#fff" pos (38, 624)

screen c2c_special():
    zorder -1
    # 同一张文竹剪影同时用于楚婕和镜中倒影。
    add "c2c_chujie" at c2c_reflected
    add "c2c_glass"
    add "c2c_chujie" at c2c_twirl
    add "c2c_shine" at c2c_glow pos (835, 425)


screen c2c_countdown():
    zorder 16
    text "3" align (0.5, 0.25) style "contact_title" color "#fff" size 94 outlines [(4, "#182335aa", 0, 1)] at c2c_glow

screen c2c_last_report():
    zorder 4
    frame:
        pos (1494, 679)
        anchor (1.0, 1.0)
        padding (26, 22)
        background contact_panel("#ccefe4")
        vbox:
            spacing 12
            text "live boom  /  排练记录" style "contact_title" size 26
            for item in ("成员变化", "设备需求", "下一次合练时间"):
                text item style "contact_text" size 23

