'''
Write a program that accepts a number and prints multiplication table of that number
input - 4
output - 4 8 12 16 20 24 28 32 36 40 
'''
def Table(Value):

    lst = []
    i = 1
    
    while(i <= 10):
        Digit = Value * i
        lst.append(Digit)
        i = i + 1

    return lst 
    

def main():

    Number = int(input("Enter a number:"))

    Result = Table(Number)
    print(Result)

if __name__ == "__main__":
    main()
