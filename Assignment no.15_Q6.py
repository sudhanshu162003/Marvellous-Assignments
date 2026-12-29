from functools import reduce

Minimum = lambda x, y : x if x < y else y

def main():
    Arr = list(map(int, input("Enter numbers: ")))

    ans = reduce(Minimum, Arr)

    print("Minimum element is:", ans)


if __name__ == "_main_":
    main()