Divisible = lambda x : x % 5 == 0

def main():
    No = int(input("Enter a number: "))

    ans = Divisible(No)

    print("Is number divisible by 5:", ans)


if __name__ == "_main_":
    main()
    
