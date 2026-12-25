def DisplayReverse(No):
    for i in range(No, 0, -1):
        print(i, end=" ")


def main():
    print("Enter a number:")
    Value = int(input())

    DisplayReverse(Value)


if __name__ == "__main__":
    main()