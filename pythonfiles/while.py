'''x=1;
while x<=10:
      print(x)
      x=x+1
#print sum of n natural numbers:
n=int(input("enter n value"))
s,i=0,1
while i<=n:
    s=s+i
    i=i+1
print(s)

#transfer statements
for i in range(10):
    if i==7:
        print("process is  enough...please break")
        break
    print(i)
#simple program
cart=[10,200,600,10000]
for item in cart:
    if item>500:
        print("process is  enough...please break")
        break
    print(item)
#pass or fail
i=1
n=int(input("enter n value"))
while i<=n:
    s=int(input("enter marks:"))
    if s>=40:
        print("pass")
    else:
        print("fail")
        break;
#using continue keyword
n=[10,20,30,0,40]
for i in n:
    if i<=10:
        print("hey how are you")
        continue
    print("100/{}={}".format(i,100/i))


#list data structure
list=eval(input("enter list:"))
print(list)
print(type(list))
#with list()function
l=list(range(0,10,2))
print(l)
print(type(l))'''

#with split()function
s="learning python is very very easy !!! ..."
l=s.split()
print(l)
print(type(l))
