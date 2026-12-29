from functools import reduce

Maximum = lambda x, y : x if x > y else y

def main():
    Arr = list(map(int, input("Enter numbers: ")))

    ans = reduce(Maximum, Arr)

    print("Maximum element is:", ans)


if __name__ == "__main__":
    main()