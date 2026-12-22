'''
write a program which accepts one number and prints all the even numbers till that number
input - 10
output - 2 4 6 8 10
''' 
def Even(Value):

    lst = []
    i = 1

    for i in range(1, Value + 1):
        if (i % 2 == 0):
            lst.append(i)
            
        else:
            pass

    return lst


    
def main():

    Number = int(input("Enter a number: "))

    Result = Even(Number)
    print(Result)

if __name__ == "__main__":
    main()
