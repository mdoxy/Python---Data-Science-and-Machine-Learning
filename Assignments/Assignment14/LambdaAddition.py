# program to write lambda function which accepts one number and returns true if divisible by 5 

Addition = lambda No1, No2: No1 + No2 

def main():

    Value1 = int(input("Enter 1st number: "))
    Value2 = int(input("Enter 2nd number: "))
    
    Ret = Addition(Value1, Value2)
    print("Addition is: ",Ret)
    

if __name__ == "__main__":
    main()
