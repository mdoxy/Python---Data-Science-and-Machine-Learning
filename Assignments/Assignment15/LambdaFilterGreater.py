# Program using lambda and filter to accept a list of strings
# and return strings having length greater than 5

Greater = lambda Val: len(Val) > 5

def main():
    Values = []

    Size = int(input("How many elements? "))

    for i in range(Size):
        Str = input("Enter string: ")
        Values.append(Str)

    Result = list(filter(Greater, Values))

    print("Strings with length greater than 5:", Result)

if __name__ == "__main__":
    main()
