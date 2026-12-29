Even = lambda x : x % 2 == 0

def main():
    No = int(input("Enter a number: "))

    ans = Even(No)

    print("Is number even:", ans)


if __name__== "__main__":
    main()