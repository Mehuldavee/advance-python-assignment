# Write a Python program to sort a list using both sort() and sorted(). 


num = int(input("num: "))
l1=[] 
for i in range(num):
    n1 = int(input("n1: "))
    l1.append(n1)
print(l1)
l1.sort(reverse=True) 
print(l1)
l1.sort(reverse= False) 
print(l1)
l4 = sorted(l1)
print(l4)