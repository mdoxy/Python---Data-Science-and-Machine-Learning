'''
write a program which accepts one number and prints all the odd numbers till that number
input - 10
output - 1 3 5 7 9
''' 
def ChkOdd(Value):

    lst = []
    i = 1

    for i in range(1, Value + 1):
        if (i % 2 != 0):
            lst.append(i)
            
        else:
            pass

    return lst


    
def main():

    Number = int(input("Enter a number: "))

    Result = ChkOdd(Number)
    print(Result)

if __name__ == "__main__":
    main()
