image alphaimage = "#0000"                # 用于测试的占位透明图
image betaimage = "#f5f5dc"
image gamaimage = "#FFFFFF"
image epsilonimage = "#00FF"
# 用于旁白信息的音频
define audio.phonenarrator = "audio/sound_phone_narratortext.mp3"
# 用于己方信息的音频
define audio.phonesend = "audio/sound_phone_sendtext.mp3"
# 用于对方信息的音频
define audio.phonereceive = "audio/sound_phone_receivetext.mp3"

default nvl_mode = "phone"                    # 区分正常NVL模式和手机组件的变量
# 可选的当前发送方；None 沿用落鸢，供第二章的视角切换使用，可存档/回滚。
default phone_player_name = None
define config.nvl_list_length = 999           # 最大对话记录数(在gui中也存在一条,这里直接覆写)

init -1 python:
 
    #可入参的showscreen文本标签
    def show_screen_handler(target):
        if "," in target:
            screen_name, params_str = target.split(",", 1)
            params = {}
            for pair in params_str.split(","):
                if "=" in pair:
                    key, val = pair.split("=", 1)
                    params[key.strip()] = val.strip()
            renpy.show_screen(screen_name, **params)
        else:
            renpy.show_screen(target)
        return True
 
    config.hyperlink_handlers["show"] = show_screen_handler
 
    def showscreen_tag(tag, argument, contents):
        return [
            (renpy.TEXT_TAG, f"a=show:{argument}"),
            *contents,
            (renpy.TEXT_TAG, "/a")
        ]
 
    config.custom_text_tags["showscreen"] = showscreen_tag

    # 旁白消息音效
    def Phone_NarratorSound(event,interact=True,**kwargs):
        if event == "show_done":
            renpy.sound.play(audio.phonenarrator)
 
    # 己方消息音效
    def Phone_SendSound(event,interact=True,**kwargs):
        if event == "show_done":
            renpy.sound.play(audio.phonesend)
     
    # 对方消息音效
    def Phone_ReceiveSound(event,interact=True,**kwargs):
        if event == "show_done":
            renpy.sound.play(audio.phonereceive)

# 只有当前消息入场，避免整段记录随新消息一起移动。
transform message_appear(direction):
    alpha 0.0
    xoffset 20 * direction
    easeout 0.18 alpha 1.0 xoffset 0

transform message_narrator:
    alpha 0.0
    yoffset 8
    easeout 0.18 alpha 1.0 yoffset 0

# 沿用原有 show / hide 接口，标题在 NVL 逐条更新时保持不动。
screen qq_totalgroup(title, intro=None):
    zorder 103
    $ chat_title, subtitle = contact_chat_heading(title, intro)
    $ can_open_contacts = contact_phone_available and phone_player_name in (None, mc_nvl.name)
    fixed:
        align (0.5, 0.5)
        xysize CONTACT_WINDOW_SIZE
        use contact_header(chat_title, subtitle, ShowMenu("phone_screen") if can_open_contacts else None, HideInterface(), live=True)

screen phone_cg(phonecg):
    zorder 150
    modal True
    key "game_menu" action Hide("phone_cg")
    use contact_window(animate=True):
        imagebutton:
            align (0.5, 0.5)
            idle Transform(phonecg, xysize=(1040, 760), fit="contain")
            action Hide("phone_cg")
        use contact_close_button(Hide("phone_cg"), "关闭图片")

screen phone_dialogue(dialogue, items=None):
    if dialogue or items:
        use contact_window:
            use contact_feed(dialogue, live=True, items=items)
        if not items:
            # 从通讯录返回后，鼠标可能仍停在关闭按钮上。空格交给剧情处理，
            # 回车仍可操作聚焦的按钮，出现回复选项时由 NVL 菜单接管。
            key "K_SPACE" action QueueEvent("dismiss_unfocused")

# 选项保留引擎原生 action，随消息放在滚动区底部，仅在剧情模式下显示。
screen phone_replies(items):
    vbox:
        xalign 1.0
        xoffset -77
        spacing 12
        for option_index, item in enumerate(items):
            textbutton item.caption:
                id ("phone_choice_" + str(option_index))
                style "contact_button"
                background contact_panel("#277e79")
                hover_background contact_panel("#195f5d")
                padding (26, 16)
                xminimum 390
                xmaximum 805
                xalign 1.0
                text_style "contact_text"
                text_color "#ffffff"
                text_hover_color "#ffffff"
                text_xalign 0.5
                text_textalign 0.5
                action item.action
