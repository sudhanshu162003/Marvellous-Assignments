def ADD (No1 ,No2) :
    ans = No1 + No2 
    return ans


def main () :
    Value1 = int(input("enter a number :"))
    Value2 = int(input("enter a number :"))

    result = ADD (Value1 ,Value2)


    print("Addition is", result)


if __name__ == "__main__":
    main()