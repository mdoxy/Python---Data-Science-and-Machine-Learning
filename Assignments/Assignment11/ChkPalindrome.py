'''
Write a program which accepts one number and checks Palindrom
'''

def ChkPalindrome(No):
    value = No
    Rev = 0

    while No > 0:
        Digit = No % 10
        Rev = (Rev * 10) + Digit
        No = No // 10

    return value == Rev


def main():

    Value = int(input("Enter a number: "))
    Ret = ChkPalindrome(Value)
    if (Ret == True):
        print("Number is palindrome")
    else:
        print("Number is not palindrome")

if __name__ == "__main__":
    main()
