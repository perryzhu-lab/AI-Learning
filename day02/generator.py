def generate():
    for i in range(5):
        print(f"正在生成第{i}个数据")
        yield i

g =generate()
print("生成器创建完成")

print(next(g))
print(next(g))