'''
program which accepts one number and prints sum of digits 
'''

def ChkSum(No):

    Cnt = 0
    Sum = 0

    while No > 0:
        Digit = No % 10
        Sum = Sum + Digit
        No = No // 10

    return Sum


def main():

    Value = int(input("Enter a number: "))
    Ret = ChkSum(Value)
    print("Count of digits is:", Ret)


if __name__ == "__main__":
    main()
