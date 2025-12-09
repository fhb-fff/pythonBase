import wordcloud
import numpy as np
from PIL import Image

picture = Image.open("library/wukong.png")

mk = np.array(picture)

# 创建词云对象
wc = wordcloud.WordCloud(
    font_path="library/hanyishiwei55u.ttf",
    mask=mk,
    max_words=500,
    background_color="white",
)
file = open(r"library/西游记概要.txt", encoding="utf-8")
xy_str = file.read()
file.close()
wc.generate(xy_str)
wc.to_file("library/wukong1.jpg")
