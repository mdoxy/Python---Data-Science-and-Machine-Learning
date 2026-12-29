# Program using lambda and filter to accept a list of numbers
# and return numbers divisible by both 3 and 5

Divisible = lambda No: No % 5 == 0 and No % 3 == 0

def main():
    Values = []

    Size = int(input("How many elements? "))

    for i in range(Size):
        No = int(input("Enter a number: "))
        Values.append(No)

    Result = list(filter(Divisible, Values))

    print("Numbers divisible by 3 and 5:", Result)

if __name__ == "__main__":
    main()
