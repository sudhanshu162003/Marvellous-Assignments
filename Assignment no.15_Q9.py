from functools import reduce

Product = lambda x, y : x * y

def main():
    Arr = list(map(int, input("Enter numbers: ")))

    ans = reduce(Product, Arr)

    print("Product is:", ans)

if __name__ == "__main__":
    main()