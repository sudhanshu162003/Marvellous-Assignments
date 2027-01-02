def ChkLen(Name):
    return len(Name)


def main():
    Value = input("Enter your name: ")

    Result = ChkLen(Value)

    print("Length of name is:", Result)


if __name__ == "__main__":
    main()