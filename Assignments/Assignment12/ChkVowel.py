'''
Write a program which accepts one character and checks whether it is vowel or consonant
'''

def ChkVowel(Val):
    
    vowels = ('a','e','i','o','u')

    if (Val in vowels):
        return 1
    else:
        return 0

    

def main():

    Value = (input("Enter a character: "))
    Ret = ChkVowel(Value)

    if (Ret == 1):
        print("Character is vowel")
    else:
        print("Character is not vowel")

if __name__ == "__main__":
    main()
