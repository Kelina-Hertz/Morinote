## 挑战答题小游戏
## 作者：洛鸢羽
## 版本：1.4 (优化版)

init python:
    # 题库定义
    quiz_database = [
        {
            "id": 1,
            "question": "《孤独摇滚！》中，后藤一里（波奇酱）在繁星（Starry）第一次正式演出时躲在哪里弹吉他？",
            "options": ["舞台侧幕的音响箱里", "吧台下面的储物柜里", "成熟芒果的纸箱里", "观众席最后一排的座位下"],
            "answer": 2
        },
        {
            "id": 2,
            "question": "出圈的「哇酷哇酷（わくわく）」出自哪个角色的台词？",
            "options": ["康娜·卡姆依（小林家的龙女仆）", "阿尼亚·福杰（间谍过家家）", "灰原哀（名侦探柯南）", "灶门祢豆子（鬼灭之刃）"],
            "answer": 1
        },
        {
            "id": 3,
            "question": "《BanG Dream! It's MyGO!!!!!》中，MyGO!!!!! 第一次 live 上演奏的第二首曲子是？",
            "options": ["迷星叫（迷路日々）", "春日影", "詩超絆", "壱雫空"],
            "answer": 1
        },
        {
            "id": 4,
            "question": "《葬送的芙莉莲》中，芙莉莲最喜欢的魔法是？",
            "options": ["操纵火焰的魔法", "瞬间移动的魔法", "变出花田的魔法", "让蛋包饭更好吃的魔法"],
            "answer": 2
        },
        {
            "id": 5,
            "question": "《CLANNAD》中，古河渚在学校中午最常吃的面包是？",
            "options": ["红豆面包", "咖喱面包", "炒面面包", "芋泥巴斯克面包"],
            "answer": 0
        },
        {
            "id": 6,
            "question": "《刀剑神域》SAO 篇中，茅场晶彦在游戏内化身的身份是？",
            "options": ["风林火山公会会长·克莱因", "微笑棺木首领·PoH", "血盟骑士团团长·希兹克利夫", "圣龙联合团长·牙王"],
            "answer": 2
        },
        {
            "id": 7,
            "question": "《School Days（日在校园）》中，亲手杀死伊藤诚的是谁？",
            "options": ["桂言叶", "清浦刹那", "加藤乙女", "西园寺世界"],
            "answer": 3
        },
        {
            "id": 8,
            "question": "《魔法少女小圆》中，美树沙耶香魔女化后的魔女名是？",
            "options": ["人鱼的魔女", "蔷薇园的魔女", "零食的魔女", "舞台装置的魔女"],
            "answer": 0
        },
        {
            "id": 9,
            "question": "《碧蓝之海》中，主角北原伊织加入的社团是？",
            "options": ["茶道社", "潜水社", "网球社", "料理研究社"],
            "answer": 1
        },
        {
            "id": 10,
            "question": "《Fate》系列中被称为「呆毛王」的角色是？",
            "options": ["尼禄·克劳狄乌斯", "莫德雷德", "阿尔托莉雅·潘德拉贡", "高文"],
            "answer": 2
        },
        {
            "id": 11,
            "question": "《夏目友人帐》中，猫咪老师的本体是哪一种妖怪？",
            "options": ["九尾狐", "天狗", "狸猫", "斑"],
            "answer": 3
        },
        {
            "id": 12,
            "question": "《迷宫饭》中，奇尔查克的种族是？",
            "options": ["矮人", "半身人", "精灵", "兽人"],
            "answer": 1
        },
        {
            "id": 13,
            "question": "以下哪一位不属于被戏称为「校园四霸」的角色？",
            "options": ["比企谷八幡", "折木奉太郎", "梓川咲太", "上条当麻"],
            "answer": 3
        },
        {
            "id": 14,
            "question": "《我推的孩子》第二季中，剧中角色参演的舞台剧名称是？",
            "options": ["東京BLADE", "東京喰種", "大阪BLADE", "罪人舞步旋"],
            "answer": 0
        },
        {
            "id": 15,
            "question": "「漫无止境的八月」是哪部作品中的情节？",
            "options": ["幸运星", "凉宫春日的忧郁", "冰菓", "阿滋漫画大王"],
            "answer": 1
        },
        {
            "id": 16,
            "question": "《赛马娘》第二季中，东海帝皇一共骨折了几次？",
            "options": ["1 次", "2 次", "3 次", "4 次"],
            "answer": 2
        },
        {
            "id": 17,
            "question": "《命运石之门》中，冈部伦太郎给桐生萌郁起的外号是？",
            "options": ["闪光的指压师", "传说的黑客", "疾风的扫除者", "冷血的狙击手"],
            "answer": 0
        },
        {
            "id": 18,
            "question": "《魔法少女小圆》第三集中，巴麻美学姐是怎么死的？",
            "options": ["被魔女之夜碾压", "被自己的魔法反噬", "被零食魔女咬掉了头", "被佐仓杏子杀死"],
            "answer": 2
        },
        {
            "id": 19,
            "question": "《冰菓》中，折木奉太郎的人生信条是？",
            "options": ["「我很好奇！」", "「没关系的事就不做」", "「节能主义万岁」", "「没必要做的事不做，必要的事尽快解决」"],
            "answer": 3
        },
        {
            "id": 20,
            "question": "《辉夜大小姐想让我告白》中，四宫辉夜的经典台词是？",
            "options": ["「真是可爱呢」", "「真是可笑呢」", "「真是麻烦呢」", "「真是愚蠢呢」"],
            "answer": 0
        },
        {
            "id": 21,
            "question": "《约会大作战》中，时崎狂三的天使是？",
            "options": ["绝灭天使", "刻刻帝", "冰结傀儡", "灼烂歼鬼"],
            "answer": 1
        },
        {
            "id": 22,
            "question": "《JOJO的奇妙冒险》第三部中，花京院典明临死前用什么方式向乔瑟夫·乔斯达暗示了 DIO 的替身能力？",
            "options": ["用替身刻下文字", "通过电话留言", "让法皇之绿潜入 DIO 的宅邸", "用绿宝石水花击碎时钟"],
            "answer": 3
        },
        {
            "id": 23,
            "question": "以下哪一件是 Saber（阿尔托莉雅）在《Fate/stay night》中使用的宝具？",
            "options": ["刺穿死棘之枪（Gáe Bolg）", "十二试炼（God Hand）", "誓约胜利之剑（Excalibur）", "王之财宝（Gate of Babylon）"],
            "answer": 2
        },
        {
            "id": 24,
            "question": "《银魂》中，坂田银时随身携带的木刀名叫？",
            "options": ["村雨", "洞爷湖", "千鸟", "鬼彻"],
            "answer": 1
        },
        {
            "id": 25,
            "question": "「如果结果不如你所愿，就在尘埃落定前奋力一搏」这句话出自哪部作品？",
            "options": ["《四月是你的谎言》", "《未闻花名》", "《夏目友人帐》", "《你的名字。》"],
            "answer": 2
        },
        {
            "id": 26,
            "question": "东方 PROJECT 的著名曲目《Bad Apple!!》出自哪一部作品？",
            "options": ["东方红魔乡", "东方妖妖梦", "东方永夜抄", "东方幻想乡"],
            "answer": 3
        },
        {
            "id": 27,
            "question": "《电锯人》中，帕瓦的梦想是？",
            "options": ["得到诺贝尔奖", "成为最强的恶魔", "统治人类世界", "交到很多朋友"],
            "answer": 0
        },
        {
            "id": 28,
            "question": "「总有一天，我会让这里座无虚席」这句话出自谁？",
            "options": ["《偶像大师》的如月千早", "《LoveLive!》的高坂穗乃果", "《BanG Dream!》的户山香澄", "《赛马娘》的特别周"],
            "answer": 1
        },
        {
            "id": 29,
            "question": "《可塑性记忆》中，机器人Giftia的寿命是多少小时？",
            "options": ["9982", "15532", "81920", "33550336"],
            "answer": 2
        },
        {
            "id": 30,
            "question": "《龙珠》中，舞空术是哪个流派的招式？",
            "options": ["龟仙流", "鹤仙流", "神流", "界王流"],
            "answer": 1
        },
        {
            "id": 31,
            "question": "《新世纪福音战士·新剧场版》结尾，和主角碇真嗣手牵手一起走出车站的是？",
            "options": ["明日香", "绫波丽", "真希波", "渚薰"],
            "answer": 2
        },
        {
            "id": 32,
            "question": "「喵帕斯」一般指的是哪部动画？",
            "options": ["《悠哉日常大王》", "《黄金拼图》", "《请问您今天要来点兔子吗？》", "《摇曳露营△》"],
            "answer": 0
        },
        {
            "id": 33,
            "question": "《Fate/stay night [Unlimited Blade Works]》动画中，Archer对赫拉克勒斯射出的「核弹」级投影宝具真名是？",
            "options": ["赤原猎犬（Hrunting）", "誓约胜利之剑（Excalibur）", "干将·莫邪", "伪·螺旋剑（Kaladbolg II）"],
            "answer": 3
        },
        {
            "id": 34,
            "question": "《Fate/Zero》中，Berserker 的真名是？",
            "options": ["特里斯坦", "兰斯洛特", "高文", "莫德雷德"],
            "answer": 1
        },
        {
            "id": 35,
            "question": "「我的钻头，可是能突破天际的钻头啊！」出自哪部动画？",
            "options": ["《机动战士高达》", "《新世纪福音战士》", "《飞跃巅峰》", "《天元突破 红莲螺岩》"],
            "answer": 3
        },
        {
            "id": 36,
            "question": "《魔法禁书目录》中，学园都市的能力理论最高等级是几级？",
            "options": ["LEVEL 6", "LEVEL 9", "LEVEL 60", "LEVEL 70"],
            "answer": 0
        },
        {
            "id": 37,
            "question": "《埃罗芒阿老师》中，插画师「埃罗芒阿老师」的本名是？",
            "options": ["山田妖精", "千寿村正", "和泉纱雾", "神野惠"],
            "answer": 2
        },
        {
            "id": 38,
            "question": "《Charlotte》中，男主角乙坂有宇的能力本质是？",
            "options": ["「隐身」", "「崩坏」", "「瞬间移动」", "「掠夺」"],
            "answer": 3
        },
        {
            "id": 39,
            "question": "歌曲《打上花火》出自哪部动画电影？",
            "options": ["《你的名字。》", "《烟花》", "《声之形》", "《天气之子》"],
            "answer": 1
        },
        {
            "id": 40,
            "question": "「二次元国歌」通常指的是哪一首歌？",
            "options": ["《Only My Railgun》", "《Unravel》", "《残酷天使的行动纲领》", "《鸟之诗》"],
            "answer": 3
        },
        {
            "id": 41,
            "question": "《小林家的龙女仆》中，小林身体的哪个部位有毛病？",
            "options": ["腰", "肩膀", "膝盖", "胃"],
            "answer": 0
        },
        {
            "id": 42,
            "question": "《化物语》中，阿良良木历与战场原黑仪相识的契机是？",
            "options": ["在图书馆偶然相遇", "帮她捡起掉落的文具", "接住了从楼梯上跌落的她", "被分到同一个社团"],
            "answer": 2
        },
        {
            "id": 43,
            "question": "《间谍过家家》中，约尔所属的暗杀组织名为？",
            "options": ["「花园」", "「荆棘」", "「史塔西」", "「黄昏」"],
            "answer": 0
        },
        {
            "id": 44,
            "question": "《白色相簿2》中，轻音同好会唯一一首原创曲的名字是？",
            "options": ["《白色相簿》（White Album）", "《SOUND OF DESTINY》", "《届不到的爱恋》（届かない恋）", "《POWDER SNOW》"],
            "answer": 2
        },
        {
            "id": 45,
            "question": "以下哪位角色不属于「三无」属性（无口、无心、无表情）的典型代表？",
            "options": ["绫波丽", "长门有希", "立华奏", "高坂桐乃"],
            "answer": 3
        },
        {
            "id": 46,
            "question": "《轻音少女》中的「放学后茶会」演奏过以下哪首歌曲？",
            "options": ["《God knows》", "《轻飘飘时间》(ふわふわTime）", "《Secret-base》", "《春日影》"],
            "answer": 1
        },
        {
            "id": 47,
            "question": "以下哪位角色不是傲娇属性的典型代表？",
            "options": ["柊镜", "惣流·明日香·兰格雷", "高坂桐乃", "我妻由乃"],
            "answer": 3
        },
        {
            "id": 48,
            "question": "《咒术回战》中被称为「纯爱战神」的是？",
            "options": ["五条悟", "虎杖悠仁", "乙骨忧太", "伏黑惠"],
            "answer": 2
        },
        {
            "id": 49,
            "question": "《紫罗兰永恒花园》中，薇尔莉特退伍后从事的职业是？",
            "options": ["邮差", "自动手记人偶", "军人教官", "女仆"],
            "answer": 1
        },
        {
            "id": 50,
            "question": "《游戏人生》中，吉普莉尔的种族是？",
            "options": ["森精种", "兽人种", "海栖种", "天翼种"],
            "answer": 3
        },
        {
            "id": 51,
            "question": "《86-不存在的战区-》中，蕾娜在辛所率部队撤离后指挥军队保家卫国，获得的称号是？",
            "options": ["鲜血女王", "铁血女王", "白银女王", "血色圣女"],
            "answer": 0
        },
        {
            "id": 52,
            "question": "以下哪种死法在《Another》中从未出现过？",
            "options": ["被雨伞尖端戳穿喉咙", "因电梯轿厢坠落致死", "因心脏病发作从楼梯跌落", "被腰斩"],
            "answer": 3
        },
        {
            "id": 53,
            "question": "《珈百璃的堕落》中，萨塔妮亚的菠萝包总是被哪种动物抢走？",
            "options": ["猫", "乌鸦", "鸽子", "狗"],
            "answer": 3
        },
        {
            "id": 54,
            "question": "《请问您今天要来点兔子吗？》中，Rabbit House 看板娘头顶的兔子名叫？",
            "options": ["提比", "可可亚", "摩卡", "小豆"],
            "answer": 0
        }
    ]
    
    # 答题游戏状态
    class QuizGame:
        def __init__(self):
            self.questions = []
            self.current_index = 0
            self.answers = {}
            self.return_label = None
            self.correct_count = 0
            
        def start_new_game(self, return_to):
            """开始新游戏"""
            import random
            self.return_label = return_to
            self.current_index = 0
            self.answers = {}
            self.correct_count = 0
            self.questions = random.sample(quiz_database, 20)
            
        def get_current_question(self):
            """获取当前题目"""
            if 0 <= self.current_index < len(self.questions):
                return self.questions[self.current_index]
            return None
            
        def answer_question(self, option_index):
            """回答当前题目"""
            self.answers[self.current_index] = option_index
            
        def next_question(self):
            """下一题"""
            if self.current_index < len(self.questions) - 1:
                self.current_index += 1
            
        def prev_question(self):
            """上一题"""
            if self.current_index > 0:
                self.current_index -= 1
            
        def is_answered(self):
            """当前题目是否已回答"""
            return self.current_index in self.answers
            
        def get_answer(self):
            """获取当前题目的答案"""
            return self.answers.get(self.current_index, -1)
            
        def is_last_question(self):
            """是否是最后一题"""
            return self.current_index == len(self.questions) - 1
            
        def is_first_question(self):
            """是否是第一题"""
            return self.current_index == 0
            
        def all_answered(self):
            """是否全部回答完毕"""
            return len(self.answers) == len(self.questions)
            
        def calculate_score(self):
            """计算得分并保存到correct_count"""
            correct = 0
            for i, q in enumerate(self.questions):
                if i in self.answers and self.answers[i] == q["answer"]:
                    correct += 1
            self.correct_count = correct
            return correct
    
    # 全局游戏实例
    quiz_game = QuizGame()

# 定义全局变量保存答题结果
default quiz_correct_count = 0

# 定义样式
style quiz_frame:
    background Frame("gui/qingfeng/components/modal.png", 40, 40)
    padding (50, 40)
    xalign 0.5
    yalign 0.5

style quiz_text:
    size 32
    color "#000000"

style quiz_question_text:
    size 34
    color "#000000"
    line_spacing 10

## 选项按钮使用 800×88 的原始素材，不调用 Frame 拉伸：按钮始终等比显示，
## 左侧空出 94px 给素材上的枫叶图案与竖分隔线，文字不会压到图案上。
style quiz_option_button:
    background "gui/qingfeng/components/choice-normal.png"
    hover_background "gui/qingfeng/components/choice-focus.png"
    selected_idle_background "gui/qingfeng/components/choice-selected.png"
    selected_hover_background "gui/qingfeng/components/choice-selected-focus.png"
    padding (0, 0)
    xsize 800
    ysize 88

style quiz_option_text:
    size 26
    color "#000000"
    hover_color "#ffd700"
    selected_color "#ffd700"

style quiz_button:
    background Frame("gui/qingfeng/components/button-normal.png", 20, 20)
    hover_background Frame("gui/qingfeng/components/button-focus.png", 20, 20)
    insensitive_background Frame("gui/qingfeng/components/button-disabled.png", 20, 20)
    padding (35, 12)

style quiz_button_text:
    size 26
    color "#000000"
    hover_color "#ffd700"
    insensitive_color "#888888"

# 答题界面内容（不包含背景）
screen quiz_content():
    python:
        current_q = quiz_game.get_current_question()
        current_answer = quiz_game.get_answer()
        answered_count = len(quiz_game.answers)
        current_num = quiz_game.current_index + 1
        is_last = quiz_game.is_last_question()
        is_first = quiz_game.is_first_question()
        option_labels = ["A、", "B、", "C、", "D、"]
        # 所有会随题目变化的文字都放进字典里按 key 取用，而不是写成 "[var]" 插值字符串。
        # screen 会把固定的插值字符串当成常量可视控件缓存复用，导致第一题之后文字不再刷新。
        status_text = {
            "num": "题目 %d/20" % current_num,
            "answered": "已答: %d/20" % answered_count,
        }
    
    frame:
        style "quiz_frame"
        xsize 1600
        ysize 900
        
        vbox:
            # 四行 800×88 的选项按钮比原来的 2×2 布局高，这里收紧区块间距，保证两行题干时不溢出面板
            spacing 20
            
            # 标题栏
            hbox:
                spacing 50
                xfill True
                
                text "挑战答题" style "quiz_text" size 46 color "#d4af37"
                
                text status_text["num"] style "quiz_text" size 30 substitute False
                
                null
                
                text status_text["answered"] style "quiz_text" size 26 substitute False
            
            # 分隔线
            null height 5
            frame:
                background "#00000030"
                xfill True
                ysize 2
            
            null height 5
            
            # 题目文本（直接传字符串表达式，理由见上方 status_text 的注释）
            # substitute False：题干里可能出现 "[Unlimited Blade Works]" 这类方括号，
            # 不关闭插值会被当成 Python 表达式去求值而报错。
            frame:
                background Frame("gui/qingfeng/components/dialogue.png", 30, 30)
                padding (35, 25)
                xfill True
                
                text current_q["question"] style "quiz_question_text" substitute False
            
            # 选项区域 - 单列四行布局（每行一个选项，四个选项等宽对齐）
            # 按钮按素材原始尺寸 800×88 显示，只等比缩放、不做单方向拉伸；
            # 整列在 1500 宽度内水平居中（左右各留 350），行距 14。
            fixed:
                xysize (1500, 394)
                
                for i in range(4):
                    button:
                        style "quiz_option_button"
                        pos (350, i * 102)
                        selected (current_answer == i)
                        action [Function(quiz_game.answer_question, i), Jump("quiz_answer_transition")]
                        
                        fixed:
                            xysize (800, 88)
                            
                            hbox:
                                xpos 94
                                ypos 44
                                xanchor 0.0
                                yanchor 0.5
                                spacing 15
                                
                                text option_labels[i] style "quiz_option_text" size 30
                                text current_q["options"][i] style "quiz_option_text" xmaximum 540 substitute False
            
            null height 10
            
            # 按钮区域
            hbox:
                spacing 25
                xalign 0.5
                
                # 上一题按钮
                button:
                    style "quiz_button"
                    sensitive (not is_first)
                    action Jump("quiz_prev_transition")
                    
                    text "上一题" style "quiz_button_text"
                
                # 下一题按钮（最后一题不显示）
                if not is_last:
                    button:
                        style "quiz_button"
                        action Jump("quiz_next_transition")
                        
                        text "下一题" style "quiz_button_text"
                
                # 退出按钮
                button:
                    style "quiz_button"
                    action Jump("quiz_exit")
                    
                    text "退出" style "quiz_button_text"

# 答题界面（带背景）
screen quiz_game_screen():
    tag quiz_screen
    modal True
    
    add "#000000cc"
    
    use quiz_content

# 启动答题小游戏的函数（在剧情中调用）
label start_quiz_game:
    $ quiz_game.start_new_game(_return)
    
    # 进入答题小游戏时隐藏对话框，避免对话框压在答题界面下方
    window hide
    
    show screen quiz_game_screen
    with Dissolve(0.2)
    
    $ ui.interact()
    
    jump quiz_exit

# 退出答题小游戏（答完最后一题或点击“退出”）
label quiz_exit:
    hide screen quiz_game_screen
    with Dissolve(0.2)
    
    # 答题结束后恢复对话框的自动显示
    window auto
    
    return

# 选择选项后的转场处理
label quiz_answer_transition:
    # 如果是最后一题，计算分数并退出
    if quiz_game.is_last_question():
        $ quiz_correct_count = quiz_game.calculate_score()
        jump quiz_exit
    else:
        # 不是最后一题，自动跳转到下一题（使用dissolve转场）
        $ quiz_game.next_question()
        
        show screen quiz_game_screen
        with Dissolve(0.2)
        
        $ ui.interact()
        
        jump quiz_answer_transition

# 点击"上一题"的转场处理
label quiz_prev_transition:
    $ quiz_game.prev_question()
    
    show screen quiz_game_screen
    with Dissolve(0.2)
    
    $ ui.interact()
    
    jump quiz_answer_transition

# 点击"下一题"的转场处理
label quiz_next_transition:
    $ quiz_game.next_question()
    
    show screen quiz_game_screen
    with Dissolve(0.2)
    
    $ ui.interact()
    
    jump quiz_answer_transition

# 测试用label
label test_quiz:
    scene black
    "现在开始答题小游戏测试！"
    
    call start_quiz_game from _call_start_quiz_game
    
    "答题小游戏结束了！"
    "你答对了 [quiz_correct_count] 道题。"
    return
