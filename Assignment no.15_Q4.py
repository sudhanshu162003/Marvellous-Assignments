from functools import reduce

Addition = lambda x, y : x + y

def main():
    Arr = list(map(int, input("Enter numbers: ")))

    ans = reduce(Addition, Arr)

    print("Addition:", ans)


if __name__ == "__main__":
    main()