a = 10
b = 10
print(id(a))   # Same memory address
print(id(b))   # Same memory address

a = [10]
b = [10]
print(id(a))   # Different address
print(id(b))   # Different address

#In the first case, 10 is an int, which is immutable. Python reuses immutable objects, 
#so a and b both point to the same object and id() shows the same address.
#In the second case, lists are mutable, 
#so Python allocates separate memory for each list and id() shows different addresses.
