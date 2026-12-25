def DisplayFactors(No):
    for i in range(1, No + 1):
        if No % i == 0:
            print(i, end=" ")


def main():
    print("Enter a number:")
    Value = int(input())

    DisplayFactors(Value)


if __name__ == "__main__":
    main()