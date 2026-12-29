# program to write lambda function using reduce which accepts list of numbers numbers and returns addition of that numbers 

from functools import reduce

Add = lambda No1, No2: No1 + No2

def main():
    Values = []

    Size = int(input("How many numbers? "))

    for i in range(Size):
        No = int(input("Enter number: "))
        Values.append(No)

    Result = reduce(Add, Values)

    print("Sum of all numbers:", Result)

if __name__ == "__main__":
    main()
