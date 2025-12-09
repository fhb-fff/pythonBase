# 实现用户登录注册的功能
# main() : 程序的主入口


def change_flag():
    file = open("fileLearn/flag", "w")
    file.write("1")
    file.close()


def init():
    file = open("fileLearn/u_loot", "w")
    root = {"root_name": "root", "root_pwd": "123456"}
    file.write(str(root))  # 将字典转换为字符串写入文件 json的序列化
    file.close()
    print("存入管理员信息到u_root文件成功！")


def print_menu():
    print("----用户选择----")
    print("1-管理员登录")
    print("2-普通用户登录")
    print("-------------")


def root_login():
    while True:
        print("*******欢迎来到管理员登录界面*******")
        root_name = input("请输入管理员的用户名：")
        root_psd = input("请输入管理员密码：")
        file = open("fileLearn/u_loot")
        root_dict = eval(file.read())
        if root_name == root_dict["root_name"] and root_psd == root_dict["root_pwd"]:
            print("恭喜您，管理员登陆成功！")
            break
        else:
            print("抱歉，用户名或密码错误")


import os


def user_register():
    user_name = input("请输入账号：")
    user_psd = input("请输入密码：")
    user_nickname = input("请输入昵称：")

    path = "fileLearn/user_infos/" + user_name
    # 在fileLearn下创建文件夹user_infos:原因是fileLearn下没有user_infos文件夹，所以调用open方法的时候会创建对应的文件夹
    # 判断文件夹是否存在 path: 路径 exists: 是否存在
    if os.path.exists(path) == False:
        # os下的创建文件夹
        os.makedirs(path)
    path = path + user_name
    # open会自动创建对应的user_name为名字的文件
    file = open(path, "w")
    user_dict = {
        "user_name": user_name,
        "user_psd": user_psd,
        "user_nickname": user_nickname,
    }
    file.write(str(user_dict))
    file.close()
    print("用户注册成功")


def user_login():
    while True:
        flag = 0
        print("*******欢迎来到普通用户登录界面*******")
        user_name = input("请输入账号：")
        user_psd = input("请输入密码：")
        # 获取user_infos文件夹下
        user_name_list = os.listdir("fileLearn/user_infos")
        for info in user_name_list:
            if info == user_name:
                # 打开用户账号对应的文件
                file_user_name = open("fileLearn/user_infos/" + info)
                # 读取用户账号对应文件中的信息，并读取的字符串转回字典
                user_info = eval(file_user_name.read())
                if user_psd == user_info["user_psd"]:
                    print("恭喜你，登录成功！")
                    break
                else:
                    print("抱歉，密码错误")
                    break
        else:
            print("抱歉，用户名不存在，您还没有注册！")
        if flag == 1:
            break
        elif flag == 0:
            continue


# 用户选择登录的类型
def user_select():
    while True:
        # 用户输入选择类型
        user_slect_type = input("请选择您的用户类型：")
        # 如果是1 代表的是管理员
        if user_slect_type == "1":
            root_login()
            # 跳出white循环
            break
        # 如果是2 代表的是普通用户
        elif user_slect_type == "2":
            # 用户注册过吗？
            # 系统中用户注册的配置文件存在吗？
            # select_word变量 是让用户输入的是否需要注册的一个判断变量
            while True:
                select_word = input("请问您是否需要注册？(y/n):")
                if select_word == "y" or select_word == "Y":
                    print("普通用户注册！")
                    # 用户注册的方法
                    user_register()
                    break
                elif select_word == "n" or select_word == "N":
                    print("普通用户登录！")
                    break
                else:
                    print("输入有误")
                    # 继续循环
                    continue
            # 普通用户登录的操作
            user_login()
            break
        else:
            print("输入有误")


def first_in():
    # 打开flag文件 里面存的是用户是否是第一次登录的信息的标志 0--》未登陆过 1--》登录过
    flag = open("fileLearn/flag")
    # word是读取出来的标志
    word = flag.read()
    flag.close()
    return word


def main():

    word = first_in()
    if word == "0":
        print("首次启动！")

        # 修改flag文件中的标志 改为1
        change_flag()
        # 初始化管理员的账号信息
        init()
        print_menu()
        user_select()
    elif word == "1":
        print("欢迎回来")
        # 打印提示菜单
        print_menu()

        # 用户选择登录类型
        user_select()


main()
