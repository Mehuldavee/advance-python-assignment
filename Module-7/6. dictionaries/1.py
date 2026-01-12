# Write a Python program to create a dictionary of 6 key-value pairs. 
d1={}
status = True
while status:
    key = int(input("Enter the key:"))
    value = int(input("Enter the value: "))
    d1[key] = value

    choice = input("do you like to continue: ").lower()
    if choice == 'n':
        status= False
        print(d1)
num =int(input("Enter the num: "))
d1={}
for i in range(num):
    key = int(input("Enter the key:"))
    value = int(input("Enter the value: "))
    d1[key] = value
    print(d1)
    

