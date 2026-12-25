def CheckVowel(ch):
    if ch in ('a', 'e', 'i', 'o', 'u'):
        print("Vowel")
    else:
        print("Consonant")


print("Enter a character:")
ch = input()

CheckVowel(ch)