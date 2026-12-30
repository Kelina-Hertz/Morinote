## 落鸢的手机。剧情负责播放，通讯录只读存档中的记录，绝不调用聊天 label。
## 新剧情：在下表登记会话 label，或在 call 进入的聊天开头执行
##     $ renpy.dynamic(contact_story_key="duou")
## 加好友和加群都用 contact_add_friend(key)，已有申请、移除、未读接口保留。

## 剧情中直接调用，名片、剧情聊天、回看共用同一份资料，跟随存档和回滚。
##     $ contact_set_signature("duou", "今天也在忙嘉年华！")
##     $ contact_set_announcement("qun_zuzhibu", "周五晚七点，活动室集合。")
##     $ contact_set_announcement("qun_zuzhibu", None)  # 撤下公告，恢复群介绍
##     $ contact_set_signature("duou", None)         # 恢复初始个签
##     $ contact_set_group_intro("qun_zuzhibu", "青枫动漫社活动筹备与分工")
## 公告优先于群介绍；群介绍和个签传 None 时恢复初始资料。

define contact_story_labels = {
    "phonelabel_01": "qun_qingfeng",
    "phonelabel_02": "qun_zuzhibu",
    "phonemsg_duou01": "duou",
    "phonemsg_xiquan01": "xiquan",
    "phonemsg_hinata01": "hinata",
}

# 白名单只列落鸢所在的会话。渡鸥视角的 duou_beiyao 不在其中。
define contact_c2a_keys = {
    "organization": "qun_zuzhibu",
    "beiyao": "beiyao",
    "duou": "duou",
}

# 只收录已有设定。birthday、zodiac 可在有正式资料时补齐。
# 群聊昵称保留当时的写法，资料和头像共用同一条记录。
define contact_profiles = {
    "落鸢": dict(avatar="phone tx_own", gender="男", education="新屋熊大学", role="大一学生"),
    "渡鸥": dict(avatar="phone tx_duou", gender="女", education="新屋熊大学",
               role="青枫动漫社 · 组织部部长", signature="是鸥不是鸦"),
    "汐泉": dict(avatar="phone tx_xq", gender="女", education="新屋熊大学",
               role="青枫动漫社 · 组织部副部长", signature="好孩子不玩身高梗"),
    "日向hinata": dict(avatar="phone tx_hinata", gender="女", education="高中在读",
                      signature="向那道光奔去"),
    "北谣": dict(gender="男", education="新屋熊大学", role="青枫动漫社 · 风芩组负责人"),
    # C2b：文竹、邦邦的专属头像缺失，暂用名片首字。小号仅通过日向的会话切换查看。
    "文竹": dict(gender="女", education="新屋熊大学", role="青枫动漫社 · 绘画组"),
    "邦邦": dict(gender="男", education="新屋熊大学", role="青枫动漫社 · 绘画组部长"),
    # C2c：名片不自动串联身份。群昵称、备注和头像与日向的账号各自独立。
    "楚婕": dict(avatar="c2c_pink", gender="女", birthday="8月4日", education="附中高三", role="三班班长", signature="向那道光奔去"),
    "蓝雪": dict(gender="女", education="新屋熊大学", role="青枫动漫社 · 轻音部"),
    "筑梦": dict(avatar="phone tx_doragon", gender="男", education="新屋熊大学"),
}

define contact_aliases = {
    "一二里": "渡鸥", "独偶一二里": "渡鸥", "观梦泉": "汐泉", "日向": "日向hinata",
    "小野寺日向": "日向hinata", "网友A": "落鸢",
    "小楚不想上学": "楚婕", "蓝雪冰儿": "蓝雪",
    "思与北谣": "北谣",  # 旧存档中的显示名
}

define contact_groups = {
    "qun_qingfeng": dict(name="青枫动漫社(2000)", kind="group", avatar="phone tx_ab",
        intro="群主很懒，还没有群介绍噢~",
        members=["Angel Beats", "FAGI", "你能做的，岂止如此", "棉花娃娃教主",
                 "筑梦", "汐泉", "Ela", "春日野悠", "春日野穹", "一二里", "Wenvil", "落鸢"]),
    "qun_zuzhibu": dict(name="青枫动漫社组织部", kind="group", avatar="phone tx_fgo",
        intro="来了就要干活嗷",
        members=["FGO", "Gilbert", "FAGI", "部员", "汐泉", "落鸢", "观梦泉", "独偶一二里", "部员*N"]),
}

define contact_names = {
    "duou": "渡鸥", "xiquan": "汐泉", "hinata": "日向hinata", "beiyao": "北谣",
}

default phone_avatar = "phone tx_b"
default contact_registry = contact_initial_registry()
# 日向是开学前已经认识的网友。其他联系人随本存档的剧情解锁。
default contact_list = ["hinata"]
default contact_unread = {}
default contact_last_msg = {}
default contact_history = {}
# 只保存剧情覆盖值，不修改 define 的初始资料，不跨存档共享。
default contact_signatures = {}
default contact_announcements = contact_initial_announcements()
default contact_story_key = None
default contact_prefilling = False
default contact_phone_available = True
# 兼容旧存档与 message.rpy 中的现场保存/恢复。回看 UI 不借用剧情状态。
default contact_open_key = None
default contact_reading_key = None

init python:
    import re

    def contact_initial_registry():
        registry = {key: dict(value) for key, value in contact_groups.items()}
        for key, name in contact_names.items():
            registry[key] = dict(name=name, kind="contact", members=[name, "落鸢"],
                                 avatar=contact_profiles[name].get("avatar", "phone tx_b"))
        return registry

    def contact_add_friend(key, name=None, avatar=None, chat_label=None, members=None, kind=None):
        # chat_label 仅兼容旧脚本，查看记录时永不执行它。
        if key not in contact_registry:
            contact_registry[key] = contact_initial_registry().get(key, dict(
                name=name or key, avatar=avatar or phone_avatar, kind=kind or "contact",
                members=list(members or [name or key])))
        entry = contact_registry[key]
        for field, value in (("name", name), ("avatar", avatar), ("kind", kind),
                             ("chat_label", chat_label), ("members", members)):
            if value is not None:
                entry[field] = value
        if key not in contact_list:
            contact_list.append(key)
        contact_unread.setdefault(key, 0)

    def contact_remove_friend(key):
        if key in contact_list:
            contact_list.remove(key)
        contact_unread.pop(key, None)
        contact_last_msg.pop(key, None)

    def contact_badge_text(n):
        return "99+" if n > 99 else str(n)

    def contact_mark_unread(key, n=1):
        contact_set_unread(key, contact_unread.get(key, 0) + max(0, int(n)))

    def contact_set_unread(key, n):
        if key in contact_registry:
            contact_unread[key] = max(0, int(n))

    def contact_clear_unread(key):
        contact_set_unread(key, 0)

    def contact_on_label(label, abnormal):
        if label in contact_story_labels:
            key = contact_story_labels[label]
            renpy.dynamic(contact_story_key=key)
            contact_add_friend(key)
        elif label == "c2a_phone_open":
            # 此 call 内 renpy.say(..., interact=False) 的整段旧记录不可再次入账。
            renpy.dynamic(contact_prefilling=True)
            key = contact_c2a_keys.get(renpy.store.key)
            if key and renpy.store.pov == "mc":
                contact_add_friend(key)
        elif label == "C2a_1109_duou":
            # 摄像机切到渡鸥的一段，包括私聊前后的独白。
            renpy.dynamic(contact_phone_available=False)
        elif label == "C2a" and not contact_history:
            # 工程可直接跳到第二章。只补齐入部时已认识的联系人，不虚构第一章对话。
            for key in ("duou", "xiquan", "qun_qingfeng", "qun_zuzhibu"):
                contact_add_friend(key)

    def contact_active_key():
        if not contact_phone_available or contact_prefilling or nvl_mode != "phone":
            return None
        # 仅落鸢明确切换到本人的小号时放行，其他人物的手机仍禁止入账。
        if phone_player_name == "网友A" and contact_story_key == "hinata_alt":
            return contact_story_key
        if phone_player_name not in (None, mc_nvl.name):
            return None
        if c2a_phone_key is not None:
            return contact_c2a_keys.get(c2a_phone_key)
        return contact_story_key

    def contact_archive(key, who, what):
        contact_history.setdefault(key, []).append((who, what))
        contact_last_msg[key] = (who, what)

    def contact_record(entry):
        # 仅消费已经完成的 NVL 行。原始系统提示、时间及日向的预填消息都保留。
        # 不按说话人推断聊天对象，否则群里的汐泉会被误记成私聊。
        if entry.kind != "nvl":
            return
        key = contact_active_key()
        if key is not None and key in contact_registry:
            contact_archive(key, entry.who, entry.what)

    def contact_initial_announcements():
        # 仅在没有公告存档字段时初始化。旧版用固定副标题，依据本存档里已收到的通知恢复；
        # 新存档中主动撤下的公告即使有同一条聊天记录，也不会重新发布。
        history = getattr(renpy.store, "c2a_phone_history", {})
        for sender, line in history.get("organization", ()):
            if sender == "quan" and line.startswith("@全体成员 超级超级大活要来了"):
                return {"qun_zuzhibu": "嘉年华升级方案讨论"}
        return {}

    def contact_load_legacy():
        # 旧存档能准确恢复的只有第二章按会话保存的内容，不能猜测第一章选项。
        for key, value in contact_initial_registry().items():
            contact_registry.setdefault(key, value)
        # 会话键不变，旧存档只更新默认昵称，保留已读记录。
        if contact_registry["beiyao"]["name"] == "思与北谣":
            contact_registry["beiyao"]["name"] = contact_names["beiyao"]
            contact_registry["beiyao"]["members"] = [contact_names["beiyao"], "落鸢"]
        for session, key in contact_c2a_keys.items():
            if key in contact_history or session not in c2a_phone_history:
                continue
            contact_add_friend(key)
            for speaker, line in c2a_phone_history[session]:
                character = c2a_phone_characters.get(speaker)
                if character is not None:
                    contact_archive(key, character.name, line)

    config.label_callbacks.append(contact_on_label)
    config.history_callbacks.append(contact_record)
    config.after_load_callbacks.append(contact_load_legacy)

    def contact_current_line(key):
        # 在剧情消息尚未点过时打开手机，仅临时显示当前这一条，不写入存档两次。
        if key == contact_active_key() and _history_list and _history_list[-1].kind == "current":
            return (_history_list[-1].who, _history_list[-1].what)
        return None

    def contact_messages(key):
        lines = contact_history.get(key, [])
        pending = contact_current_line(key)
        return lines + [pending] if pending else lines

    def contact_preview_text(key):
        last = contact_current_line(key) or contact_last_msg.get(key)
        if not last:
            return "暂无消息"
        who, what = last
        what = re.sub(r"\{image=[^{}]*\}", "［图片］", what)
        what = renpy.filter_text_tags(what, allow=[]).replace("\n", " ").strip()
        if who in (mc_nvl.name, "网友A"):
            what = "我：" + what
        elif who and contact_registry[key]["kind"] == "group":
            what = who + "：" + what
        return what if len(what) <= 23 else what[:22] + "…"

    def contact_profile(who):
        return contact_profiles.get(contact_aliases.get(who, who), {})

    def contact_person(who):
        # 支持通讯录键、角色名以及群内的别名。例如 duou / 渡鸥 / 一二里。
        name = contact_registry.get(who, {}).get("name", who)
        return contact_aliases.get(name, name)

    def contact_set_signature(who, text):
        person = contact_person(who)
        if text is None:
            contact_signatures.pop(person, None)
        else:
            contact_signatures[person] = text

    def contact_signature(who):
        person = contact_person(who)
        return contact_signatures.get(person, contact_profile(person).get("signature")) or "这个人还没有填写个性签名"

    def contact_group_key(key):
        key = contact_c2a_keys.get(key, key)
        if contact_registry.get(key, {}).get("kind") != "group":
            raise ValueError("未登记的群聊：" + str(key))
        return key

    def contact_set_group_intro(key, text):
        entry = contact_registry[contact_group_key(key)]
        if text is None:
            entry.pop("intro", None)
        else:
            entry["intro"] = text

    def contact_set_announcement(key, text):
        key = contact_group_key(key)
        if text:
            contact_announcements[key] = text
        else:
            contact_announcements.pop(key, None)

    def contact_subtitle(key):
        entry = contact_registry[key]
        if entry["kind"] == "group":
            # 旧存档的群记录还没有 intro 字段。
            intro = entry.get("intro", contact_groups.get(key, {}).get("intro"))
            return contact_announcements.get(key) or intro or "暂无群介绍"
        if key == "wenzhu" and key not in contact_list:
            return "临时会话 · " + contact_signature(entry["name"])
        return contact_signature(entry["name"])

    def contact_short_status(text, limit):
        first = text.split("\n", 1)[0][:limit]
        return first if first == text else first.rstrip() + "…"

    def contact_chat_heading(title, intro=None):
        # 剧情用原有 qq_totalgroup(title, intro) 入口。只在没有登记的会话中沿用旧副标题。
        # 其他角色的手机可读取对方的公开签名，但不借用落鸢的会话键或聊天记录。
        key = contact_active_key()
        if key not in contact_registry:
            person = contact_person(title)
            key = next((k for k, e in contact_registry.items() if e["name"] == person), None)
        if key is not None:
            return contact_registry[key]["name"], contact_subtitle(key)
        return title, intro or contact_signature(title)

    def contact_face(who, avatar=None):
        # Wenvil 在旧表中的图像引用和文件名拼写不一致，使用实际存在的头像。
        if who == "Wenvil":
            return "gui/avatars/venwil.png"
        return avatar or contact_profile(who).get("avatar") or phone_avatars.get(who, {}).get("avatar")

## 申请和群邀请复用同一入口。剧情明确已加好友或已入群时，直接调用 contact_add_friend。
label contact_friend_request(key):
    if key not in contact_registry:
        return False
    if key in contact_list:
        return True
    call screen contact_friend_request_screen(key)
    if not _return:
        return False
    $ contact_add_friend(key)
    if contact_registry[key]["kind"] == "group":
        $ renpy.notify("已加入 " + contact_registry[key]["name"])
    else:
        $ renpy.notify(contact_registry[key]["name"] + " 已成为你的好友")
    return True


## 新加好友还没有聊天内容时使用的兜底聊天
label contact_empty_chat:
    $ _entry = contact_registry.get(contact_open_key, {})
    $ _cname = _entry.get("name", "联系人")

    $ nvl_mode = "phone"
    show screen qq_totalgroup(_cname, "你们已经成为好友了")
    nvl_narrator "你们已经成为好友了，还没有聊天记录，先打个招呼吧~"
    nvl clear
    hide screen qq_totalgroup
    $ nvl_mode = None
    return


################################################################################
## 演示入口（仅供测试，正式脚本里按需使用上面的接口即可）
################################################################################
label contact_system_demo:
    "【通讯录系统演示】先模拟一条“汐泉请求添加为好友”的提示。"
    call contact_friend_request("xiquan") from _call_contact_friend_request

    "然后给“日向hinata”模拟 120 条未读消息（显示为 99+），再打开通讯录。"
    $ contact_mark_unread("hinata", 120)
    show screen phone_screen

    "现在可以点击任意联系人进入聊天，也可以点左上角“返回”退出通讯录。"
    #hide screen phone_screen

    "演示结束。"
    return
