with open("./day03/history.txt", "w", encoding="utf-8") as f:
    f.write("user: 你好\n")
    f.write("assistant: 有什么可以帮助你的？\n")
    f.write("user: 今天学习Python\n")

with open("./day03/history.txt", "r", encoding="utf-8") as f:
    print(f.read())

    f.seek(0)
    print(f.readline())

    f.seek(0)
    for content in f:
        print(content.strip())

with open("./day03/history.txt", "a", encoding="utf-8") as f:
    f.write("assistant: 今天学习文件操作\n")


try:
    with open("./day03/abc.txt", "r", encoding="utf-8") as f:
        f.read()
except FileNotFoundError as e:
    print(f"文件不存在{e}")

print("程序正常结束")