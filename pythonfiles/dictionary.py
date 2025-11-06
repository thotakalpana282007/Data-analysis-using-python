'''d=dict()
d[100]="kalpana"
d[200]="hema"
d[300]="harshini"
print(d)
d={100:"kalpana",200:"hema"}
print(d)
print(d[100])
#print(d[400])this line throwing an key error.
d.update({200:"hema harshini"})
print(d)
d[200]="hema"
print(d)
del d[100]
print(d)
#del d[400] this line throwing an key error beacause 400 key not present in the dict.
print(d)
d={100:"kalpana",200:"hema"}
print(d.get(100))
print(d.get(300))
print(d.get(300,"guest"))'''
def display():
    print("hello")
def sum(a,b):
    c=a+b
    s=a-b
    return c,s
display()
a,b=sum(30,20)
print(a,b)

