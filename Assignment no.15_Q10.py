Even = lambda x : x % 2 == 0

def main():
    Arr = list(map(int, input("Enter numbers: ")))

    ans = len(list(filter(Even, Arr)))

    print("Count of even numbers:",ans)

if __name__ == "__main__":
    main()