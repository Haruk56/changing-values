a = int(input("Enter a number "))
b = int(input("Enter another number "))
c = int(input("Enter one last number ")) 

if a > b :
    a , b = b , a
if b > c : 
    b , c = c , b
if a > b :
    a , b = b , a
print(f"The ascending are {a , b , c}")