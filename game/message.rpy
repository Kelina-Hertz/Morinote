# 测试用图片-头像
image phone tx_own = "gui/avatars/ly.png"
image phone tx_duou = "gui/avatars/duou.png"
image phone tx_xq = "gui/avatars/xiquan.png"
image phone tx_ela =  "gui/avatars/ela.png"
image phone tx_sora = "gui/avatars/sora.png"
image phone tx_haru = "gui/avatars/haru.png"
image phone tx_beimu = "gui/avatars/beimu.png"
image phone tx_hachiji = "gui/avatars/hachiji.png"
image phone tx_doragon = "gui/avatars/zhumeng.png"
image phone tx_ab = "gui/avatars/ab.png"
image phone tx_hinata = "gui/avatars/hinata.png"
image phone tx_ffagi = "gui/avatars/ffagi.png"
image phone tx_fgo = "gui/avatars/fgo.png"
image phone tx_wenvil = "gui/avatars/wenvil.png"
image phone tx_gilbert = "gui/avatars/gilbert.png"
image phone tx_hinata = "gui/avatars/hinata1.png"

image phone tx_b:
    Solid("#FF0000")
    xysize(40,40)

# 测试用图片-可放大的CG
image phone cg01:
    Solid("#FF00FF")
    xysize(300,300)
image phone cg01ex:
    Solid("#FF00FF")
    xysize(608,1080)
image phone cg02:
    Solid("#00FF")
    xysize(300,300) 
image phone cg02ex:
    xysize(608,1080)
    Solid("#000")
    pause 0.5
    Solid("#00f")
    pause 0.5
    Solid("#0ff")
    pause 0.5
    Solid("#fff")
    pause 0.5
    repeat
# 定义角色
 
# 写法如下，只是增加了kind=nvl参数，然后callback=Phone_NarratorSound/SendSound/ReceiveSound（发信息时角色自动使用的音效，对应第一部分设置的三个音效）
define mc_nvl = Character("落鸢",kind=nvl,callback=Phone_SendSound)# 这是第一视角的角色，定义一个新的或者对应上你的角色
#define mc_nvl = 和你的主角内容相同，只是把kind=nvl加进去，再填callback=音效函数
 
define qunyou_nvl = Character("群友",kind=nvl,callback=Phone_ReceiveSound)# 范例角色
define yierli_nvl = Character("一二里",kind=nvl,callback=Phone_ReceiveSound)# 范例角色

define xiquan_nvl = Character("汐泉",kind=nvl,callback=Phone_ReceiveSound)
define buyuan_nvl = Character("部员",kind=nvl,callback=Phone_ReceiveSound)

define hinata_nvl = Character("日向hinata",kind=nvl,callback=Phone_ReceiveSound)
define duou_nvl = Character("渡鸥",kind=nvl,callback=Phone_ReceiveSound)

define beimu = Character("棉花娃娃教主",kind=nvl,callback=Phone_ReceiveSound)
define wenvil = Character("Wenvil",kind=nvl,callback=Phone_ReceiveSound)
define ffagi = Character("FAGI",kind=nvl,callback=Phone_ReceiveSound)
define hachiji = Character("你能做的，岂止如此",kind=nvl,callback=Phone_ReceiveSound)
define ela = Character("Ela",kind=nvl,callback=Phone_ReceiveSound)
define haru = Character("春日野悠",kind=nvl,callback=Phone_ReceiveSound)
define sora = Character("春日野穹",kind=nvl,callback=Phone_ReceiveSound)
define ab = Character("Angel Beats",kind=nvl,callback=Phone_ReceiveSound)
define doragon = Character("筑梦",kind=nvl,callback=Phone_ReceiveSound)
define fgo = Character("FGO",kind=nvl,callback=Phone_ReceiveSound)
define gilbert = Character("Gilbert",kind=nvl,callback=Phone_ReceiveSound)

 
# 数据列表，由于这个系统读取的不是实例，而是记录了字符串，所以要多写一个字典来查找角色
# 结构为 {某个角色：某个角色的数据字典}
# 角色数据字典结构为 {"avatar":角色头像,"avatar_frame":角色头像框,"frame":角色对话框}
# 角色数据均可填None，为None时系统使用第一部分设置的默认头像/头像框/对话框

default phone_avatars = {
            # 玩家（发送方）
            renpy.translate_string(mc_nvl.name):{"avatar":"phone tx_own","avatar_frame":"phone tx_own","frame":None},
            # 其他角色
            renpy.translate_string(beimu.name):{"avatar":"phone tx_beimu","avatar_frame":"phone tx_beimu","frame":None},
            renpy.translate_string(wenvil.name):{"avatar":"phone tx_wenvil","avatar_frame":"phone tx_venwil","frame":None},
            renpy.translate_string(ffagi.name):{"avatar":"phone tx_ffagi","avatar_frame":"phone tx_ffagi","frame":None},
            renpy.translate_string(hachiji.name):{"avatar":"phone tx_hachiji","avatar_frame":"phone tx_hachiji","frame":None},
            renpy.translate_string(ela.name):{"avatar":"phone tx_ela","avatar_frame":"phone tx_ela","frame":None},
            renpy.translate_string(haru.name):{"avatar":"phone tx_haru","avatar_frame":"phone tx_haru","frame":None},
            renpy.translate_string(sora.name):{"avatar":"phone tx_sora","avatar_frame":"phone tx_sora","frame":None},
            renpy.translate_string(ab.name):{"avatar":"phone tx_ab","avatar_frame":"phone tx_ab","frame":None},
            renpy.translate_string(doragon.name):{"avatar":"phone tx_doragon","avatar_frame":"phone tx_doragon","frame":None},
            renpy.translate_string(yierli_nvl.name):{"avatar":"phone tx_duou","avatar_frame":"phone tx_duou","frame":None},
            renpy.translate_string(duou_nvl.name):{"avatar":"phone tx_duou","avatar_frame":"phone tx_duou","frame":None},
            renpy.translate_string(buyuan_nvl.name):{"avatar":"phone tx_b","avatar_frame":"phone tx_b","frame":None},
            renpy.translate_string(gilbert.name):{"avatar":"phone tx_gilbert","avatar_frame":"phone tx_gilbert","frame":None},
            renpy.translate_string(fgo.name):{"avatar":"phone tx_fgo","avatar_frame":"phone tx_fgo","frame":None},
            renpy.translate_string(xiquan_nvl.name):{"avatar":"phone tx_xq","avatar_frame":"phone tx_xq","frame":None},
            renpy.translate_string(hinata_nvl.name):{"avatar":"phone tx_hinata","avatar_frame":"phone tx_hinata","frame":None},
            }

# 手机信息事件：
label phonelabel_01:
    $ nvl_mode = "phone" # 先打开手机模式
    show screen qq_totalgroup("青枫动漫社(2000)")
    nvl_narrator "13：22"(interact=False)
    nvl_narrator "你加入了 青枫动漫社 "
    #$$ achievement.grant("first_launch")
    ab "欢迎新人！"
    ffagi "欢迎新人！"
    hachiji "新人新人！"
    beimu "每年这个时候你社都蒸蒸日上"
    beimu "不赖"
    beimu "{image=phone/emoji/nainiumao.png}"
    hachiji "现在还有群友在西操吗"
    doragon "有的兄弟有的"
    doragon "下午还有活动的"
    ab "羡慕能去百团大会的"
    hachiji "@筑梦 豪德，下午过去玩（）"
    xiquan_nvl "【自动发送】 @落鸢 欢迎来到我们青枫大家庭！群文件里可以提前了解分部信息，百团上欢迎来我们摊位看看。"
    ela "自动发送就是好用，有人懂吗（）"
    haru "汐泉都开自动回复了"
    haru "难道说，要出cos？"
    yierli_nvl "不是她，是我要出"
    ffagi "原来是一二里部长"
    ffagi "难怪一上午都没见到你"
    yierli_nvl "毕竟要招新，当然要出啊"
    xiquan_nvl "这次的cosplay很复杂，准备起来很麻烦"
    yierli_nvl "出什么暂时保密，下午你们就知道了"
    wenvil "期待"
    hachiji "期待"
    ela "期待"
    ffagi "期待"
    haru "期待"
    sora "期待"
    nvl clear # 清空nvl界面，释放缓存
    hide screen qq_totalgroup
    #$ nvl_mode = None # 关闭手机模式（养成封闭习惯）
    return

label phonelabel_02:
    $ nvl_mode = "phone"
    show screen qq_totalgroup("青枫动漫社组织部")
    nvl_narrator "你加入了 青枫动漫社活动组织部"
    fgo "还有新人？"
    gilbert "哇，百团最后一天还有新人！"
    fgo "欢迎新人！"
    ffagi "渡鸥部长发力了"
    gilbert "汐泉大人发力了"
    menu(nvl=True):
        "自我介绍一下":
            mc_nvl "大家好，我是组织部新部员，落鸢，"
            mc_nvl "今后请大家多多指教"
            pass
    gilbert "哦，我想起来了"
    gilbert "是今天那个连对二十道题的强人！"
    ffagi "太强了"
    gilbert "太强了"
    buyuan_nvl "太强了"
    xiquan_nvl "太强了"
    buyuan_nvl "所以我们组织部今年招新就结束了？"
    xiquan_nvl "又不是过了百团就不能加组织部"
    xiquan_nvl "以后还会有新人的"
    buyuan_nvl "哦？汐泉姐要继续发力了"
    xiquan_nvl "@全体成员 百团大会到今天就彻底结束了"
    xiquan_nvl "各位部员们辛苦了 今天早点休息"
    xiquan_nvl "后面还有很多大型活动 还需要大家出力呢"
    buyuan_nvl "结束啦！"
    buyuan_nvl "明白"
    buyuan_nvl "忠！诚！"
    nvl clear # 清空nvl界面，释放缓存
    hide screen qq_totalgroup
    $ nvl_mode = None # 关闭手机模式（养成封闭习惯）
    return

label phonemsg_duou01:
    $ nvl_mode = "phone"
    show screen qq_totalgroup("渡鸥")
    nvl_narrator "22:49"(interact=False)
    duou_nvl "抱歉，刚卸完妆，没来得及欢迎一下你"
    mc_nvl "不，没关系的，部长"
    mc_nvl "组织部员都很热情，而且汐泉副部长也来欢迎了"
    mc_nvl "今天一天，部长也累坏了，就不用麻烦你了"
    duou_nvl "确实，今天的确忙坏了"
    duou_nvl "虽说要忙的事情还在后面就是了"
    mc_nvl "另外，渡鸥部长，你今天的cos真的太棒了"
    mc_nvl "你也是cos组成员吗？"
    duou_nvl "当然是"
    duou_nvl "组织部的事务忙不过来，所以就退出cos组了"
    duou_nvl "但现在是cos组的编外人员，活动时也会出cos"
    mc_nvl "组织部的要忙的事原来这么多嘛"
    duou_nvl "也和组织部部长这个职位有关系啦"
    duou_nvl "今天当了一天明日香，不少新人都直接叫我“明日香”，搞得我都反应不过来了"
    duou_nvl "给那么一大群人集邮也很累……还好被风纪委员会赶走了"
    mc_nvl "渡鸥部长既然累了的话就多休息"
    mc_nvl "平常工作的时候也是"
    duou_nvl "嗯。谢谢你"
    duou_nvl "既然当了组织部部长，就要做好部长该做的工作"
    duou_nvl "不过嘛，cosplay的活动，我还是想继续下去"
    mc_nvl "是因为喜欢cos吗？"
    mc_nvl "我觉得渡鸥部长你一定很喜欢cosplay"
    mc_nvl "今天的cos，如果不是非常喜爱cosplay的人，是绝对做不到那么还原的"
    duou_nvl "hhhh让你说中了"
    duou_nvl "今天的cos我的确准备了很长时间，因为我热爱cosplay"
    duou_nvl "人做着自己真正热爱的事，是不会觉得累的。反而会觉得动力源源不断"
    duou_nvl "不过，谢谢你今天捧场，也谢谢你的提醒"
    duou_nvl "青枫动漫社组织部部长，燕渡鸥，欢迎你的加入。"
    duou_nvl "过段时间会有组织部特别会议，要商讨一个大型活动的策划方案"
    mc_nvl "是什么大型活动？"
    duou_nvl "十二月的江城冬日fes"
    duou_nvl "关注群通知，记得准时参加哦！"
    nvl clear # 清空nvl界面，释放缓存
    hide screen qq_totalgroup
    $ nvl_mode = None # 关闭手机模式（养成封闭习惯）
    return

label phonemsg_xiquan01:
    $ nvl_mode = "phone"
    show screen qq_totalgroup("汐泉")
    nvl_narrator "21:32"(interact=False)
    xiquan_nvl "我是青枫动漫社活动组织部副部长，汐泉"
    xiquan_nvl "同学，你是谁呀？"
    menu(nvl=True):
        "我是组织部新部员，落鸢":
            mc_nvl "我是组织部新部员，落鸢"
            pass
        "副部长你不记得我了吗":
            mc_nvl "副部长我们刚刚还一起说过话来着"
            xiquan_nvl "我是说，我是青枫动漫社活动组织部副部长，汐泉"
            xiquan_nvl "同学，你是谁呀？"
            menu(nvl=True):
                "我是组织部新部员，落鸢":
                    mc_nvl "我是组织部新部员，落鸢"
                    pass
    xiquan_nvl "哦~原来你是新部员呀！"
    xiquan_nvl "我还以为你已经忘了自己是组织部部员了呢~"
    xiquan_nvl "所以你既然知道自己是新部员 为什么不来主动加我"
    xiquan_nvl "我猜你也没加渡鸥的联系方式吧"
    mc_nvl "哦不是，渡鸥部长以及加上了"
    xiquan_nvl "？！什么时候的事？"
    mc_nvl "下午的百团，和她一起合了影，要发一下照片所以加上了"
    xiquan_nvl "哦"
    xiquan_nvl "好吧"
    xiquan_nvl "不过活动现场的筹备还是我负责的"
    xiquan_nvl "活动有很多，记得来当苦力噢"
    xiquan_nvl "啊不是"
    xiquan_nvl "刚刚发错了，是参与活动的准备"
    mc_nvl "具体要做些什么呢"
    xiquan_nvl "嗯……挺多的。等活动筹备时"

    mc_nvl "不，不会的"
    mc_nvl "我也是组织部员，加一下副部长的联系方式很有必要"
    xiquan_nvl "那部长的呢"
    xiquan_nvl "哦 想起来了 你俩早就加上了"
    xiquan_nvl "我问你 你加入组织部是因为谁 我还是渡鸥部长"
    mc_nvl "这是……什么意思？"
    xiquan_nvl "就是问你是谁让你决定了要加组织部的"
    xiquan_nvl "少废话 选一个"
    mc_nvl "必须选一个？"
    xiquan_nvl "对 不能有其他答案"
    menu(nvl=True):
        "是你":
            mc_nvl "是你"
            xiquan_nvl "？"
            xiquan_nvl "为什么是我"
            mc_nvl "毕竟是你首先向我推荐组织部的"
            mc_nvl "社员大会上还命令我仔细听组织部的讲演"
            mc_nvl "我几乎是被你拉进组织部的"
            xiquan_nvl "好吧 你还挺机灵的"
            xiquan_nvl "我果然没看错人 你这种最适合的就是组织部"
            pass
        "是渡鸥部长":
            mc_nvl "是渡鸥部长"
            xiquan_nvl "呵"
            xiquan_nvl "猜到了"
            xiquan_nvl "但我难道就没有一点功劳吗"
            xiquan_nvl "到底是谁在满场跑 不遗余力地拉新人"
            xiquan_nvl "你回答我"
            mc_nvl "汐泉姐你的宣传确实非常有力"
            mc_nvl "但自己的选择终究还是自己做出的"
            mc_nvl "加入组织部是我的选择"
            xiquan_nvl "完了 新人的讲话方式已经被渡鸥传染了"
            pass
    xiquan_nvl "我提前说好 渡鸥部长要求很严格的"
    xiquan_nvl "工作迟到一分钟 她能用眼神把你钉在墙上"
    xiquan_nvl "上次fes申请场地 我交表少盖一个章 她让我从头到尾重搞一份"
    xiquan_nvl "她真的是完美主义者 容不下一丁点马虎"
    mc_nvl "我觉得这样很好啊"
    mc_nvl "渡鸥部长工作认真，组织部员们的工作也会认真起来"
    xiquan_nvl "尤其是对我这个副部长 我可是她的重点关注对象"
    xiquan_nvl "所以说 新人你要做好准备 要是工作马虎会被部长训斥嗷"
    mc_nvl "明白，我会认真工作的"
    xiquan_nvl "哎哎 不过嘛 上次我生病 是她帮我代了三天班"
    xiquan_nvl "组织部的工作本来就多 她一人还顶下了部长和副部长的所有工作"
    xiquan_nvl "而且还不让任何人告诉我"
    xiquan_nvl "她就是这样 什么事都默默扛"
    xiquan_nvl "所以不要有压力 包括我和渡鸥在内 组织部的所有人都是一个大家庭"
    mc_nvl "好的，谢谢你告诉我这些"
    xiquan_nvl "哎哎哎 刚才那些话不要告诉渡鸥啊"
    xiquan_nvl "更别告诉别人是我告诉你的"
    xiquan_nvl "不 你干脆什么人都不要告诉"
    xiquan_nvl "要是守口不严小心我捶你"
    nvl clear # 清空nvl界面，释放缓存
    hide screen qq_totalgroup
    $ nvl_mode = None # 关闭手机模式（养成封闭习惯）
    return               

label phonemsg_hinata01:
    $ nvl_mode = "phone"
    show screen qq_totalgroup("日向")
    nvl_narrator "09：13"(interact=False)
    hinata_nvl "早，今天是周末，应该休息吧"(interact=False)
    hinata_nvl "我今天就宅家里看漫画"(interact=False)
    nvl_narrator "12：42"(interact=False)
    hinata_nvl "怎么不回消息"(interact=False)
    hinata_nvl "该不会还没起吧"(interact=False)
    nvl_narrator "13：45"(interact=False)
    hinata_nvl "是真的在忙吗？"(interact=False)
    hinata_nvl "还是在睡午觉？"(interact=False)
    nvl_narrator "15：31"(interact=False)
    hinata_nvl "哇我跟你说，我刚发现一部超赞的小众冷门漫画"(interact=False)
    hinata_nvl "不行，必须狠狠给你安利一下"(interact=False)
    hinata_nvl "总之快回我消息"(interact=False)
    nvl_narrator "17：21"(interact=False)
    hinata_nvl "你今天到底干啥去了，一整天都没动静"(interact=False)
    hinata_nvl "大学周末难不成要没收手机？"(interact=False)
    nvl_narrator "18：25"(interact=False)
    hinata_nvl "在不在在不在在不在在不在"(interact=False)
    nvl_narrator "19：37"(interact=False)
    hinata_nvl "{image=phone/emoji/shitsubo.png}"(interact=False)
    mc_nvl "抱歉，日向，今天一直忙到现在"
    hinata_nvl "呦，我们的大忙人终于有空回复消息了"
    hinata_nvl "你白天都忙什么江山社稷的大事呢"
    mc_nvl "也没什么"
    mc_nvl "今天我去参加了我们学校的百团大会"
    hinata_nvl "百团大会？是什么对抗演习吗"
    mc_nvl "不是。是社团的招新大会。所有社团都会一起在操场上招收新人，"
    mc_nvl "还有表演，互动，路演之类的"
    hinata_nvl "羡慕大学生"
    hinata_nvl "为什么我们学校没有这些"
    hinata_nvl "{image=phone/emoji/cry.png}"
    mc_nvl "你还是高中生，等你上了大学也会有这些的"
    hinata_nvl "那有动漫社吗"
    mc_nvl "当然有啊，动漫社活动可丰富了"
    mc_nvl "答题抽奖，轻音部路演，会场还有coser"
    mc_nvl "还有超级多的分部"
    hinata_nvl "{image=phone/emoji/wao.png}"
    hinata_nvl "你那是什么神仙学校，活动这么丰富"
    hinata_nvl "叫什么来着，新熊屋大学？"
    mc_nvl "新屋熊大学"
    hinata_nvl "哦哦，对，新屋熊大学"
    mc_nvl "说起来，你今年也高三了吧"
    mc_nvl "有自己心仪的大学吗"
    hinata_nvl "别吵，我有我的打算"
    mc_nvl "高三了还抱着手机玩吗"
    hinata_nvl "你怎么跟我妈一样教训起我来了"
    hinata_nvl "都说了我有我的打算"
    mc_nvl "那好吧"
    mc_nvl "不过，高三还是注意休息"
    mc_nvl "我先睡了，晚安"
    hinata_nvl "嗯嗯。晚安哦"
    hinata_nvl "{image=phone/emoji/oyasumi.png}"
    nvl clear # 清空nvl界面，释放缓存
    hide screen qq_totalgroup
    $ nvl_mode = None # 关闭手机模式（养成封闭习惯）
    return         



# C2a - 第二章第一节的消息正文（视觉制作稿，追加区块）
# 标题和名片读取当前个签或群公告。新角色只服务于 C2a，不触发 Phone_SendSound/ReceiveSound。
# 括号中的群表情名称按原稿显示为文字；缺少一一对应的表情包，不猜测图片路径。
# 北谣/部员的专属头像缺失，暂用工程已有 phone tx_b 通用占位。
# 同一会话中由旁白隔开的聊天，按会话保存文本，并以 interact=False 回填。
# 每次打开/关闭都保存并恢复玩家身份、头像表、NVL 模式与通讯录状态。

default c2a_phone_history = {}
default c2a_phone_key = None
default c2a_phone_snapshot = None

init -1 python:
    def _c2a_record_message(event, interact=True, speaker=None, what=None, **kwargs):
        # 仅记录本轮可点击消息；历史预填不重复记录，也没有音效回调。
        if event == "end" and interact and speaker and what is not None and c2a_phone_key:
            c2a_phone_history.setdefault(c2a_phone_key, []).append((speaker, what))

define c2a_msg_mc = Character("落鸢", kind=nvl, callback=_c2a_record_message, cb_speaker="mc")
define c2a_msg_quan = Character("观梦泉", kind=nvl, callback=_c2a_record_message, cb_speaker="quan")
define c2a_msg_xiquan = Character("汐泉", kind=nvl, callback=_c2a_record_message, cb_speaker="xiquan")
define c2a_msg_yierli = Character("独偶一二里", kind=nvl, callback=_c2a_record_message, cb_speaker="yierli")
define c2a_msg_duou = Character("渡鸥", kind=nvl, callback=_c2a_record_message, cb_speaker="duou")
define c2a_msg_beiyao = Character("北谣", kind=nvl, callback=_c2a_record_message, cb_speaker="beiyao")
define c2a_msg_member = Character("部员", kind=nvl, callback=_c2a_record_message, cb_speaker="member")
define c2a_msg_members = Character("部员*N", kind=nvl, callback=_c2a_record_message, cb_speaker="members")

define c2a_phone_characters = {
    "mc": c2a_msg_mc,
    "quan": c2a_msg_quan,
    "xiquan": c2a_msg_xiquan,
    "yierli": c2a_msg_yierli,
    "duou": c2a_msg_duou,
    "beiyao": c2a_msg_beiyao,
    "member": c2a_msg_member,
    "members": c2a_msg_members,
}

define c2a_phone_avatar_overrides = {
    "落鸢": {"avatar": "phone tx_own", "avatar_frame": "alphaimage", "frame": None},
    "观梦泉": {"avatar": "phone tx_xq", "avatar_frame": "alphaimage", "frame": None},
    "汐泉": {"avatar": "phone tx_xq", "avatar_frame": "alphaimage", "frame": None},
    "独偶一二里": {"avatar": "phone tx_duou", "avatar_frame": "alphaimage", "frame": None},
    "渡鸥": {"avatar": "phone tx_duou", "avatar_frame": "alphaimage", "frame": None},
    "北谣": {"avatar": "phone tx_b", "avatar_frame": "alphaimage", "frame": None},
    "部员": {"avatar": "phone tx_b", "avatar_frame": "alphaimage", "frame": None},
    "部员*N": {"avatar": "phone tx_b", "avatar_frame": "alphaimage", "frame": None},
}

label c2a_phone_open(key, title, intro=None, pov="mc"):
    # 不 scene，不清背景/立绘；聊天只叠加在当前视觉场景上。
    $ c2a_phone_snapshot = (nvl_mode, phone_player_name, phone_avatars, contact_open_key, contact_reading_key)
    $ c2a_phone_key = key
    $ phone_player_name = c2a_msg_duou.name if pov == "duou" else c2a_msg_mc.name
    $ phone_avatars = dict(phone_avatars)
    $ phone_avatars.update(c2a_phone_avatar_overrides)
    $ contact_open_key = None
    $ contact_reading_key = None
    $ nvl_mode = "phone"
    nvl clear
    show screen qq_totalgroup(title, intro)
    python:
        for _c2a_speaker, _c2a_text in c2a_phone_history.get(key, []):
            renpy.say(c2a_phone_characters[_c2a_speaker], _c2a_text, interact=False)
    return

label c2a_phone_close:
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    if c2a_phone_snapshot is not None:
        $ nvl_mode, phone_player_name, phone_avatars, contact_open_key, contact_reading_key = c2a_phone_snapshot
    $ c2a_phone_key = None
    $ c2a_phone_snapshot = None
    with Dissolve(0.2)
    return


# 11月7日

label phonelabel_c2a_welcome:
    call c2a_phone_open("organization", "青枫动漫社组织部", pov="mc") from _call_c2a_phone_open
    # word: p_52e31df9; node: c2a_p_52e31df9
    c2a_msg_quan "哦耶，今天招新大成功！都是本副部的功劳（得意）"
    # word: p_1a5289ca; node: c2a_p_1a5289ca
    c2a_msg_members "泉姐小小身体，大大能量！"
    # word: p_73643082; node: c2a_p_73643082
    c2a_msg_quan "喂！我警告你们适可而止..."
    # word: p_1f75fb88; node: c2a_p_1f75fb88
    c2a_msg_duou "今天招新组织部来了很多新人，大家欢迎新人！"
    # word: p_431ffd9a; node: c2a_p_431ffd9a
    c2a_msg_member "欢迎新人！"
    # word: p_22116553; node: c2a_p_22116553
    c2a_msg_member "欢迎新人喵！"
    # word: p_2c29cc9f; node: c2a_p_2c29cc9f
    c2a_msg_member "（我们这是猪咪交流群）"
    # word: p_2cdef468; node: c2a_p_2cdef468
    c2a_msg_mc "大家好！（可爱）"
    # word: p_701d851a; node: c2a_p_701d851a
    c2a_msg_member "进来了就得干活，汐泉姐快安排工作"
    # word: p_7b54129b; node: c2a_p_7b54129b
    c2a_msg_member "（我去不早说）"
    # word: p_00810cf8; node: c2a_p_00810cf8
    c2a_msg_mc "真的假的，这么快吗？"
    # word: p_3f22d057; node: c2a_p_3f22d057
    c2a_msg_quan "桀桀桀，现在才知道是不是太晚了...(小恶魔）"
    # word: p_617a88d6; node: c2a_p_617a88d6
    c2a_msg_duou "新人们可以先看一下群文件，了解一下我们组织部平时的工作和流程，分配工作什么的，暂时还不急。"
    # word: p_2f6f3e25; node: c2a_p_2f6f3e25
    c2a_msg_duou "至于观梦泉，看我的私信，有事情和你商量。"
    # word: p_6daf702d; node: c2a_p_6daf702d
    c2a_msg_xiquan "（怎么会这样）"
    call c2a_phone_close from _call_c2a_phone_close
    return

label phonelabel_c2a_notice:
    $ contact_set_announcement("qun_zuzhibu", "嘉年华升级方案讨论")
    call c2a_phone_open("organization", "青枫动漫社组织部", pov="mc") from _call_c2a_phone_open_1
    # word: p_52b9adec; node: c2a_p_52b9adec
    c2a_msg_quan "@全体成员 超级超级大活要来了哦！（大的要来了）"
    # word: p_7ddb2770; node: c2a_p_7ddb2770
    c2a_msg_members "难道说？"
    # word: p_2301a2b9; node: c2a_p_2301a2b9
    c2a_msg_duou "今年的嘉年华可能要迎来一个全面升级，活动种类会更加丰富。因为没有经验，需要多多收集大家的意见。明天晚上七点我们会在活动室开个线下会议，讨论嘉年华的升级方案，感兴趣的都可以来！"
    # word: p_39e15035; node: c2a_p_39e15035
    c2a_msg_members "收到！"
    # word: p_39302fbb; node: c2a_p_39302fbb
    c2a_msg_mc "收到！"
    call c2a_phone_close from _call_c2a_phone_close_1
    return


# 11月9日

label phonemsg_c2a_first_contact:
    call c2a_phone_open("beiyao", "北谣", pov="mc") from _call_c2a_phone_open_2
    # 原稿建议敬礼或红花。暂无对应表情图，沿用文字表情。
    # word: p_1fda176f; node: c2a_p_1fda176f
    c2a_msg_mc "学长好！我是组织部的落鸢，这次由我来和你对接手书项目，因为是新人，所以可能会有不太了解的地方。总之，请多多指教！（敬礼）"
    # word: p_7c43a52b; node: c2a_p_7c43a52b
    c2a_msg_mc "我之前看过风小芩的视频，真的非常有意思，学长你们好厉害！"
    # word: p_28022df3; node: c2a_p_28022df3
    c2a_msg_mc "问一下咱们的手书现在准备得怎么样了？有什么需要我帮忙的都可以说！"
    # word: p_712c2be1; node: c2a_p_712c2be1
    c2a_msg_mc "什么时候方便都可以，我这边不急的！学长辛苦啦！"
    call c2a_phone_close from _call_c2a_phone_close_2
    return

label phonemsg_c2a_follow_up:
    call c2a_phone_open("beiyao", "北谣", pov="mc") from _call_c2a_phone_open_3
    # word: p_7b2f0821; node: c2a_p_7b2f0821
    c2a_msg_mc "学长如果现在不方便也没关系！等你有时间再回我就好！"
    call c2a_phone_close from _call_c2a_phone_close_3
    return

label phonemsg_c2a_duou_help:
    call c2a_phone_open("duou", "渡鸥", pov="mc") from _call_c2a_phone_open_4
    # word: p_79dc419f; node: c2a_p_79dc419f
    c2a_msg_duou "落鸢，手书对接情况怎么样？有困难可以说。"
    # word: p_592a7cb7; node: c2a_p_592a7cb7
    c2a_msg_mc "对不起学姐，呃，还没有进展。"
    # word: p_098afdbe; node: c2a_p_098afdbe
    c2a_msg_duou "怎么了？是风芩组那边进度有问题，还是他们的方案你觉得有问题？"
    # word: p_1a8e13c8; node: c2a_p_1a8e13c8
    c2a_msg_mc "学长还没回复。可能是我的表达有问题，我再问一下。"
    # word: p_5ed192fe; node: c2a_p_5ed192fe
    c2a_msg_duou "先别急着发。你现在有空吗？我正好在活动室楼下，过来聊聊吧。"
    call c2a_phone_close from _call_c2a_phone_close_4
    return

label phonemsg_c2a_clear_request:
    call c2a_phone_open("beiyao", "北谣", pov="mc") from _call_c2a_phone_open_5
    # word: p_1c3592de; node: c2a_p_1c3592de
    c2a_msg_mc "北谣学长，补充一下这次对接的事项：组织部周五要汇总初步进度，想确认手书目前的制作阶段、预计分镜时间，以及需要我们提供的素材。"
    # word: p_0cbb334a; node: c2a_p_0cbb334a
    c2a_msg_mc "明晚八点左右方便聊十分钟吗？如果觉得不合适，我们也可以商量其他方便的时间和方式。"
    call c2a_phone_close from _call_c2a_phone_close_5
    return

label phonemsg_c2a_duou_reminder:
    call c2a_phone_open("duou_beiyao", "北谣", pov="duou") from _call_c2a_phone_open_6
    # 原稿此处称呼写作“北遥”，保留消息原文。
    # word: p_77663592; node: c2a_p_77663592
    c2a_msg_duou "北遥，有空看直播，有没有空处理一下工作？"
    # word: p_6fd45937; node: c2a_p_6fd45937
    c2a_msg_beiyao "在的在的，怎么了？"
    # word: p_6b89531f; node: c2a_p_6b89531f
    c2a_msg_duou "我们组的新人今天找过你，等你回复等了一天。"
    # word: p_04713120; node: c2a_p_04713120
    c2a_msg_beiyao "啊，这个啊……"
    # 续上条北谣的消息。
    # word: p_5d70f0a4; node: c2a_p_5d70f0a4
    c2a_msg_beiyao "我中午才睡醒，下午在弄文件。"
    # 续上条北谣的消息。
    # word: p_2280e137; node: c2a_p_2280e137
    c2a_msg_beiyao "本来想着吃完饭再回，后来点开塔菲直播就忘了。"
    # word: p_2c14950e; node: c2a_p_2c14950e
    c2a_msg_duou "（我就知道）"
    # word: p_59c61a2f; node: c2a_p_59c61a2f
    c2a_msg_beiyao "我的错我的错。新人消息有点长，我当时想等有空认真看，结果……"
    # word: p_3d918c68; node: c2a_p_3d918c68
    c2a_msg_duou "记得给人家道歉，你上来就给工作热情高涨的新人泼了盆冷水。"
    # word: p_7eef8d38; node: c2a_p_7eef8d38
    c2a_msg_beiyao "明白明白，我马上去道歉，保证稳稳地接住他……"
    # word: p_59d4713d; node: c2a_p_59d4713d
    c2a_msg_duou "正常沟通。"
    # word: p_0db4cf28; node: c2a_p_0db4cf28
    c2a_msg_beiyao "收到。"
    call c2a_phone_close from _call_c2a_phone_close_6
    return

label phonemsg_c2a_beiyao_reply:
    call c2a_phone_open("beiyao", "北谣", pov="mc") from _call_c2a_phone_open_7
    # word: p_13df0a10; node: c2a_p_13df0a10
    c2a_msg_beiyao "落鸢同学，实在不好意思！下午忙着弄文件没顾上看，后来又耽搁了，害得你等了我那么久。（不好意思）"
    # word: p_60ab2b01; node: c2a_p_60ab2b01
    c2a_msg_beiyao "明晚八点可以。手书现在有大致内容，还没排完分镜，活动照片的原图可能要麻烦你帮忙找一下。"
    # word: p_05c3b29e; node: c2a_p_05c3b29e
    c2a_msg_beiyao "我把缺的列出来，明天一起说。让你久等了，实在抱歉。"
    # word: p_715b6dd7; node: c2a_p_715b6dd7
    c2a_msg_mc "好的，明晚八点。素材清单发我就行。"
    call c2a_phone_close from _call_c2a_phone_close_7
    return


# 11月10日

label phonemsg_c2a_duou_goodnight:
    call c2a_phone_open("duou", "渡鸥", pov="mc") from _call_c2a_phone_open_8
    # word: p_080ed69f; node: c2a_p_080ed69f
    c2a_msg_duou "晚上的工作怎么样，进展还顺利吗？"
    # word: p_68b47619; node: c2a_p_68b47619
    c2a_msg_mc "嗯，挺顺利的。有关手书的具体进展和需要的素材我已经在整理了，打包好就发到组织部群里。"
    # word: p_665a9e22; node: c2a_p_665a9e22
    c2a_msg_duou "那就好，辛苦啦！（辛苦了）"
    # word: p_70e4a3a9; node: c2a_p_70e4a3a9
    c2a_msg_mc "没事没事，倒是麻烦学姐了，还来问问我这边的情况。"
    # word: p_7674b6dc; node: c2a_p_7674b6dc
    c2a_msg_duou "我刚好今天晚上不忙，想起来你昨天和syby约的今晚8点，所以就来问问你。"
    # word: p_3200f924; node: c2a_p_3200f924
    c2a_msg_duou "之前的事你也别放在心上，我已经问过syby了，是他自己忙不过来，不是你的问题。（打气）"
    # word: p_7e016fea; node: c2a_p_7e016fea
    c2a_msg_mc "嗯，谢谢学姐。"
    # word: p_061ec944; node: c2a_p_061ec944
    c2a_msg_duou "所有人都会犯错，毕竟每个人都曾是新人。"
    # word: p_79a51b91; node: c2a_p_79a51b91
    c2a_msg_duou "我和其他部长，包括社长他们，都在工作中出过问题，急得团团转呢。"
    # word: p_2eb9d962; node: c2a_p_2eb9d962
    c2a_msg_duou "不要急着把责任都揽到自己身上。"
    # 续上条渡鸥的消息。
    # word: p_153abe56; node: c2a_p_153abe56
    c2a_msg_duou "和大家一起查明原因，纠正错误，得到成长，这才是最重要的。"
    # word: p_6f07be51; node: c2a_p_6f07be51
    c2a_msg_mc "渡鸥姐……"
    # word: p_14a4e821; node: c2a_p_14a4e821
    c2a_msg_duou "当然，下次遇到问题的话，可以直接来找我。"
    # word: p_229e1ba8; node: c2a_p_229e1ba8
    c2a_msg_mc "嗯，好的学姐。"
    # word: p_574697db; node: c2a_p_574697db
    c2a_msg_duou "嗯嗯，时候也不早了，早点休息，晚安。"
    # word: p_3b379564; node: c2a_p_3b379564
    c2a_msg_mc "晚安，学姐。"
    call c2a_phone_close from _call_c2a_phone_close_8
    return


# 11月13日

label phonemsg_c2a_report:
    call c2a_phone_open("duou", "渡鸥", pov="mc") from _call_c2a_phone_open_9
    # word: p_4e1129ca; node: c2a_p_4e1129ca
    c2a_msg_mc "学姐，目前有关风小芩手书节目的全部情况，都汇总在这里了。"
    # word: p_488d03d8; node: c2a_p_488d03d8
    c2a_msg_duou "辛苦啦，后续也麻烦你继续和风芩组那边对接了，落鸢。"
    # word: p_67df68d4; node: c2a_p_67df68d4
    c2a_msg_mc "好的，学姐。"
    # word: p_7479260f; node: c2a_p_7479260f
    c2a_msg_mc "另外，还有一件事。因为绘画组那边原画出的比较慢，所以12月份初审的时候可能来不及做好。我和学长商量的是，那一个片段就先放着，做好了再拿去审。"
    # word: p_50a32000; node: c2a_p_50a32000
    c2a_msg_duou "可以，这样也不耽误初审。"
    # word: p_57ecd29f; node: c2a_p_57ecd29f
    c2a_msg_mc "不过，这种事是不是应该先问你，学姐。"
    # word: p_27e2be45; node: c2a_p_27e2be45
    c2a_msg_duou "这种安排你们可以机动的范围里。你已经确认过，也告诉我了，没问题。"
    # word: p_7cfe5d71; node: c2a_p_7cfe5d71
    c2a_msg_duou "不用把每个小勾都交给我来画啦，学姐也是大忙人欸。（无奈扶额）"
    call c2a_phone_close from _call_c2a_phone_close_9
    return

label phonemsg_c2a_report_end:
    call c2a_phone_open("duou", "渡鸥", pov="mc") from _call_c2a_phone_open_10
    # word: p_259a235a; node: c2a_p_259a235a
    c2a_msg_mc "明白。那之后有影响整体安排的，我再来找学姐。"
    # word: p_63a486c3; node: c2a_p_63a486c3
    c2a_msg_duou "好。"
    call c2a_phone_close from _call_c2a_phone_close_10
    return


# C2b · 萌歌会。消息只在本节追加，沿用 contact_record；所有角色都不触发音效或配音。
# 临时会话先写入同一个 wenzhu 键，等剧本点通过后再把她加入 contact_list。
# 小号只读写独立的 hinata_alt；不与旧的日向会话交叉回填。
define c2b_msg_me = Character("落鸢", kind=nvl)
define c2b_msg_duou = Character("渡鸥", kind=nvl)
define c2b_msg_wz = Character("文竹", kind=nvl)
define c2b_msg_quan = Character("观梦泉", kind=nvl)
define c2b_msg_bang = Character("邦邦", kind=nvl)
define c2b_msg_a = Character("网友A", kind=nvl)
define c2b_msg_hinata = Character("小野寺日向", kind=nvl)
# TODO 缺失 · 临时替代：原稿的图片、表情用本节的图示和现有表情代替，正文照录。
define c2b_msg_burst = Character("观梦泉", kind=nvl, what_suffix="\n{image=phone/emoji/wao.png} {image=phone/emoji/nainiumao.png} {image=phone/emoji/wao.png}")
define c2b_msg_sad = Character("邦邦", kind=nvl, what_suffix=" {image=phone/emoji/cry.png}")
define c2b_msg_photo = Character("文竹", kind=nvl, what_suffix="\n{a=c2bpic:c2b_sunset}{image=c2b_sunset_thumb}{/a}")
define c2b_msg_pleased = Character("网友A", kind=nvl, what_suffix=" {image=c2b_pleased}")
define c2b_msg_excited = Character("小野寺日向", kind=nvl, what_suffix=" {image=phone/emoji/wao.png}")
define c2b_msg_tease = Character("小野寺日向", kind=nvl, what_suffix=" {image=c2b_tease}")
define c2b_msg_pout = Character("小野寺日向", kind=nvl, what_suffix=" {image=c2b_pout}")

init python:
    def c2b_prepare_contacts(after_class=False):
        # 从任一日期单独进入时只补既有关系，不虚构聊天正文。
        for who in ("duou", "xiquan", "qun_qingfeng", "qun_zuzhibu", "beiyao"):
            if who not in contact_list:
                contact_add_friend(who)
        group = contact_registry["qun_qingfeng"]
        group["members"] = list(group["members"])
        for name in ("文竹", "邦邦"):
            if name not in group["members"]:
                group["members"].append(name)
        contact_registry.setdefault("wenzhu", dict(name="文竹", kind="contact", avatar="phone tx_b", members=["落鸢", "文竹"]))
        if after_class:
            contact_add_friend("wenzhu")

    def c2b_session(key, stamp=None):
        # 动态作用域覆盖当前聊天 label，return 后自动恢复剧情原先的 NVL 与手机身份。
        if key == "hinata_alt":
            contact_registry.setdefault(key, dict(name="小野寺日向", kind="contact",
                avatar="phone tx_hinata", members=["网友A", "小野寺日向"]))
        renpy.dynamic(nvl_mode="phone", phone_player_name="网友A" if key == "hinata_alt" else mc_nvl.name,
                      contact_story_key=key, contact_prefilling=False, c2a_phone_key=None)
        if stamp and (None, stamp) not in contact_history.get(key, ()):
            contact_archive(key, None, stamp)

    def c2b_attachment(key, sender, image):
        # 只接收脚本中实际收发的图片；草稿、回忆、独白均不经过此处。
        body = "{image=" + image + "}"
        larger = {"c2b_line_thumb": "c2b_line_sheet", "c2b_base_thumb": "c2b_base_sheet"}.get(image)
        if larger:
            body = "{a=c2bpic:" + larger + "}" + body + "{/a}"
        contact_archive(key, sender, body)

    def c2b_zoom_media(target):
        if target in ("c2b_line_sheet", "c2b_base_sheet", "c2b_sunset"):
            renpy.show_screen("phone_cg", phonecg=target)
            renpy.restart_interaction()

    config.hyperlink_handlers["c2bpic"] = c2b_zoom_media

label c2b_prefill:
    # 只读回填，日期和图片占一次归档、零次点击。旧行不进入全局历史第二遍。
    $ renpy.dynamic(contact_prefilling=True, _history=False)
    $ renpy.dynamic("_c2b_who", "_c2b_what")
    nvl clear
    python:
        for _c2b_who, _c2b_what in contact_history.get(contact_story_key, ()):
            renpy.say(Character(_c2b_who, kind=nvl), _c2b_what, interact=False)
    return


# 渡鸥交办海报
label phonemsg_c2b_0227_offer:
    $ c2b_session("duou", "2月27日")
    call c2b_prefill from c2b_filled_0227_offer
    show screen qq_totalgroup("渡鸥")
    # word: p_10617a50; node: c2b_p_10617a50
    c2b_msg_duou "落鸢，下午有空吗？"
    # word: p_4c77dbe1; node: c2b_p_4c77dbe1
    c2b_msg_me "有什么工作？"
    # word: p_76bd8d30; node: c2b_p_76bd8d30
    c2b_msg_duou "萌歌会的海报需要和绘画组对接一下。邦邦把尺寸和内容要求发给负责的同学了，但还需要我们去跟进进度并最终评估。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 确认绘画组负责人
label phonemsg_c2b_0227_artist:
    $ c2b_session("duou")
    call c2b_prefill from c2b_filled_0227_artist
    show screen qq_totalgroup("渡鸥")
    # word: p_73afbce4; node: c2b_p_73afbce4
    c2b_msg_me "海报的负责同学是谁？"
    # word: p_4b7b8c5a; node: c2b_p_4b7b8c5a
    c2b_msg_duou "文竹，和你一样，是上学期加入的新人。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 体育课前的叮嘱
label phonemsg_c2b_0227_class:
    $ c2b_session("duou")
    call c2b_prefill from c2b_filled_0227_class
    show screen qq_totalgroup("渡鸥")
    # word: p_72e99b35; node: c2b_p_72e99b35
    c2b_msg_me "好，我先和她约个时间。"
    # word: p_775fae61; node: c2b_p_775fae61
    c2b_msg_duou "你今天不是有体育课吗？"
    # word: p_3cbd8f58; node: c2b_p_3cbd8f58
    c2b_msg_me "我先上课，休息的时候再看。"
    # word: p_26923192; node: c2b_p_26923192
    c2b_msg_duou "那好，注意不要影响你的课程。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 文竹 · 临时会话
label phonemsg_c2b_0227_temp:
    $ c2b_session("wenzhu", "2月27日")
    call c2b_prefill from c2b_filled_0227_temp
    show screen qq_totalgroup("文竹")
    # word: p_15527ae0; node: c2b_p_15527ae0
    c2b_msg_me "文竹同学，你好，我是组织部的落鸢。这次来跟进萌歌会的主海报进度，尺寸和时间安排你都收到了吗？"
    # word: p_0290f4ef; node: c2b_p_0290f4ef
    c2b_msg_wz "收到了。落鸢同学，好久没见。"
    # word: p_3dc27f19; node: c2b_p_3dc27f19
    c2b_msg_me "嗯，好久不见。我下午上体育课，课后方便的话，想和你确认一下草稿。"
    # word: p_7b563e7e; node: c2b_p_7b563e7e
    c2b_msg_wz "我现在也在上体育课，顺便改一改海报的草稿。"
    # word: p_7bd4738f; node: c2b_p_7bd4738f
    c2b_msg_me "你在哪里上体育课？"
    # word: p_23ad7f97; node: c2b_p_23ad7f97
    c2b_msg_wz "在西操场。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 看台旁的树荫
label phonemsg_c2b_0227_seat:
    $ c2b_session("wenzhu")
    call c2b_prefill from c2b_filled_0227_seat
    show screen qq_totalgroup("文竹")
    # word: p_08e22286; node: c2b_p_08e22286
    c2b_msg_me "我也在西操场。你大概在哪个位置？"
    # word: p_684e4707; node: c2b_p_684e4707
    c2b_msg_wz "看台旁边的树荫下面，我今天穿着浅灰色的外套。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 抱画笔的小人
label phonemsg_c2b_0227_brush:
    $ c2b_session("wenzhu")
    call c2b_prefill from c2b_filled_0227_brush
    show screen qq_totalgroup("文竹")
    # word: p_5cef14f6; node: c2b_p_5cef14f6
    c2b_msg_me "这是你自己画的吗？"
    # word: p_5f5f4fd0; node: c2b_p_5f5f4fd0
    c2b_msg_wz "是邦邦学长画的，学长说，绘画组要自给自足。"
    # word: p_5a945a4e; node: c2b_p_5a945a4e
    c2b_msg_me "难怪汐泉学姐总去找你们要表情包。"
    # word: p_2fff1654; node: c2b_p_2fff1654
    c2b_msg_wz "她想要会动的。这个......暂时还没有。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 文字和伸出来的手
label phonemsg_c2b_0303_line:
    $ c2b_session("wenzhu", "3月3日")
    # ¶172：先显示可点开的缩略图，放大后能看见标题下的日期压住手。
    $ c2b_attachment("wenzhu", "文竹", "c2b_line_thumb")
    call c2b_prefill from c2b_filled_0303_line
    show screen qq_totalgroup("文竹")
    # word: p_065a0d63; node: c2b_p_065a0d63
    c2b_msg_wz "今天把人物的线稿改好了，帮我看一下文字会挡住手吗？"

    # word: p_1acaee66 · 差分 （先弹出一张线稿缩略图，点开后能看到日期压住了风小芩伸出来的手）
    # word: p_4455c860; node: c2b_p_4455c860
    c2b_msg_me "这边的日期挪低一点应该就好。等我把场地的正式名称也确认一下，一起发给你。"
    # word: p_17b3e045; node: c2b_p_17b3e045
    c2b_msg_wz "好。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 底色与校医院
label phonemsg_c2b_0307_base:
    $ c2b_session("wenzhu", "3月7日 晚")
    $ c2b_attachment("wenzhu", "文竹", "c2b_base_thumb")
    call c2b_prefill from c2b_filled_0307_base
    show screen qq_totalgroup("文竹")
    # word: p_79601f14; node: c2b_p_79601f14
    c2b_msg_wz "底色上完了，今晚大概只能画到这里。"
    # word: p_201a961a; node: c2b_p_201a961a
    c2b_msg_me "没事没事，来得及的，按我们约好的时间就行。"
    # word: p_08b2bf2b; node: c2b_p_08b2bf2b
    c2b_msg_wz "今天去了趟校医院，回来得比较晚。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 早点休息
label phonemsg_c2b_0307_rest:
    $ c2b_session("wenzhu")
    call c2b_prefill from c2b_filled_0307_rest
    show screen qq_totalgroup("文竹")
    # word: p_66c10297; node: c2b_p_66c10297
    c2b_msg_me "那今天早点休息吧。要调整进度的话告诉我，我去和渡鸥学姐汇报确认。"
    # word: p_572df7af; node: c2b_p_572df7af
    c2b_msg_wz "不用调整的，已经画到计划这里了。"
    # word: p_00170b5f; node: c2b_p_00170b5f
    c2b_msg_wz "不过，谢谢。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 两千四
label phonemsg_c2b_0312_run:
    $ c2b_session("wenzhu", "3月12日")
    call c2b_prefill from c2b_filled_0312_run
    show screen qq_totalgroup("文竹")
    # word: p_79be2e79; node: c2b_p_79be2e79
    c2b_msg_wz "今天画完得比较早。你们体育课还要测两千四吗？"
    # word: p_3ff27cab; node: c2b_p_3ff27cab
    c2b_msg_me "是。"
    # word: p_184dbe46; node: c2b_p_184dbe46
    c2b_msg_wz "那，辛苦了。（献花）"
    # word: p_735513e9; node: c2b_p_735513e9
    c2b_msg_me "你这句怎么有一种提前送别的感觉。"
    # word: p_39640f12; node: c2b_p_39640f12
    c2b_msg_wz "没有！"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 收到海报初版
label phonemsg_c2b_0322_first:
    $ c2b_session("wenzhu", "3月22日")
    $ c2b_attachment("wenzhu", "文竹", "c2b_first_thumb")
    call c2b_prefill from c2b_filled_0322_first
    show screen qq_totalgroup("文竹")
    # word: p_0dfc6034; node: c2b_p_0dfc6034
    c2b_msg_wz "这样可以吗？（询问）"
    # word: p_489dbf2f; node: c2b_p_489dbf2f
    c2b_msg_me "太可以了！"
    # word: p_24ed2e6d; node: c2b_p_24ed2e6d
    c2b_msg_wz "邦邦学长说，海报需要有吸引力。"
    # word: p_29233ac4; node: c2b_p_29233ac4
    c2b_msg_me "这个吸引力已经超额完成了。"
    # word: p_0e86d6a9; node: c2b_p_0e86d6a9
    c2b_msg_wz "真的？"
    # word: p_0ce929ed; node: c2b_p_0ce929ed
    c2b_msg_me "我现在就想去问打印店能不能把它尽快打印出来。"
    # word: p_22efc216; node: c2b_p_22efc216
    c2b_msg_wz "嗯。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 谢谢你喜欢
label phonemsg_c2b_0322_thanks:
    $ c2b_session("wenzhu")
    call c2b_prefill from c2b_filled_0322_thanks
    show screen qq_totalgroup("文竹")
    # word: p_6684f004; node: c2b_p_6684f004
    c2b_msg_wz "谢谢你喜欢。（比心）"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 收下夸奖
label phonemsg_c2b_0322_praise:
    $ c2b_session("wenzhu")
    call c2b_prefill from c2b_filled_0322_praise
    show screen qq_totalgroup("文竹")
    # word: p_64b593c3; node: c2b_p_64b593c3
    c2b_msg_me "应该是大家谢谢你才对，你给青枫提供了很棒的作品。这就是很重要的工作了。"
    # word: p_29b33e0d; node: c2b_p_29b33e0d
    c2b_msg_wz "嗯......组织部的工作，也很重要。"
    # word: p_7bd5f1f4; node: c2b_p_7bd5f1f4
    c2b_msg_me "你是在夸我们吗？"
    # word: p_108faa79; node: c2b_p_108faa79
    c2b_msg_wz "嗯，是的。"
    # word: p_0107e8ed; node: c2b_p_0107e8ed
    c2b_msg_me "那我就替组织部的大家收下了。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 圈出需要改动的地方
label phonemsg_c2b_0322_marks:
    $ c2b_session("wenzhu")
    $ c2b_attachment("wenzhu", "落鸢", "c2b_marked_thumb")
    call c2b_prefill from c2b_filled_0322_marks
    show screen qq_totalgroup("文竹")
    # word: p_5bc1057f; node: c2b_p_5bc1057f
    c2b_msg_me "画面很好，不过下面的信息需要调整一下。"
    # word: p_000f3da9; node: c2b_p_000f3da9
    c2b_msg_wz "嗯，我试着把下方留白拉大一点。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 青枫群 · 海报通过
label phonemsg_c2b_0322_group:
    $ c2b_session("qun_qingfeng", "3月22日")
    call c2b_prefill from c2b_filled_0322_group
    show screen qq_totalgroup("青枫动漫社(2000)")
    # word: p_32b29818; node: c2b_p_32b29818
    c2b_msg_burst "（发了一连串浮夸的表情）"
    # word: p_7cc3c14c; node: c2b_p_7cc3c14c
    c2b_msg_quan "文竹！这张海报也太漂亮了吧！"
    # word: p_272a5b86; node: c2b_p_272a5b86
    c2b_msg_wz "谢谢汐泉学姐......"
    # word: p_38f0e806; node: c2b_p_38f0e806
    c2b_msg_quan "这是什么，春天的精灵，艺术的女神？哦，原来是青枫动漫社的社娘！"
    # word: p_689628af; node: c2b_p_689628af
    c2b_msg_bang "确实很不错呢，文竹果然很有功底。"
    # word: p_11ca379d; node: c2b_p_11ca379d
    c2b_msg_quan "你的词汇好贫乏！"
    # word: p_2e416194; node: c2b_p_2e416194
    c2b_msg_sad "（委屈的表情）"
    # word: p_46106779; node: c2b_p_46106779
    c2b_msg_duou "海报效果很好，辛苦了，文竹。萌歌会那天，我们会把它放在展区的中央位置，让大家都看到（竖大拇指）"
    # word: p_28ae8e36; node: c2b_p_28ae8e36
    c2b_msg_wz "嗯......谢谢学姐。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 打样与晚霞
label phonemsg_c2b_0409_sunset:
    $ c2b_session("wenzhu", "4月9日 晚")
    $ c2b_attachment("wenzhu", "文竹", "c2b_final_thumb")
    call c2b_prefill from c2b_filled_0409_sunset
    show screen qq_totalgroup("文竹")
    # word: p_423ed8fb; node: c2b_p_423ed8fb
    c2b_msg_wz "邦邦学长把打样照片发来了。"
    # word: p_2c523f1f; node: c2b_p_2c523f1f
    c2b_msg_me "看到了，很好看。"
    # word: p_53d2a9a6; node: c2b_p_53d2a9a6
    c2b_msg_wz "嗯。"
    # word: p_6b25e2f1; node: c2b_p_6b25e2f1
    c2b_msg_photo "（发送图片）"
    # word: p_65c51d16; node: c2b_p_65c51d16
    c2b_msg_wz "今天的晚霞很好看，我拍了一张，下次画画说不定会用上。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 小号 · 二模结束
label phonemsg_c2b_0409_alt:
    $ c2b_session("hinata_alt", "4月9日 晚")
    call c2b_prefill from c2b_filled_0409_alt
    show screen qq_totalgroup("小野寺日向")
    # word: p_04aecf90; node: c2b_p_04aecf90
    c2b_msg_hinata "A老师A老师，我们二模终于结束了，终于又拿到手机了！"
    # TODO 时间待确认：本场是 4 月 9 日，定稿仍写“快3月底了”，先原样保留。
    # word: p_0620203b; node: c2b_p_0620203b
    c2b_msg_a "是啊，现在都快3月底了......考的咋样。"
    # word: p_31a0a24b; node: c2b_p_31a0a24b
    c2b_msg_hinata "马马虎虎吧，还是轻松前十前五不到的样子。"
    # word: p_1f3ebc19; node: c2b_p_1f3ebc19
    c2b_msg_a "......我恨天赋怪。"
    # word: p_55042ddc; node: c2b_p_55042ddc
    c2b_msg_hinata "别这么说呗A老师，我也有在好好努力的！"

    # word: p_090a45a2 · 差分 （后面跟一个满意的表情）
    # word: p_090a45a2; node: c2b_p_090a45a2
    c2b_msg_pleased "算了，不聊这个了。今天，我去看了我们社团下属乐队的排练，蛮不错的。"

    # word: p_3b1a5ad9 · 差分 （兴奋的表情）
    # word: p_3b1a5ad9; node: c2b_p_3b1a5ad9
    c2b_msg_excited "哦哦哦，这个我熟！然后就是经典的剧情展开：乐队爆发冲突，主角大展身手救场。"
    # word: p_22ece8ee; node: c2b_p_22ece8ee
    c2b_msg_a "虽然听起来很扯，但我得告诉你，你说的这些还真发生了。"
    # word: p_2af687c4; node: c2b_p_2af687c4
    c2b_msg_hinata "哦？说来听听说来听听。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 小号 · 道晚安
label phonemsg_c2b_0409_night:
    $ c2b_session("hinata_alt")
    call c2b_prefill from c2b_filled_0409_night
    show screen qq_totalgroup("小野寺日向")
    # word: p_05bb8321; node: c2b_p_05bb8321
    c2b_msg_hinata "有着不为人知过往的冰山美人女同学嘛......下一步难不成是一探究竟让她敞开心扉？"

    # word: p_13434e5e · 差分 （坏笑的表情）
    # word: p_13434e5e; node: c2b_p_13434e5e
    c2b_msg_tease "A老师，你的地球online怎么这么像galgame？"
    # word: p_3f2f6445; node: c2b_p_3f2f6445
    c2b_msg_a "虽然我确实对她的故事好奇，但你已经开始瞎说八道了。"

    # word: p_6cf72d8d · 差分 （生气的可爱表情）
    # word: p_6cf72d8d; node: c2b_p_6cf72d8d
    c2b_msg_pout "A老师！"
    # word: p_3e9fa822; node: c2b_p_3e9fa822
    c2b_msg_a "好了，不逗你了，早点睡觉吧，晚安。"
    # word: p_6e201bed; node: c2b_p_6e201bed
    c2b_msg_hinata "哼，晚安！"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# C2c · 附中研学。C2b 的动态会话作用域、只读回填、contact_record 及回看布局继续沿用。
# “小楚不想上学”是落鸢主号的新好友；和小号里的“小野寺日向”是独立的联系人记录。
define c2c_adviser_msg = Character("导员", kind=nvl)
define c2c_code_msg = Character("导员", kind=nvl, what_suffix="\n{image=c2c_code}")
define c2c_group_chu = Character("小楚不想上学", kind=nvl)
define c2c_group_duou = Character("独偶一二里", kind=nvl)
define c2c_group_lx = Character("蓝雪冰儿", kind=nvl)
define c2c_group_moxi = Character("陌稀", kind=nvl)
define c2c_excited = Character("观梦泉", kind=nvl, what_suffix=" {image=phone/emoji/wao.png}")
define c2c_tired = Character("落鸢", kind=nvl, what_suffix=" {image=phone/emoji/shitsubo.png}")
define c2c_trust = Character("观梦泉", kind=nvl, what_suffix=" {image=c2c_salute}")
define c2c_hurt = Character("小野寺日向", kind=nvl, what_suffix=" {image=phone/emoji/cry.png}")
define c2c_yes = Character("小野寺日向", kind=nvl, what_suffix=" {image=c2c_salute}")

init python:
    def c2c_contacts():
        # 和上节独立预览的约定一致。只登记已经认识的人，不补写任何对话。
        c2b_prepare_contacts(after_class=True)
        if "c2c_class" not in contact_list:
            contact_add_friend("c2c_class", name="年级群", kind="group", members=["导员", "落鸢"])

    def c2c_add_chu():
        contact_add_friend("chujie", name="楚婕", avatar="c2c_pink")
        # 定稿明确发送群名片。图片和昵称写在各自的会话下，不把旁白发出去。
        c2b_attachment("chujie", "落鸢", "c2c_invite")

    def c2c_group_members():
        group = contact_registry["qun_qingfeng"]
        group["members"] = list(group["members"])
        for member in ("小楚不想上学", "蓝雪冰儿", "陌稀"):
            if member not in group["members"]:
                group["members"].append(member)


# 征集引导员
label phonemsg_c2c_0412_visit:
    $ c2b_session("c2c_class", "4月12日 晚")
    call c2b_prefill from c2c_fill_0412_visit
    show screen qq_totalgroup("年级群")
    # word: p_1b315a06; node: c2c_p_1b315a06
    c2c_adviser_msg "明天附中高三学生来新屋熊参观，我们年级现在需要三名引导员，宝们积极报名呀。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 无人报名
label phonemsg_c2c_0412_draw:
    $ c2b_session("c2c_class")
    call c2b_prefill from c2c_fill_0412_draw
    show screen qq_totalgroup("年级群")
    # word: p_438a4eae; node: c2c_p_438a4eae
    c2c_adviser_msg "没有人吗？那我们就抽签吧。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 抽签结果
label phonemsg_c2c_0412_result:
    $ c2b_session("c2c_class")
    call c2b_prefill from c2c_fill_0412_result
    show screen qq_totalgroup("年级群")
    # word: p_52f0aa22; node: c2c_p_52f0aa22
    c2c_adviser_msg "被抽到的同学有：××、××、风落鸢。"

    # TODO 临时群码只用不可扫码的示意图，二维码属于导员这一条，不另造一条消息。
    # word: p_57a78db6; node: c2c_p_57a78db6
    c2c_code_msg "被抽到的宝们记得加下面的微信群（二维码）。"
    # word: p_58ab96e9; node: c2c_p_58ab96e9
    c2b_msg_me "？？？"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 汐泉的私聊
label phonemsg_c2c_0413_ping:
    $ c2b_session("xiquan", "4月13日")
    call c2b_prefill from c2c_fill_0413_ping
    show screen qq_totalgroup("汐泉")

    # word: p_1a583e6f · 差分 （激动）
    # word: p_1a583e6f; node: c2c_p_1a583e6f
    c2c_excited "小落鸢，听说你今天去带附中小孩参观学校了。怎么样，带队顺利吗？有没有被高中生的青春气场击中？"

    # word: p_190f5f4f · 差分 （生无可恋）
    # word: p_190f5f4f; node: c2c_p_190f5f4f
    c2c_tired "......目前还活着。"

    # word: p_6e29c876 · 差分 （交给你了）
    # word: p_6e29c876; node: c2c_p_6e29c876
    c2c_trust "下午会经过社团活动区吧？有感兴趣的同学可以邀请来大群，我们还要发展潜在社员！"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 欢迎楚婕
label phonemsg_c2c_0413_welcome:
    $ c2b_session("qun_qingfeng", "4月13日")
    call c2b_prefill from c2c_fill_0413_welcome
    show screen qq_totalgroup("青枫动漫社(2000)")
    # word: p_3660c4d2; node: c2c_p_3660c4d2
    nvl_narrator "“小楚不想上学”加入群聊。"
    # word: p_107b4915; node: c2c_p_107b4915
    c2b_msg_quan "欢迎新人！鼓掌鼓掌！"
    # word: p_67c369a0; node: c2c_p_67c369a0
    c2c_group_chu "大家好，我是楚婕，喜欢舞蹈。今天跟学校来新屋熊大学研学，很开心能加入咱们青枫动漫社，各位学长学姐请多指教！"
    # word: p_1acd877d; node: c2c_p_1acd877d
    c2c_group_duou "欢迎，群置顶有群规和分群，慢慢看就好。"
    # word: p_0145fb19; node: c2c_p_0145fb19
    c2b_msg_quan "你会跳舞吗！真的假的？练了多久，是不是很厉害？"
    # word: p_3cc36116; node: c2c_p_3cc36116
    c2c_group_lx "欢迎。"
    # word: p_75447249; node: c2c_p_75447249
    c2b_msg_wz "楚婕同学你好......如果想看以前的活动照片，我这里有整理。"
    # word: p_3426b200; node: c2c_p_3426b200
    c2c_group_chu "谢谢文竹前辈！我很想看。"
    # word: p_47060901; node: c2c_p_47060901
    c2b_msg_wz "嗯，我发你。"
    # word: p_6055fac5; node: c2c_p_6055fac5
    c2b_msg_quan "好乖的新人，好强的行动力。小落鸢，你从哪里捡到的？"
    # word: p_012c4476; node: c2c_p_012c4476
    c2b_msg_me "就是今天我带的研学的学生。"
    # word: p_5a23bd88; node: c2c_p_5a23bd88
    c2c_group_chu "学长原来在群里也这么正式。"
    # word: p_478a4c48; node: c2c_p_478a4c48
    c2b_msg_wz "其，其实落鸢同学很可靠的。"
    # word: p_671253e3; node: c2c_p_671253e3
    c2b_msg_quan "文竹认证，含金量很高！"
    # word: p_033c6a05; node: c2c_p_033c6a05
    c2b_msg_wz "汐泉学姐......"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 舞团视频
label phonemsg_c2c_0413_dance:
    $ c2b_session("qun_qingfeng")
    call c2b_prefill from c2c_fill_0413_dance
    show screen qq_totalgroup("青枫动漫社(2000)")
    # word: p_4cf90e67; node: c2c_p_4cf90e67
    c2c_group_chu "这个编排我看过！中间那段转身是不是改过，和原版有一点点不一样？"
    # word: p_4e138101; node: c2c_p_4e138101
    c2c_group_moxi "对，场地小，改了走位。你也跳过？"
    # word: p_003fbcd1; node: c2c_p_003fbcd1
    c2c_group_chu "在家对着镜子试过。总是转完以后不在原来的位置。"
    # word: p_663efdb5; node: c2c_p_663efdb5
    c2b_msg_quan "我宣布，她已经比我强了。"
    # word: p_365dc0b0; node: c2c_p_365dc0b0
    c2c_group_moxi "你先分清方向再说。"
    # word: p_64bd89bf; node: c2c_p_64bd89bf
    c2b_msg_wz "我刚把视频和照片放在一个文件夹里了，这样应该好找一点。"
    # word: p_6772b667; node: c2c_p_6772b667
    c2c_group_chu "收到了，谢谢文竹学姐！封面也是你画的吗？好漂亮。"
    # word: p_50833a1e; node: c2c_p_50833a1e
    c2b_msg_wz "嗯......谢谢。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 意外的人
label phonemsg_c2c_0413_surprise:
    $ c2b_session("hinata_alt", "4月13日 晚")
    call c2b_prefill from c2c_fill_0413_surprise
    show screen qq_totalgroup("小野寺日向")
    # word: p_694a0bb7; node: c2c_p_694a0bb7
    c2b_msg_hinata "A老师！"
    # word: p_43c54ea3; node: c2c_p_43c54ea3
    c2b_msg_hinata "A老师你在吗你在吗你在吗！"
    # word: p_542083bc; node: c2c_p_542083bc
    c2b_msg_a "刚回宿舍。发生什么事了，这么激动？"
    # word: p_78855f37; node: c2c_p_78855f37
    c2b_msg_hinata "我今天遇到了一个超级超级超级意外的人！"
    # word: p_40254e66; node: c2c_p_40254e66
    c2b_msg_a "前男友，还是死对头？"

    # word: p_36320a65 · 差分 （气鼓鼓的表情）
    # word: p_36320a65; node: c2c_p_36320a65
    c2b_msg_pout "A老师你这个人真的很会破坏少女心欸。"
    # word: p_2e09907e; node: c2c_p_2e09907e
    c2b_msg_a "所以到底是什么人？"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 巷子里的孩子王
label phonemsg_c2c_0413_leader:
    $ c2b_session("hinata_alt")
    call c2b_prefill from c2c_fill_0413_leader
    show screen qq_totalgroup("小野寺日向")
    # word: p_6fe3117c; node: c2c_p_6fe3117c
    c2b_msg_hinata "就是我以前跟你说过的那个，小时候巷子里的孩子王，后来搬走了，让我哭得稀里哗啦的那个男孩子！"
    # word: p_05c1b79b; node: c2c_p_05c1b79b
    c2b_msg_hinata "他现在居然在我想考的那所大学读书！"
    # word: p_0e2c6f6c; node: c2c_p_0e2c6f6c
    c2b_msg_a "青梅竹马？这么巧？"
    # word: p_4ba44984; node: c2c_p_4ba44984
    c2b_msg_hinata "对啊！而且他今天刚好是我们组的引导员。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 克制的提示
label phonemsg_c2c_0413_hints:
    $ c2b_session("hinata_alt")
    call c2b_prefill from c2c_fill_0413_hints
    show screen qq_totalgroup("小野寺日向")
    # word: p_40728f53; node: c2c_p_40728f53
    c2b_msg_a "你确定是他吗？"
    # word: p_521b7d4b; node: c2c_p_521b7d4b
    c2b_msg_hinata "基本确定。"
    # word: p_05c458c3; node: c2c_p_05c458c3
    c2b_msg_hinata "我问得很克制哦，主要是聊大学生活和他的社团，顺便提了一点点小时候的东西。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 他认出你了吗
label phonemsg_c2c_0413_ask:
    $ c2b_session("hinata_alt")
    call c2b_prefill from c2c_fill_0413_ask
    show screen qq_totalgroup("小野寺日向")
    # word: p_6f102cd2; node: c2c_p_6f102cd2
    c2b_msg_a "然后呢？他认出你了吗？"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 没有，完全没有
label phonemsg_c2c_0413_reply:
    $ c2b_session("hinata_alt")
    call c2b_prefill from c2c_fill_0413_reply
    show screen qq_totalgroup("小野寺日向")
    # word: p_7c224a5c; node: c2c_p_7c224a5c
    c2b_msg_hinata "没有，完全没有。"
    # word: p_00be2100; node: c2c_p_00be2100
    c2b_msg_hinata "我都提到一些关键点了，他还一脸“这个女高中生怎么突然说这个”的表情。"
    # word: p_41ae6b3d; node: c2c_p_41ae6b3d
    c2b_msg_a "也许时间太久，他记不清了。"

    # word: p_3a01172b · 音频预留（静音） （接安静的夜晚BGM，声音轻一些）
    # word: p_30110de5; node: c2c_p_30110de5
    c2b_msg_hinata "我知道啦......但是还是有一点点不甘心。"
    # word: p_232a2e7d; node: c2c_p_232a2e7d
    c2b_msg_hinata "而且他变化好大。"
    # word: p_3de55de5; node: c2c_p_3de55de5
    c2b_msg_a "变成什么样了？"
    # word: p_46acbfd4; node: c2c_p_46acbfd4
    c2b_msg_hinata "内向，害羞，认真过头。"
    # word: p_150c3e5c; node: c2c_p_150c3e5c
    c2b_msg_hinata "别人靠近一点，他就会第一时间后退，然后做出相当正式的应对，像那种公司里冷冰冰的死板上司。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 动漫社
label phonemsg_c2c_0413_club:
    $ c2b_session("hinata_alt")
    call c2b_prefill from c2c_fill_0413_club
    show screen qq_totalgroup("小野寺日向")
    # word: p_401450ed; node: c2c_p_401450ed
    c2b_msg_a "也许他只是对陌生人有戒备心。"
    # word: p_17e0357b; node: c2c_p_17e0357b
    c2b_msg_hinata "A老师你怎么帮他说话？"
    # word: p_36ec7ff1; node: c2c_p_36ec7ff1
    c2b_msg_a "客观分析。"
    # word: p_2c4b8c93; node: c2c_p_2c4b8c93
    c2b_msg_hinata "不过他现在也有很好的朋友，加入了动漫社，还把我拉进了社团大群。"
    # word: p_4ee96aff; node: c2c_p_4ee96aff
    c2b_msg_a "动漫社？"
    # word: p_46f82b3b; node: c2c_p_46f82b3b
    c2b_msg_hinata "嗯！群里有很多非常友善的前辈，我还看到了很多精彩活动的照片！"
    # word: p_444a1fa0; node: c2c_p_444a1fa0
    c2b_msg_hinata "大学生活原来真的这么丰富多彩啊，好开心！"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 重新接近他
label phonemsg_c2c_0413_again:
    $ c2b_session("hinata_alt")
    call c2b_prefill from c2c_fill_0413_again
    show screen qq_totalgroup("小野寺日向")
    # word: p_6634f0de; node: c2c_p_6634f0de
    c2b_msg_a "你接下来打算怎么办？"
    # word: p_09b4af55; node: c2c_p_09b4af55
    c2b_msg_hinata "当然是重新接近他。"
    # word: p_49598529; node: c2c_p_49598529
    c2b_msg_hinata "我决定了，我要好好努力，考进他的大学，再加入动漫社。"
    # word: p_3c9e0a47; node: c2c_p_3c9e0a47
    c2b_msg_a "重新？"
    # word: p_5a5a7ace; node: c2c_p_5a5a7ace
    c2b_msg_hinata "嗯。小时候是没办法，所以错过了。"

    # word: p_306db790 · 音频预留（静音） （夜晚BGM淡出）
    # word: p_1ce411c9; node: c2c_p_1ce411c9
    c2b_msg_hinata "这一次，既然已经遇到了，我不想再只是看着他离开。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 那个人的名字
label phonemsg_c2c_0413_name:
    $ c2b_session("hinata_alt")
    call c2b_prefill from c2c_fill_0413_name
    show screen qq_totalgroup("小野寺日向")
    # word: p_44cef1aa; node: c2c_p_44cef1aa
    c2b_msg_a "你说的那个人，叫什么名字？"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return


# 女高中生的神秘学
label phonemsg_c2c_0413_wish:
    $ c2b_session("hinata_alt")
    call c2b_prefill from c2c_fill_0413_wish
    show screen qq_totalgroup("小野寺日向")
    # word: p_52e8bf69; node: c2c_p_52e8bf69
    c2b_msg_hinata "现在先不告诉你。"
    # word: p_5724c877; node: c2c_p_5724c877
    c2b_msg_a "为什么？"
    # word: p_17c26771; node: c2c_p_17c26771
    c2b_msg_hinata "因为说出来就像把愿望提前讲给别人听，会不灵。"
    # word: p_58e8fb96; node: c2c_p_58e8fb96
    c2b_msg_a "这是什么说法？"

    # word: p_55fa28f4 · 音频预留（静音） （夜晚的BGM从这里轻轻接回来）
    # word: p_6cec2c37; node: c2c_p_6cec2c37
    c2b_msg_hinata "女高中生的神秘学。"
    # word: p_37462107; node: c2c_p_37462107
    c2b_msg_a "听起来没有学术依据。"

    # word: p_21adaf14 · 差分 （委屈的表情）
    # word: p_21adaf14; node: c2c_p_21adaf14
    c2c_hurt "A老师不要这么现实嘛。"

    # word: p_6cce10ee · 差分 （这一句末尾的省略号先留着，等玩家点一下再揭晓A老师的建议）
    # word: p_5b86ff7c; node: c2c_p_5b86ff7c
    c2b_msg_a "好吧，总之祝你顺利。不过想实现这个目标，我觉得......"
    # word: p_6ec5d803; node: c2c_p_6ec5d803
    c2b_msg_a "首先以后你不能熬夜刷手机到这么晚。"

    # word: p_51775a83 · 差分 （很乖巧的敬礼表情）
    # word: p_51775a83; node: c2c_p_51775a83
    c2c_yes "明白！那么，晚安A老师。"
    # word: p_076b27f4; node: c2c_p_076b27f4
    c2b_msg_a "晚安。"
    hide screen qq_totalgroup
    nvl clear
    nvl hide
    return
