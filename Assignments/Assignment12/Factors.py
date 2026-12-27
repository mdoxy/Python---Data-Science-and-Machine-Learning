def Factor(No):

    Factors = []

    for i in range(1, No + 1):
        if (No % i == 0):
            Factors.append(i)

    return Factors


def main():

    Value = int(input("Enter a number: "))
    Ret = Factor(Value)
    print("Factors are:", Ret)


if __name__ == "__main__":
    main()
