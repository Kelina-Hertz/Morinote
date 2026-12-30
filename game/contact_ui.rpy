## 通讯录、聊天记录和个人名片。菜单有独立的交互上下文，不切换剧情 NVL。
init offset = 25

define CONTACT_ROUND = "gui/contacts/round.svg"

init python:
    def contact_panel(color):
        return Frame(Transform(CONTACT_ROUND, matrixcolor=TintMatrix(color)), 20, 20)

    def contact_photo(avatar, size):
        square = (size, size)
        return AlphaMask(Transform(avatar, xysize=square, fit="cover"),
                         Transform(CONTACT_ROUND, xysize=square))

    config.overlay_screens.append("phone")

style contact_title is qf_label:
    size 32
    kerning 0.5

style contact_text is qf_text:
    font QF_BODY_FONT
    size 25
    outlines []
    color QF_INK

style contact_hint is contact_text:
    size 21
    color QF_MUTED

style contact_button is button:
    background None
    hover_background contact_panel("#daf2ed")
    padding (0, 0)
    hover_sound ui_hover_sound
    activate_sound ui_click_sound

transform contact_appear:
    alpha 0.0
    yoffset 16
    easeout 0.18 alpha 1.0 yoffset 0

screen phone():
    zorder 105
    if (quick_menu and contact_phone_available and not main_menu and not _menu
            and nvl_mode != "ova" and phone_player_name in (None, mc_nvl.name)
            and (renpy.get_screen("say") or renpy.get_screen("choice"))
            and not renpy.get_screen("qq_totalgroup")
            and not renpy.get_screen("quiz_game_screen") and not renpy.get_screen("phone_cg")):
        $ total = sum(contact_unread.get(k, 0) for k in contact_list)
        fixed:
            pos (18, 15)
            xysize (68, 68)
            button:
                id "phone_launcher"
                alt "手机通讯录"
                style "contact_button"
                background contact_panel("#f3fcfa")
                hover_background contact_panel("#ace8dc")
                xysize (64, 64)
                action ShowMenu("phone_screen")
                add "gui/contacts/phone.svg" xysize (46, 46) align (0.5, 0.5)
            if total:
                use contact_badge(total)

screen contact_badge(count):
    frame:
        background contact_panel("#e26560")
        align (1.0, 0.0)
        xoffset 7
        yoffset -7
        padding (7, 2)
        text contact_badge_text(count) style "contact_text" size 17 color "#fff"

screen contact_avatar(who, side, avatar=None):
    $ face = contact_face(who, avatar)
    if face and face != "phone tx_b":
        add contact_photo(face, side)
    else:
        # 无正式头像时以昵称首字代替原先的红色方块。
        frame:
            xysize (side, side)
            padding (0, 0)
            background contact_panel("#367f87" if contact_aliases.get(who, who) == "北谣" else "#607e9c")
            text who[:1] style "contact_title" color "#fff" size (side // 2) align (0.5, 0.5) substitute False

screen contact_group_icon(k):
    frame:
        padding (0, 0)
        xysize (72, 72)
        background contact_panel("#247f78" if k == "qun_qingfeng" else "#4978a1")
        add (QF_ROOT + "icons/leaf-solid-white.png") xysize (42, 42) align (0.5, 0.5)

screen contact_icon(icon, caption, act, button_id):
    button:
        id button_id
        style "contact_button"
        alt caption
        xysize (58, 58)
        action act
        add (QF_ROOT + "icons/icon-" + icon + "-ink.png") xysize (32, 32) align (0.5, 0.5)

# 通讯录、剧情和回看使用相同的遮罩、面板和标题区。
# 剧情 NVL 每次发送都会重建，只有打开通讯录时才播放整窗动画。
define CONTACT_WINDOW_SIZE = (1200, 826)

screen contact_window(animate=False):
    add Solid("#09233599")
    frame:
        if animate:
            at contact_appear
        align (0.5, 0.5)
        xysize CONTACT_WINDOW_SIZE
        padding (0, 0)
        background contact_panel("#f9fcfc")
        transclude

screen contact_close_button(act, caption="关闭手机"):
    fixed:
        pos (1116, 22)
        xysize (58, 58)
        use contact_icon("close", caption, act, "contact_close")

# 旧脚本里的 show screen contacts_screen / phone_screen 仍可单独使用。
screen contacts_screen():
    modal True
    zorder 140
    use phone_screen

screen phone_screen():
    modal True
    zorder 140
    default state = {"thread": None, "section": "all"}
    $ chat = state["thread"]
    $ close = Return() if _menu else [Hide("phone_screen"), Hide("contacts_screen")]
    $ back = SetDict(state, "thread", None) if chat else close
    key "game_menu" action back
    use contact_window(animate=True):
        if chat:
            use contact_header(contact_registry[chat]["name"], contact_subtitle(chat), back, close)
            use contact_feed(contact_messages(chat))
            # 日向的两个账号分线程保存；仅在剧情解锁小号后提供入口。
            if chat in ("hinata", "hinata_alt") and contact_history.get("hinata_alt"):
                textbutton ("查看小号" if chat == "hinata" else "返回主号"):
                    id "contact_account_switch"
                    style "contact_button"
                    text_style "contact_hint"
                    text_color "#247f78"
                    pos (955, 16)
                    padding (12, 4)
                    action SetDict(state, "thread", "hinata_alt" if chat == "hinata" else "hinata")
        else:
            use contact_directory(state)
            use contact_close_button(close)

screen contact_directory(state):
    $ section = state["section"]
    $ friends = [k for k in contact_list if contact_registry[k]["kind"] == "contact"]
    $ groups = [k for k in contact_list if contact_registry[k]["kind"] == "group"]
    $ visible = [] if section == "group" else friends
    $ visible = visible + ([] if section == "contact" else groups)

    frame:
        pos (12, 12)
        xysize (342, 802)
        padding (0, 0)
        background contact_panel("#e4f2f0")
        add AlphaMask(Transform("block", crop=(0, 36, 1920, 1008), xysize=(318, 168)), Frame(CONTACT_ROUND, 20, 20)) pos (12, 12)
        button:
            id "contact_my_card"
            style "contact_button"
            alt "查看我的名片"
            pos (22, 124)
            xysize (298, 204)
            action Show("contact_card", who=mc_nvl.name)
            frame:
                xalign 0.5
                padding (6, 6)
                background contact_panel("#f9fcfc")
                use contact_avatar(mc_nvl.name, 100)
            text mc_nvl.name style "contact_title" xalign 0.5 ypos 119
            text "我的名片" style "contact_hint" xalign 0.5 ypos 167

        vbox:
            pos (22, 375)
            spacing 12
            for code, title, amount in (("all", "全部", len(contact_list)),
                                         ("contact", "好友", len(friends)), ("group", "群聊", len(groups))):
                button:
                    id ("contact_filter_" + code)
                    style "contact_button"
                    xysize (298, 76)
                    selected (section == code)
                    selected_idle_background contact_panel("#277e79")
                    selected_hover_background contact_panel("#246c69")
                    hover_background contact_panel("#f9fcfc")
                    action SetDict(state, "section", code)
                    text title style "contact_text" font QF_LABEL_FONT xpos 27 yalign 0.5 selected_color "#ffffff"
                    text str(amount) style "contact_hint" xalign 1.0 xoffset -28 yalign 0.5 selected_color "#ffffff"

        add (QF_ROOT + "icons/leaf-solid-green.png") xysize (40, 40) align (0.5, 0.94)

    text "通讯录" style "contact_title" pos (398, 31)
    add Solid("#dce9eb") pos (392, 100) xysize (774, 2)
    if visible:
        viewport:
            id "contacts_list"
            pos (380, 110)
            xysize (795, 687)
            draggable True
            mousewheel True
            pagekeys True
            scrollbars "vertical"
            vbox:
                spacing 4
                for k in visible:
                    use contact_row(k, [Function(contact_clear_unread, k), SetDict(state, "thread", k)])
    else:
        text ("暂无群聊" if section == "group" else "暂无联系人") style "contact_hint" pos (775, 440) anchor (0.5, 0.5)

screen contact_row(k, open_log):
    $ info = contact_registry[k]
    $ nickname = info["name"]
    $ group = info["kind"] == "group"
    $ unread = contact_unread.get(k, 0)
    $ status = contact_short_status(contact_subtitle(k), 23 if group else 26)
    $ has_message = k in contact_last_msg or contact_current_line(k) is not None
    fixed:
        xysize (772, 108)
        button:
            id ("contact_row_" + k)
            style "contact_button"
            xysize (772, 108)
            action open_log
            alt ("查看与" + nickname + "的聊天记录")
            text nickname style "contact_title" size 26 pos (114, 4 if has_message else 15) substitute False
            text status style "contact_hint" size 20 color "#246c69" pos (114, 42 if has_message else 58) substitute False
            if has_message:
                text contact_preview_text(k) style "contact_hint" size 19 pos (114, 73) xmaximum 585 substitute False
            if group:
                frame:
                    pos (610, 13)
                    background contact_panel("#d5f2ea")
                    padding (14, 4)
                    text "群聊" style "contact_hint" color "#186d64" size 18
            add (QF_ROOT + "icons/icon-next-muted.png") xysize (25, 25) pos (722, 42)
        button:
            id ("contact_face_" + k)
            style "contact_button"
            alt (nickname if group else "查看" + nickname + "的名片")
            pos (12, 11)
            xysize (86, 86)
            action (open_log if group else Show("contact_card", who=nickname, avatar=info["avatar"]))
            fixed:
                align (0.5, 0.5)
                xysize (72, 72)
                if group:
                    use contact_group_icon(k)
                else:
                    use contact_avatar(nickname, 72, info["avatar"])
                if unread:
                    use contact_badge(unread)
        add Solid("#e4eef0") pos (111, 106) xysize (640, 1)

screen contact_header(title, subtitle, back, close, live=False):
    if back is not None:
        fixed:
            pos (26, 22)
            xysize (58, 58)
            use contact_icon("back", "返回通讯录", back, "phone_launcher" if live else "contact_back")
    text title id "contact_chat_name" style "contact_title" size 29 xalign 0.5 ypos 13 substitute False
    fixed:
        xalign 0.5
        ypos 57
        xysize (960, 39)
        use contact_status(title, subtitle, live=live)
    add Solid("#dce9eb") pos (30, 99) xysize (1140, 2)
    use contact_close_button(close, "暂时收起手机，点击恢复" if live else "关闭手机")

# 长公告或多行个签只显示首行摘要，点开可滚动阅读全文。
screen contact_status(title, subtitle, live=False, limit=38):
    $ short_line = contact_short_status(subtitle, limit)
    if short_line == subtitle:
        text subtitle id "contact_subtitle" style "contact_hint" xalign 0.5 substitute False
    else:
        button:
            id "contact_expand_status"
            style "contact_button"
            xalign 0.5
            action (ShowMenu("contact_status_detail", title=title, content=subtitle, standalone=True) if live else Show("contact_status_detail", title=title, content=subtitle))
            text (short_line + "  展开") style "contact_hint" color "#247f78" substitute False

screen contact_status_detail(title, content, standalone=False):
    zorder 230
    modal True
    $ dismiss_detail = Return() if standalone else Hide("contact_status_detail")
    key "game_menu" action dismiss_detail
    add Solid("#09233599")
    frame:
        align (0.5, 0.5)
        xysize (860, 458)
        padding (0, 0)
        background contact_panel("#f9fcfc")
        text title style "contact_title" xalign 0.5 ypos 25 substitute False
        fixed:
            pos (780, 18)
            xysize (58, 58)
            use contact_icon("close", "关闭全文", dismiss_detail, "contact_status_close")
        viewport:
            pos (52, 100)
            xysize (765, 320)
            draggable True
            mousewheel True
            scrollbars "vertical"
            text content style "contact_text" xsize 725 line_spacing 8 substitute False

# 同一条消息的 NVL 显示与历史查看用同一份布局。当前行保留原始 what 和 what_id，
# 让 Ren’Py 继续管理推进、选择、自动播放和回滚，回看只使用已归档的二元组。
screen contact_feed(lines, live=False, items=None):
    if lines or items:
        viewport:
            id ("phone_story_view" if live else "contact_log_view")
            pos (32, 108)
            xysize (1142, 692)
            yinitial 1.0
            draggable True
            mousewheel True
            pagekeys True
            scrollbars "vertical"
            vbox:
                xsize 1110
                spacing 18
                null height 2
                for index, row in enumerate(lines):
                    $ speaker, content = (row.who, row.what) if live else row
                    $ text_id = row.what_id if live else None
                    $ arriving = live and row.current and not items
                    if speaker is None:
                        text content:
                            id text_id
                            style "contact_hint"
                            prefer_screen_to_id True
                            xalign 0.5
                            textalign 0.5
                            substitute False
                            slow_cps False
                            if arriving:
                                at message_narrator
                    else:
                        use contact_bubble(index, speaker, content, text_id, arriving)
                if items:
                    use phone_replies(items)
                null height 3
    elif not live:
        text "暂无聊天记录" style "contact_hint" align (0.5, 0.55)

# compact 是第二章的只读手机特写。与正式聊天共用头像、姓名和气泡，允许演出高亮。
screen contact_bubble(index, speaker, content, text_id=None, arriving=False, compact=False, highlight=False):
    $ live = text_id is not None
    $ mine = (speaker == phone_player_name) if live and phone_player_name else speaker in (mc_nvl.name, "网友A")
    $ bubble_color = "#ccefe4" if mine else "#e6eff4"
    hbox:
        xalign (1.0 if mine else 0.0)
        box_reverse mine
        spacing (10 if compact else 15)
        if compact:
            use contact_avatar(speaker, 48)
        else:
            button:
                id (("story_avatar_" if live else "contact_speaker_") + str(index))
                style "contact_button"
                xysize (62, 62)
                alt ("查看" + speaker + "的名片")
                if live:
                    action (ShowMenu("contact_card", who=speaker, standalone=True) if contact_phone_available and phone_player_name in (None, mc_nvl.name) else None)
                else:
                    action Show("contact_card", who=speaker)
                use contact_avatar(speaker, 62)
        vbox:
            spacing (6 if compact else 4)
            text speaker style "contact_hint" size 20 xalign (1.0 if mine else 0.0) substitute False
            frame:
                xalign (1.0 if mine else 0.0)
                background contact_panel("#ffe4af" if highlight else bubble_color)
                padding ((16, 10) if compact else (22, 13))
                if arriving:
                    at message_appear(1 if mine else -1)
                text content:
                    id text_id
                    style "contact_text"
                    prefer_screen_to_id True
                    xmaximum (400 if compact else 765)
                    if compact:
                        size 22
                    line_spacing 5
                    substitute False
                    slow_cps False

# 剧情头像通过 ShowMenu 进入独立上下文，回看头像在原记录上覆盖名片，保留滚动位置。
screen contact_card(who, avatar=None, standalone=False):
    modal True
    zorder 220
    $ profile = contact_profile(who)
    $ dismiss_card = Return() if standalone else Hide("contact_card")
    key "game_menu" action dismiss_card
    button:
        xfill True
        yfill True
        padding (0, 0)
        background Solid("#09233599")
        action dismiss_card
        alt "收起名片"
    frame:
        at contact_appear
        align (0.5, 0.5)
        xysize (700, 764)
        padding (0, 0)
        background contact_panel("#fbfefe")
        add AlphaMask(Transform("block", crop=(0, 280, 1920, 500), xysize=(676, 176)), Frame(CONTACT_ROUND, 20, 20)) pos (12, 12)
        frame:
            pos (610, 28)
            xysize (58, 58)
            background contact_panel("#f9fcfc")
            padding (0, 0)
            use contact_icon("close", "收起名片", dismiss_card, "contact_card_close")
        frame:
            xalign 0.5
            ypos 107
            padding (6, 6)
            background contact_panel("#fbfefe")
            use contact_avatar(who, 132, avatar)
        text who style "contact_title" xalign 0.5 ypos 266 substitute False
        fixed:
            xalign 0.5
            ypos 322
            xysize (620, 48)
            use contact_status(who, contact_signature(who), limit=24)
        vbox:
            pos (52, 390)
            for field, title in (("gender", "性别"), ("birthday", "生日"), ("zodiac", "星座"),
                                 ("education", "教育经历"), ("role", "身份")):
                fixed:
                    xysize (596, 66)
                    add Solid("#deebed") xysize (596, 1)
                    text title style "contact_hint" yalign 0.5
                    text profile.get(field, "未公开") style "contact_text" size 23 align (1.0, 0.5) substitute False

screen contact_friend_request_screen(key):
    modal True
    zorder 150
    $ entry = contact_registry[key]
    $ is_group = entry["kind"] == "group"
    add Solid("#09233599")
    frame:
        at contact_appear
        align (0.5, 0.5)
        xysize (570, 382)
        padding (0, 0)
        background contact_panel("#f9fcfc")
        fixed:
            xalign 0.5
            ypos 44
            xysize (72, 72)
            if is_group:
                use contact_group_icon(key)
            else:
                use contact_avatar(entry["name"], 72, entry["avatar"])
        text entry["name"] style "contact_title" xalign 0.5 ypos 142 substitute False
        text ("邀请你加入群聊" if is_group else "请求添加你为好友") style "contact_text" xalign 0.5 ypos 202
        hbox:
            xalign 0.5
            ypos 270
            spacing 20
            use qf_button("拒绝", Return(False), width=210, button_id="contact_refuse")
            use qf_button("加入群聊" if is_group else "同意", Return(True), width=210, button_id="contact_accept")
