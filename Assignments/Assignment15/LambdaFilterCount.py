# program to write lambda function using filter which accepts list of numbers numbers and returns count of even numbers 

Count = lambda No : No%2 == 0 

def main():
    Values = []

    Size = int(input("How many numbers? "))

    for i in range(Size):
        No = int(input("Enter number: "))
        Values.append(No)

    FValue = list(filter(Count, Values))

    print("Original list:", Values)
    print("Count of even numbers:", len(FValue))
    

if __name__ == "__main__":
    main()
