from sre_constants import AT


gusessed_num = int(
    input("请输入一个设定好的字：")
)  # 这个是设定好的数字 10 被猜测的数字
gusess_count = 1

guess_zd = int(input("请输入要猜测的次数："))
# 猜测的次数，也是你们自己手动输入  说白了：就是猜测的次数是一个变量
while gusess_count <= guess_zd:
    gusss_input_num = int(input("请输入你要猜的数字："))

    # 小作业 限制要猜的数字的范围在1-100之内，否则提示输入的数字不合理，不合理的时候，猜测的次数--》guess_count这个变量是不累计次数
    if 1 <= gusss_input_num <= 100:
        if gusss_input_num == gusessed_num:
            print(f"你猜对了,你猜了{gusess_count}次")
            break
        elif gusss_input_num < gusessed_num:
            print(f"你猜的数字比设定的数字小了,你猜了{gusess_count}次")
        elif gusss_input_num > gusessed_num:
            print(f"你猜的数字比设定的数字大了，你猜了{gusess_count}次")
        gusess_count += 1
    else:
        print("你输入的猜测的数字不合理!!")


# 遍历所有数据类型，子字典，子列表，子元祖 遍历的时候需要强转 dict(), list(),tuple()
{
    "book_info": {
        "title": "Python编程从入门到实践",
        "author": {
            "name": "埃里克·马瑟斯",
            "nationality": "美国",
            "other_works": ["《Python编程：快速上手》", "《数据可视化实战》"],
        },
        "publisher": "人民邮电出版社",
        "publish_date": "2021-05-01",
        "isbn": "9787115546081",
    },
    "content_summary": "本书分为基础篇和项目篇，基础篇讲解Python语法和核心概念，项目篇通过3个实战项目帮助读者巩固技能",
    "chapters": {
        "chapter_num": 1,
        "title": "Python基础",
        "sections": ["1.1 安装Python", "1.2 第一个Python程序", "1.3 变量和数据类型"],
        "key_points": ("变量命名规则", "字符串操作", "数值类型转换"),
    },
}
for key, value in AT.items():
    print(f"键:{key} == 值:{value}")
    if key == "title":
        AT["111"] = "python编程从入门到实践"
    elif key == "222":
        bb = AT.get("222")
        for k, v in dict(bb).items():
            print(f"字典的键：{k} == 子字典的值:{v}")
