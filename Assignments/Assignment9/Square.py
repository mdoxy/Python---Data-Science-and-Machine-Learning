'''
Write a program which accepts one number and prints square of that number 
input - 5
output - 25
'''
def Square(Value):
    return Value * Value

def main():

    Number = int(input("Enter a number: "))
    
    Result = Square(Number)
    print("Squared value is: ",Result)

if __name__ == "__main__":
    main()
