def ChkCount(No):

    Cnt = 0

    while No > 0:
        No = No // 10
        Cnt = Cnt + 1

    return Cnt


def main():

    Value = int(input("Enter a number: "))
    Ret = ChkCount(Value)
    print("Count of digits is:", Ret)


if __name__ == "__main__":
    main()
