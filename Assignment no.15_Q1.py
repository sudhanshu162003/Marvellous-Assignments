Square = lambda x : x * x

def main():
    Arr = list(map(int, input("Enter numbers: ")))

    ans = list(map(Square, Arr))

    print("Squares:", ans)


if __name__ == "__main__":
    main()