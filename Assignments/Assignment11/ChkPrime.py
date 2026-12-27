'''write a program which accepts one number and checks whether its prime or not 
input - 11
output - prime number 
'''
def ChkPrime(No):

    if No <= 1:
        return False

    for i in range(2, No):
        if No % i == 0:
            return False

    return True

def main():

    Digit = int(input("Enter a number :"))
    Result = ChkPrime(Digit)

    if (Result == True):
        print("Number is prime")
    else:
        print("Number is not prime")

if __name__ == "__main__":
    main()
