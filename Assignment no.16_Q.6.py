def Chknum (no):
    if no > 0 :
        print("print positive")
    elif no < 0 :
        print(" print negative ")
    else :
        print("zero")

def main() :
    Value = int(input("enter a number : "))
    Chknum (Value)

if __name__ =="__main__":
    main()