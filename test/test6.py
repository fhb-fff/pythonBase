duck = {
    "output": {
        "explain": "鸭子；鸭肉",
        "picPrompt": "一只黄色的小鸭子在绿色的草地上摇摇摆摆地走着，旁边有一个小水洼，水里还有几只鸭子在游泳",
        "example": [
            {
                "english": "I see a duck in the pond.",
                "chinese": "我在池塘里看到一只鸭子。",
            },
            {"english": "The duck can swim fast.", "chinese": "这只鸭子能游得很快。"},
            {
                "english": "A little duck is following its mother.",
                "chinese": "一只小鸭子正跟着它的妈妈。",
            },
        ],
    }
}

for key, value in duck.items():
    print(f"duck的键：{key} ==== duck的值：{value}")
    output_dict = dict(value)
    for keyopt, valuopt in output_dict.items():
        print(f"exam")
