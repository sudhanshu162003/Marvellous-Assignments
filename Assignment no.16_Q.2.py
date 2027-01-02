def ChkNum(No): 
    if No % 2 == 0:
        print("even number")
    else:
        print(" odd number")


def main ():
    Value = int( input( "enter a number : "))
    ChkNum(Value)

if __name__ == "__main__":
    main()