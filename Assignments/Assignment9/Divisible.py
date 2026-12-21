'''
Write a program that accepts a number and check whether it's divisible by 3 and 5 
input - 15
output - divisible by 3 and 5 
'''
def Divisible(Value):

    if ((Value % 3 == 0) and (Value % 5 == 0)):
        return True
    else:
        return False
        
def main():
    
    Number = int(input("Enter a number: "))
    
    Result = Divisible(Number)
    if (Result == True):
        print(Number, "is divisible by 3 and 5")
    else:
        print(Number, "is not divisible by 3 and 5")

    
if __name__ == "__main__":
    main()
