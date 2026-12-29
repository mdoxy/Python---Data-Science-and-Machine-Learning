# program to write lambda function which accepts one number and returns true if even otherwise false 

Even = lambda No: No % 2 == 0 

def main():

    Value = int(input("Enter a number: "))
    
    Ret = Even(Value)
    if (Ret == True):
        print(Value,"is even")
    else:
        print(Value,"is odd")


if __name__ == "__main__":
    main()
