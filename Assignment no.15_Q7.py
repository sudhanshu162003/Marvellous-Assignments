Length = lambda x : len(x) > 5

def main():
    Arr = input("Enter strings: ")

    ans = list(filter(Length, Arr))

    print("Strings having length greater than 5:", ans)


if __name__ == "__main__":
    main()