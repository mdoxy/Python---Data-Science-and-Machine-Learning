'''
Write a program which accepts one number and prints sums of first n natural numbers
input - 5
output - 1 + 2 + 3 + 4 + 5 = 15 
'''
def Summation(Value):

    i = 1
    Digit = 0
    
    while(i <= Value):
        Digit = Digit + i
        i = i + 1
    
    return Digit    


def main():
    
    Number = int(input("Enter a number: "))

    Result = Summation(Number)
    print(Result)

if __name__ == "__main__":
    main()
