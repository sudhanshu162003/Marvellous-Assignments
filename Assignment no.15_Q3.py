Odd = lambda x : x % 2 != 0

def main():
    Arr = list(map(int, input("Enter numbers: ")))

    ans = list(filter(Odd, Arr))

    print("Odd numbers:", ans )


if __name__ == "__main__":
    main()