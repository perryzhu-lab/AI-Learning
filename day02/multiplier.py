def multiplier(x):
    def func(a):
        return a * x

    return func


if __name__ == "__main__":
    double = multiplier(2)
    triple = multiplier(3)

    print(double(5))  # 10
    print(triple(5))  # 15
