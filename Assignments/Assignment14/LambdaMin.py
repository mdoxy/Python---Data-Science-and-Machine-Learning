# program to write lambda function which accepts two numbers and returns the minimum

Min = lambda No1, No2: No1 if No1 < No2 else No2

def main():

    Value1 = int(input("Enter 1st number: "))
    Value2 = int(input("Enter 2nd number: "))

    Ret = Min(Value1, Value2)
    print("Minimum number is:", Ret)


if __name__ == "__main__":
    main()
