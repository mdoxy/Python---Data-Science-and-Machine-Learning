'''
Write a program which accepts one number and prints cube of that number 
'''
def Cube(Value):
    return Value * Value * Value

def main():

    Number = int(input("Enter a number: "))
    
    Result = Cube(Number)
    print("Cubed value is: ",Result)

if __name__ == "__main__":
    main()
