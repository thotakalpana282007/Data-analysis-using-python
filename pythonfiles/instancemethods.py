'''class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display(self):
        print('hi',self.name)
        print('Your marks are:',self.marks)
    def grade(self):
        if self.marks>=60:
            print('You got First Grade')
        elif self.marks>=50:
            print('you got second grade')
        elif self.marks>=35:
            print('You got third grade')
        else:
            print('You are failed')
n=int(input('enter number of students:'))
for i in range(n):
    name=input('Enter name:')
    marks=int(input('enter marks:'))
    s=student(name,marks)
    s.display()
    s.grade()
    print()
class Test:
    count=0
    def __init__(self):
        Test.count=Test.count+1
    @classmethod
    def noofobjects(cls):
        print('The number of objects created for test class:',cls.count)
t1=Test()
t2=Test()
Test.noofobjects()
t3=Test()
t4=Test()
t5=Test()
Test.noofobjects()
class sample:
    @staticmethod
    def add(x,y):
        print("The sum of two values is:",(x+y))
    @staticmethod
    def sub(x,y):
        print("The subtraction of two numbers is:",(x-y))
    @staticmethod
    def avg(x,y):
        print("The average of two numbers is:",(x+y)/2)
sample.add(20,10)
sample.sub(30,20)
sample.avg(5,5)
#Single inheritance
class animal:
    def sound(self):
        print("Animal sound")
class dog(animal):
    def bark(self):
        print("Bark")
d=dog()
d.sound()
d.bark()
#Multiple inheritance
class A:
    def methodA(self):
        print("Method A")
class B:
    def methodB(self):
        print("Method B")
class C(A,B):
    def methodC(self):
        print("Method C")
c=C()
c.methodA()
c.methodB()
c.methodC()
#Multilevel inheritance
class A:
    def methodA(self):
        print("Method A")
class B(A):
    def methodB(self):
        print("Method B")
class C(B):
    def methodC(self):
        print("Method C")
c=C()
c.methodA()
c.methodB()
c.methodC()
#Hierarchical inheritance
class A:
    def methodA(self):
        print("Method A")
class B(A):
    def methodB(self):
        print("Method B")
class C(A):
    def methodC(self):
        print("Method C")
c1=B()
c2=C()
c1.methodA()
c1.methodB()
c2.methodC()
c2.methodA()'''
#Hybrid inheritance
class A:
    def sound(self):
        print("Animal sound")
class B(A):
    def methodB(self):
        print("Method B")
class C:
    def methodC(self):
        print("Method C")
class D(B,C):
    def methodD(self):
        print("Method D")
d=D()
d.methodA()
d.methodB()
d.methodC()




              
