# program to write lambda function which accepts one number and returns true if divisible by 5 

Divisible = lambda No: No % 5 == 0 

def main():

    Value = int(input("Enter a number: "))
    
    Ret = Divisible(Value)
    if (Ret == True):
        print(Value,"is divisible by 5")
    else:
        print(Value,"is divisible by 5")


if __name__ == "__main__":
    main()
