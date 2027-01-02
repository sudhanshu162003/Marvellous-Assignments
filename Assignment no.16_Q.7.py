def  Chknum(no): 
    if no % 5 == 0:
        return True
    else:
        return False
def main ():

    value = int(input("enter a number : "))


    result = Chknum (value)

    print(result)

if __name__ == "__main__":
    main()