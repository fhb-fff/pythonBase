# 1.默认有五个聊天机器人存储在内部（问答）键值对
# 2.聊天机器人具有训练模式，进入训练模式，会将用户提出问题和答案加入（知识库）
# 3.聊天机器人具有聊天模式，进入聊天模式，用户输入问题，机器人去知识库搜索问题的答案，有--》回复，没有--》抱歉，这个问题我还不会
# 4.聊天机器人具有退出模式，当遇到退出指令时，就退出聊天模式。

# ploblem 问题
problem_dict = {
    "诗仙": "李白",
    "三十六计第一计": "瞒天过海",
    "中国的母亲河": "黄河",
    "中国的天府之国": "四川",
}

isWork = True
flag = "c"


def train(question, answer):
    problem_dict[question] = answer
    print(f"小智：训练成功，我现在会回答{len(problem_dict)}个问题了！")

    for key, Value in problem_dict.items():

        print(f"我会的问题:{key},对应的答案:{Value}")
        num += 1


# exchange 交换
def exchange(words):
    global isWork
    for key in problem_dict.keys():
        if key == words:
            print(f"小智：{problem_dict[key]}")
            isWork = True
            break
        else:
            isWork = False  # 知识库中没有问题对应的答案的时候，iswork标记会被改为False
    if not isWork:
        print("小智：抱歉，您问的问题我不会！")
        isWork = True  # 更新工作状态


print("小智：你好，我是小智！")
# flag 标记 标志
# 1.flag的值为c或者t的时候 white循环条件成立
# 2.flag的值为q的时候 white循环条件不成立，退出white循环
while flag == "c" or flag == "t":
    input_flag = input("你可以选择和我聊天（c）训练对话（t）让我离开（q)\n 我：")
    if input_flag in ["c", "t", "q"]:

        flag = input_flag
    if input_flag == "t":
        question = input("请输入您的问题：")
        answer = input("请输入您的问题的答案：")
        train(question=question, answer=answer)
        continue
    elif input_flag == "c":
        if len(problem_dict) == 0:
            print("小智：我现在还不会回答问题，请先训练我！")
        else:
            chat_word = input("小智：很开心和你聊天，你想问我什么！\n 我：")
            exchange(chat_word)
    elif input_flag == "q":
        print("退出聊天！ \n小智：好的，下次再见！")
        break
    else:
        print("您输入的指令是错误的！！！")

problem_dict = {
    "诗仙": "李白",
    "三十六计第一计": "瞒天过海",
    "中国的母亲河": "黄河",
    "中国的天府之国": "四川",
}

isWork = True
flag = "c"


def train(question, answer):
    problem_dict[question] = answer
    print(f"小智：训练成功，我现在会回答{len(problem_dict)}个问题了！")

    for key, Valve in problem_dict.items():

        print(f"我会的问题:{key},对应的答案:{Valve}")
        num += 1


print("小智：你好，我是小智！")
while flag == "c" or flag == "t":
    input_flag = input("你可以选择和我聊天（c）训练对话（t）让我离开（q)\n 我：")
    if input_flag in ["c", "t", "q"]:
        flag = input_flag
    if input_flag == "t":
        question = input("请输入您的问题：")
        answer = input("请输入您的问题的答案：")
        train(question=question, answer=answer)
        continue
    elif input_flag == "c":
        if len(problem_dict) == 0:
            print("小智：我现在还不会回答问题，请先训练我！")
        else:
            chat_word = input("小智：很开心和你聊天，你想问我什么！\n 我：")
            exchange(chat_word)
    elif input_flag == "q":
        print("退出聊天！ \n小智：好的，下次再见！")
        break
    else:
        print("您输入的指令是错误的！！！")
