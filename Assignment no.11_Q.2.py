def main():
   num = int(input("enter a number : "))
   count = 0
   while num > 0 :
      num = num // 100
      count = count  + 1  


   print( "number of digits : ", count )
 
    
if __name__ == "__main__":
   main()