'''class student:
This is kalpana
print(student.__doc__)
help(student)

class student:
    def __init__(self):
        self.name='Kalpana'
        self.age=17
        self.marks=100
    def talk(self):
        print("Hello I am",self.name)
        print("My age is",self.age)
        print("My marks are",self.marks)
s=student()
s.talk()
class student:
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
    def talk(self):
        print("Hello I am",self.name)
        print("My age is",self.age)
        print("My marks are",self.marks)
name=input("enter name:")
a=int(input("enter age:"))
m=int(input("enter marks:"))
s=student(name,a,m)
s.talk()

class Test:
    def __init__(self):
        print("Constructor")
    def m1(self):
        print("Method execution")
t1=Test()
t2=Test()
t1.m1()

class student:
    def __init__(self,name,rollno):
        #instance variables created inside constructor using self
        self.name=name
        self.rollno=rollno
        self.age=12
        print("inside constructor")
        print("Name:",self.name)
        print("Rollno:",self.rollno)
        print("Age:",self.age)
        print(self.__dict__)
    def update_marks(self,marks):
        #2.instance variable created/modified inside instance method using self
        self.marks=marks
        print("\ninside instance method:")
        print(f"{self.name}'s Marks updated to:",self.marks)
    def remove_age(self):
        #deleting instance variable inside the class
        del self.age
        print("age instance variable is deleted")
        print(self.__dict__)
#creating object of student
s1=student("Anil",101)
s1.update_marks(100)
#3.Accessing and modifying instance variables from outside the cass using object referencej
print("\nOutside of class:")
print("Name(before):",s1.name)

#Modifying instance variable
s1.name="Anil Kumar"
print("Name(after):",s1.name)

#calling instance method to add/update marks
s1.update_marks(85)

#Accessing newly added instance variable(marks) from outside
print("Marks(outside):",s1.marks)
s1.remove_age()
#print(s1.age)
#delete instance variable outside the class
del s1.marks
print("\nAfter deleting 'marks' from outside the class:")
print(s1.__dict__)
s2=student("kalpana",102)
s2.update_marks(20)
print(s2.__dict__)
class Test:
    def __init__(self):
        self.y=20
    x=10
t1=Test()
t2=Test()
print('t1:',t1.x,t1.y)
print('t2:',t2.x,t2.y)
Test.x=888
t1.y=999
print('t1:',t1.x,t1.y)
print('t2:',t2.x,t2.y)'''

class count:
    x=0
    def __init__(self):
        count.x+=1
t1=count()
t2=count()
print(count.x)








