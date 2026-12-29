# program to write lambda function using reduce which accepts list of numbers numbers and returns product of that numbers 

from functools import reduce

Product = lambda No1, No2: No1 * No2

def main():
    Values = []

    Size = int(input("How many numbers? "))

    for i in range(Size):
        No = int(input("Enter number: "))
        Values.append(No)

    Result = reduce(Product, Values)

    print("Product of all numbers:", Result)

if __name__ == "__main__":
    main()
