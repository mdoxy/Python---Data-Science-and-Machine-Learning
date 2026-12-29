# program to write lambda function using filter which accepts list of numbers numbers and returns list of even numbers 

Even = lambda No : No%2 == 0 

def main():
    Values = []

    Size = int(input("How many numbers? "))

    for i in range(Size):
        No = int(input("Enter number: "))
        Values.append(No)

    FValue = list(filter(Even, Values))

    print("Original list:", Values)
    print("Even list:", FValue)
    

if __name__ == "__main__":
    main()
