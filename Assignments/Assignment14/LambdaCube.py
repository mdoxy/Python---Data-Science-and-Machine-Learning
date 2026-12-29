# program to write lambda function which accepts one number and returns the cube of that number 

Cube = lambda No1: No1 ** 3

def main():

    Value = int(input("Enter a number: "))
    Ret = Cube(Value)
    print("Cube is:", Ret)


if __name__ == "__main__":
    main()
