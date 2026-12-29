Odd = lambda x : x % 2 != 0

def main():
    No = int(input("Enter a number: "))

    ans = Odd(No)

    print("Is number odd:", ans)


if __name__ == "__main__":
    main()