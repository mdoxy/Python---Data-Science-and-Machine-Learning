# program to write lambda function which accepts one number and returns the square of that number 

Square = lambda No1: No1 ** 2

def main():

    Value = int(input("Enter a number: "))
    Ret = Square(Value)
    print("Square is:", Ret)


if __name__ == "__main__":
    main()
