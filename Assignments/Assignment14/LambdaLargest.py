# program to write lambda function which accepts three numbers and returns largest

Largest = lambda No1, No2, No3: No1 if No1 > No2 and No1 > No3 else (No2 if No2 > No3 else No3)

def main():

    Value1 = int(input("Enter 1st number: "))
    Value2 = int(input("Enter 2nd number: "))
    Value3 = int(input("Enter 3rd number: "))
    
    Ret = Largest(Value1,Value2,Value3)
    print("Largest is: ",Ret)
    

if __name__ == "__main__":
    main()
