# Wriite a program which contains one function ChkGreater() that accepts two numbers and prints the greater number 
# input = 10, 20
# greater = 20 is greater 
def ChkGreater(Value1, Value2):

    if (Value1 > Value2):
        return Value1
    else:
        return Value2

def main():

    No1 = int(input("Enter 1st number: "))
    No2 = int(input("Enter 2nd number: "))
    
    Result = ChkGreater(No1, No2)
    print(Result, "is greater")
    
if __name__ == "__main__":
    main()
