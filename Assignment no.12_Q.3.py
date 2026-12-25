def Arithmetic(No1, No2):
    print("Addition:", No1 + No2)
    print("Subtraction:", No1 - No2)
    print("Multiplication:", No1 * No2)
    print("Division:", No1 / No2)


def main():
    print("Enter first number:")
    A = int(input())

    print("Enter second number:")
    B = int(input())

    Arithmetic(A, B)


if __name__ == "__main__":
    main()