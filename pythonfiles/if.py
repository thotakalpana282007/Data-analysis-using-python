'''name=input("enter name:")
if name=="kalpana":
    print("Hello kalpana Good morning")
else:
    print("How are you")
#write a program to find biggest of three numbers
a=int(input("enter a value"))
b=int(input("enkalpana
ter b value"))
c=int(input("enter c value"))
if a>b and a>c:
    print("greatest number:",a)
elif b>c and b>a:
    print("greatest number:",b)
else:
    print("greatest number:",c)
#the given number is in english format    
n=int(input("enter any number:"))
if n==1:
    print("ONE")
elif n==2:
    print("TWO")
elif n==3:
    print("THREE")
elif n==4:
    print("FOUR")
elif n==5:
    print("FIVE")
elif n==6:
    print("SIX")
elif n==7:
    print("SEVEN")
elif n==8:
    print("EIGHT")
elif n==9:
    print("NINE")
elif n==0:
    print("ZERO")
else:
    print("enter valid number")

#for loop syntax
#for variable in range():
n=int(input("enter n value:"))
for x in range(n):
    if x%2==0:
        print(x)
for i in range(10,0,-1):
    print(i)
s=input("enter a string:")
for ch in s:
    print(ch,"\n")
for x in range(4):
    for y in range(4):
        print(y,end=" ")
    print(" ")'''
n=int(input("enter n value:"))
for i in range(1,n+1,1):
    print("*"*i)




