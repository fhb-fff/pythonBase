def factorial_loop(n):
    """循环实现阶乘"""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


# 测试
print("=== 循环实现 ===")
for i in range(0, 5):
    print(f"{i}! = {factorial_loop(i)}")
data = [
    {
        "sitename": "抖音百科",
        "summary": "人工智能（英文名：Artificial Intelligence，英文缩写：AI）是一门综合了计算机科学、控制论、信息论、神经生理学、心理学、语言学、哲学等多种学科互相渗透而发展起来的一门交叉学科，它通过计算机去模拟人的思...",
        "title": "人工智能(跨学科跨领域的融合学科)-百科",
        "url": "https://m.baike.com/wiki/%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD/22914416",
    },
    {
        "sitename": "编程狮W3Cschool",
        "summary": "人工智能（Artificial Intelligence，简称 AI）是研究通过计算机程序或机器模拟、实现人类智能的技术和方法的科学，涵盖机器学习、深度学习等核心技术，在多领域有广泛应用，具有多种优势。",
        "title": "AI 是什么意思?一文读懂人工智能的核心概念",
        "url": "http://m.toutiao.com/group/7543559537354211874/",
    },
]

for item in data:
    print(f"列表的值{item}")
    item_1 = dict(item)
    for key, value in item_1.items():
        print(f"子列表的键:{key}, 子列表的值是{value}")
