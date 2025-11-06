#operator overloading

class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __add__(self,other):
        return Point(self.x+other.x,self.y+other.y)
    def __str__(self):
        return f"({self.x},{self.y})"
p1=Point(1,2)
p2=Point(3,4)
print(p1+p2)
    
class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __add__(self,other):
        return Point(self.x+other.x,self.y+other.y)
    def __str__(self):
        return f"({self.x},{self.y})"
p1=Point(1,2)
p2=Point(3,4)
p3=Point(0,0)
p3=p1+p2
#print(p1+p2)

class Student:
    def __init__(self,name,rollno):
        self.name=name
        self.rollno=rollno
    def __eq__(self,other):
        return (self.rollno==other.rollno and self.name==other.name)
s1=Student("Kalpana",448)
s2=Student("Kalpana",448)
print(s1==s2)

#print("10") if 10<1 else print("20")
#named method overloading,default arguments
class Demo:
    def greet(self,name=None):
        if name:
            print(f"Hello,{name}!")
        else:
            print("Hello!")
obj=Demo()
obj.greet()
obj.greet("kalpana")

#Variable length overloading
class Calculator:
    def add(self,*args):
        return sum(args)
c=Calculator()
print(c.add(2))
print(c.add(2,3))
print(c.add(1,2,3))

#constructor overloading(not directly supported by python)
class Demo:
    def __init__(self,name=None,rollno=None):
        if name and rollno:
            print(f"Name:{name},Rollno:{rollno}")
        elif name:
            print(f"Name:{name}")
        elif rollno:
            print(f"Rollno:{rollno}")
        else:
            print("No details")
s1=Demo()
s2=Demo("Kalpana",448)
s3=Demo("Hema")
s4=Demo(None,353)

#Exception handling try-except
try:
    n=int(input("enter a number:"))
    print(f"You entered:{n}")
except ValueError:
    print("That's not a valid number! Please enter an integer")
    print("Program continues after the try-except block:")

try:
    #code that may raise an exception
    x=10/0
except ZeroDivisionError:
    print("Cannot divide by Zero")

#optional clauses
#else->runs if no exception occurs
#finally->always runs(used for cleanup)
try:
    n=int(input("enter a number:"))
    print(10/n)
except ZeroDivisionError:
    print("Cannot divide by Zero")
except ValueError:
    print("That's not a valid number!")
else:
    print("No exceptions ocuured")
finally:
    print("Execution completed")
