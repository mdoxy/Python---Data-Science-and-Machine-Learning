# program to write lambda function using map which accepts list of numbers numbers and returns list of square of all numbers 

Square = lambda No : No**2 

def main():
    Values = []

    Size = int(input("How many numbers? "))

    for i in range(Size):
        No = int(input("Enter number: "))
        Values.append(No)

    MValue = list(map(Square, Values))

    print("Original list:", Values)
    print("Squared list:", MValue)
    

if __name__ == "__main__":
    main()
