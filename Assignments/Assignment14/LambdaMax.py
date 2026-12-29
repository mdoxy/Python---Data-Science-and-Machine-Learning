# program to write lambda function which accepts two numbers and returns the maximum

Max = lambda No1, No2: No1 if No1 > No2 else No2

def main():

    Value1 = int(input("Enter 1st number: "))
    Value2 = int(input("Enter 2nd number: "))

    Ret = Max(Value1, Value2)
    print("Maximum number is:", Ret)


if __name__ == "__main__":
    main()
