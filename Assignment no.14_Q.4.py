Minimum = lambda x, y : x if x < y else y

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    ans  = Minimum(No1, No2)

    print("Minimum number is:", ans)


if __name__ == "__main__":
    main()