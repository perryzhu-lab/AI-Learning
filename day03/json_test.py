import json

messages = [
    {"role": "user", "content": "你好"},
    {"role": "assistant", "content": "有什么可以帮助你的？"},
    {"role": "user", "content": "今天学习JSON"},
]

text = json.dumps(messages, ensure_ascii=False)
print(type(text))
data = json.loads(text)
print(type(data))

assert messages == data, "转换有错误"

with open("./day03/history.json", "w", encoding="utf-8") as f:
    json.dump(messages, f, ensure_ascii=False, indent=4)

with open("./day03/history.json", "r", encoding="utf-8") as f:
    datas = json.load(f)

for data in datas:
    print(f"{data['role']}: {data['content']}")

assert datas == messages


files = ["./day03/history.json", "./day03/broken.json", "./day03/abc.json"]

for file_path in files:
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            json.load(f)
    except FileNotFoundError as e:
        print(f"{file_path}: 文件不存在 {e}")
    except json.JSONDecodeError as e:
        print(f"{file_path}: JSON格式错误 {e}")
    else:
        print(f"{file_path}: 读取成功")
