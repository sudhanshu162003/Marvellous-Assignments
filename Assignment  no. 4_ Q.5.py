s = "Python"    # there will be change or we can they will have different value
print(id(s))    
s = s + "3"     # because here "s" becomes Python3, As str are immutable python creates new object and new value
print(id(s))