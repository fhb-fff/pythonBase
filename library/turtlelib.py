# turtle 小海龟 python中的标准库，用于绘制图形，比如线，圆，其他图形
import turtle as tt

tt.setup(800, 600)

# 创建画笔 pen
# 设置画笔的尺寸
tt.pensize(5)
# 设置画笔移动的速度
tt.speed(100)
# 设置画笔的颜色 red 红色
# 1.用英文单词字符串的形式设置颜色 red,green,blue, yellow,black white
# 2.用RGB三原色设置颜色 R: 0-255 G: 0-255 B: 0-255 （255,255,255）（0,0,0）（125,125,125）0-1小数的方式（1,1,1）（0,0,0）（0.5,0.5,0.5）
tt.color("red")

# tt.penup() # 抬起画笔
# tt.pendown() # 放下画笔

# tt.forward(100)  # 前进100个单位
# tt.backward(50)  # 向后50打单位
# tt.goto(100, 100)  # .goto(x,y) 移动到坐标（x,y）

# tt.right(45)  # 右转45度
# tt.left(90)  # 左转90度
# tt.seth(90)  # 想某个方向旋转

tt.forward(200)
tt.right(90)
tt.forward(200)
tt.right(90)
tt.forward(200)
tt.right(90)
tt.forward(200)

tt.fillcolor("blue")
tt.begin_fill()
tt.circle(100)  # 半径100的圆
tt.end_fill()

tt.done()  # 创建画布结束
