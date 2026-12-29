Divisible = lambda x : x % 3 == 0 and x % 5 == 0

def main():
    Arr = list(map(int, input("Enter numbers: ")))

    ans = list(filter(Divisible, Arr))

    print("Numbers divisible by 3 and 5:", ans)


if __name__ == "__main__":
    main()