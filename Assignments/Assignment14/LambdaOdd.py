# program to write lambda function which accepts one number and returns true if odd otherwise false 

Odd = lambda No: No % 2 != 0 

def main():

    Value = int(input("Enter a number: "))
    
    Ret = Odd(Value)
    if (Ret == True):
        print(Value,"is odd")
    else:
        print(Value,"is even")


if __name__ == "__main__":
    main()
