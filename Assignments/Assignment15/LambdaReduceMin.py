# program to write lambda function using reduce which accepts list of numbers numbers and returns minimum of that numbers 

from functools import reduce

Min = lambda No1, No2: No1 if No1 < No2 else No2

def main():
    Values = []

    Size = int(input("How many numbers? "))

    for i in range(Size):
        No = int(input("Enter number: "))
        Values.append(No)

    Result = reduce(Min, Values)

    print("Minimum number is:", Result)

if __name__ == "__main__":
    main()
