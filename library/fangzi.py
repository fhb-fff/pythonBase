import turtle

# 设置画笔
pen = turtle.Turtle()
pen.speed(3)  # 绘制速度：1-10，10最快


# 绘制房子主体（矩形）
def draw_rectangle(width, height, color):
    pen.fillcolor(color)
    pen.begin_fill()
    for _ in range(2):
        pen.forward(width)
        pen.left(90)
        pen.forward(height)
        pen.left(90)
    pen.end_fill()


# 绘制屋顶（三角形）
def draw_triangle(side_length, color):
    pen.fillcolor(color)
    pen.begin_fill()
    for _ in range(3):
        pen.forward(side_length)
        pen.left(120)
    pen.end_fill()


# 绘制门
def draw_door(width, height, color):
    pen.fillcolor(color)
    pen.begin_fill()
    for _ in range(2):
        pen.forward(width)
        pen.left(90)
        pen.forward(height)
        pen.left(90)
    pen.end_fill()


# 绘制窗户
def draw_window(size, color):
    pen.fillcolor(color)
    pen.begin_fill()
    for _ in range(4):
        pen.forward(size)
        pen.left(90)
    pen.end_fill()
    # 窗户分隔线
    pen.penup()
    pen.goto(pen.xcor() + size / 2, pen.ycor())
    pen.pendown()
    pen.left(90)
    pen.forward(size)
    pen.penup()
    pen.goto(pen.xcor() - size / 2, pen.ycor() + size / 2)
    pen.right(90)
    pen.pendown()
    pen.forward(size)


# 开始绘制房子
pen.penup()
pen.goto(-100, -100)  # 房子底部位置
pen.pendown()
draw_rectangle(200, 150, "yellow")  # 房子主体

# 绘制屋顶
pen.penup()
pen.goto(-120, 50)  # 屋顶左上角
pen.pendown()
draw_triangle(240, "red")  # 屋顶

# 绘制门
pen.penup()
pen.goto(-20, -100)  # 门的位置
pen.pendown()
draw_door(40, 80, "brown")

# 绘制左窗户
pen.penup()
pen.goto(-80, 0)  # 左窗户位置
pen.pendown()
draw_window(40, "lightblue")

# 绘制右窗户
pen.penup()
pen.goto(40, 0)  # 右窗户位置
pen.pendown()
draw_window(40, "lightblue")

# 隐藏画笔
pen.hideturtle()
# 保持窗口打开
turtle.done()
