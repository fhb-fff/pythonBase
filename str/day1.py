# print("444")
# 文本类型的数据
# 包含数字、字母、标点、特殊字符~！@#￥#%……&*（） ~!@#$%^&*() 中文 程序中就用字符串表示
# 字符串是有序的字符集合 python字符的默认编码是Unicode   UTF-8 GBK GB2312 ASCII ISO-8859
# python 双引号 ""   单引号'' 三引号''' '''  """ """
a = "破釜沉舟"  # 字符串是有序的，正序 0--》破 1--》釜 2--》沉 3--》舟
b = """ 
sfjslkfjals
fsjlkfjsaklf
jsflsjaflk
"""
c = """Let's learn Pthon"""
c = "Let's learn Pthon"
c = "Let's learn Pthon"  # 使用翻译杠 \ 对引号进行转义

c = r"D:\2345\2345Pic\Hdpi"
c = r"D:\2345\next\aa"  # \n 这种换行操作符的时候 {前面加个r或者R就会输出原始字符串}

# 转义字符   \n换行  \r回车符  \b 退格符 \t水平制表符  \'单引号字符  \"双引号字符

c = "ffffff\rfffff"

c = 'aaaaaaaa"a"aaaaaaaa'  # aaaaaaaa"a"aaaaaaaa
# print(c)

############字符串的索引与切片#############
str_demo = "好点学习每天向上"  # 字符串是有序的
# 正序 0--》好 1--》点 2--》学 3--》习 4--》每 5--》天 6-》向 7--》上
# 倒序 -1 -->上   -2-->向  -3-->天 -4-->每  -5 -->习   -6-->学  -7-->点 -8-->好
char0 = str_demo[-4]  # char是字符 character字符
# print(char0)
# 字符串[起始索引:结束索引:步长]
# 其实索引是默认开头   结束索引是2  步长没设置
print(str_demo[:2])  # 好点  0-2 其实是拿的 0号为字符 和 1号位的字符
# 索引是从5开始包含5这个字符   结束索引是默认到结束  步长没设置
print(str_demo[5:])  # 天向上
# 索引是从3开始包括索引3的字符  结束索引是7 但是是到6的位置  步长没设置
print(str_demo[3:7])  # 习每天向
print(str_demo[::2])  # 好学每向
print(str_demo[::1])  # 好点学习每天向上
str_demo = "好点学习，每天向上"
print(str_demo[::3])  # 好习向
print(str_demo[-8:-4])  # 好点学习
print(str_demo[-4:6])  # 每天
print(str_demo[2:7:2])  # 学每向
print(str_demo[:4] + str_demo[5:])

#########字符串格式化#############
# 我叫{小明}，今年{18}岁了
# %s是一个格式符，用来给字符串类型的数据占位
# %s s-->字符串  d -->整数 f-->浮点
print("我叫%s" % "小明")  # 我叫小明
print("我今年%d岁了" % 18)  # 我今年18岁了
# .2f是保留2位小数点
print("我的身高是%.2f米" % 1.76)  # 默认的float类型是6为小数点
# () [] {} bool(1)=True  bool("")=False bool("0.0")=True
print(
    "我叫%s，今年%d岁了,我的身高是%.2f米" % ("小明", 18, 1.81)
)  # 我叫小明，今年18岁了

c = {"name": "小明", "age": 18, "sg": 1.77}
print("我叫%(name)s，今年%(age)d岁了，身高是%(sg).2f米" % c)
