
'''
write a program which accepts one number and prints factorial of that number
input - 5
output - 1 * 2 * 3 * 4 * 5 = 120
''' 

def Factorial(Value):

    Digit = 1

    for i in range(1, Value + 1):
        Digit = Digit * i

    return Digit


def main():

    Number = int(input("Enter a number: "))

    Result = Factorial(Number)
    print(Result)


if __name__ == "__main__":
    main()
