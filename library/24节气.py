import turtle
import time

# --- 数据准备 ---
# 为了让每个节气更有特色，我们可以为它们分配不同的主题色
colors = [
    "#8ECAE6",
    "#219EBC",
    "#023E8A",
    "#0077B6",
    "#023E8A",  # 春
    "#FFB703",
    "#FB8500",
    "#E63946",
    "#F72585",
    "#7209B7",  # 夏
    "#560BAD",
    "#4361EE",
    "#3A0CA3",
    "#3F37C9",
    "#4895EF",  # 秋
    "#560BAD",
    "#F72585",
    "#B5179E",
    "#4CC9F0",
    "#4895EF",  # 冬
    "#560BAD",
    "#4895EF",
]

solar_terms_24 = []
names = [
    "雨水",
    "惊蛰",
    "春分",
    "清明",
    "谷雨",
    "立夏",
    "小满",
    "芒种",
    "夏至",
    "小暑",
    "大暑",
    "立秋",
    "处暑",
    "白露",
    "秋分",
    "寒露",
    "霜降",
    "立冬",
    "小雪",
    "大雪",
    "冬至",
    "小寒",
    "大寒",
    "立春",
]
en_names = [
    "Rain Water",
    "Awakening of Insects",
    "Spring Equinox",
    "Pure Brightness",
    "Grain Rain",
    "Beginning of Summer",
    "Grain Buds",
    "Grain in Ear",
    "Summer Solstice",
    "Minor Heat",
    "Major Heat",
    "Beginning of Autumn",
    "End of Heat",
    "White Dew",
    "Autumn Equinox",
    "Cold Dew",
    "Frost's Descent",
    "Beginning of Winter",
    "Minor Snow",
    "Major Snow",
    "Winter Solstice",
    "Minor Cold",
    "Major Cold",
    "Beginning of Spring",
]
poems = [
    "随风潜入夜 润物细无声",
    "春雷响 万物长",
    "春风如贵客 一到便繁华",
    "清明时节雨纷纷",
    "风吹雨洗一城花",
    "天地始交 万物并秀",
    "物至于此 小得盈满",
    "家家麦饭美 处处菱歌长",
    "绿筠尚含粉 圆荷始散芳",
    "荷风送香气 竹露滴清响",
    "桂轮开子夜 萤火照空时",
    "天阶夜色凉如水 坐看牵牛织女星",
    "春种一粒粟 秋收万颗子",
    "露从今夜白 月是故乡明",
    "晴空一鹤排云上",
    "千家风扫叶 万里雁随阳",
    "霜叶红于二月花",
    "寒夜客来茶当酒",
    "雪粉华 舞梨花",
    "大雪满弓刀",
    "冬至大如年",
    "凌寒独自开",
    "燕山雪花大如席",
    "万紫千红总是春",
]
for name, en_name, poem in zip(names, en_names, poems):
    temp_dict = {}
    temp_dict["name"] = name
    temp_dict["en_name"] = en_name
    temp_dict["poem"] = poem
    solar_terms_24.append(temp_dict)


def draw_pic(secs: int):
    # 清除窗口
    turtle.clear()
    # 绘制圆形，作为背景
    turtle.goto(0, -250)
    turtle.fillcolor("#ff0000")
    turtle.begin_fill()
    turtle.circle(250)
    turtle.end_fill()
    turtle.home()  # 让画笔在回到原点（0,0）
    turtle.penup()
    turtle.pencolor("#0A0404")
    turtle.seth(-90)  # 调整放下 从x轴正方向改成y轴负方向
    turtle.backward(10)  # 画笔向上移动 10px
    turtle.write(secs, align="center", font=("方正仿宋", 120, "normal"))
    turtle.forward(50)
    # 第一次进入 secs = 24 去列表中的第0个元素 元素都是字典 去字典["name"]对应的value值
    # 第二次 secs - 23 去第一个
    name = solar_terms_24[24 - secs]["name"]  # 取出来中文的文案 例如：春分
    turtle.write(name, align="center", font=("黑体", 30, "normal"))
    turtle.forward(50)
    en_name = solar_terms_24[24 - secs][
        "en_name"
    ]  # 取出来英文的文案 例如：Spring Equinox
    turtle.write(en_name, align="center", font=("Alial", 20, "normal"))
    turtle.forward(50)
    poem = solar_terms_24[24 - secs][
        "poem"
    ]  # 取出来诗句的文案 例如：春风如贵客 一到便繁华
    turtle.write(poem, align="center", font=("隶书", 15, "normal"))
    turtle.home()  # 让画笔回到原点（0, 0）


# 倒计时的计时器
def coundown(secs: int):
    while secs > 0:
        draw_pic(secs)
        time.sleep(1)
        secs -= 1


turtle.speed(0)  # 设置画笔的移动的速度
turtle.delay(0)  # 设置延迟的时间，参数0标识绘图没有延迟

# 展示引导语
turtle.pencolor("black")  # 设置画笔的颜色黑色
turtle.penup()  # 提起画笔
turtle.setheading(-90)  # 调整方向朝下，并把画笔收下
turtle.backward(30)
turtle.write(
    "让我们一起倒计时，迎接春天的到来。", align="center", font=("黑体", 20, "normal")
)
turtle.forward(60)
turtle.write(
    "Let's greet the arrival of spring with a countdown",
    align="center",
    font=("Arial", 20, "normal"),
)
turtle.home()
time.sleep(1.5)
turtle.pencolor("white")
# 设定倒计时的秒数 一共是24节气 对应24秒
secords = 24

# 启动倒计时
coundown(secords)

turtle.done()
