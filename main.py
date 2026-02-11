# Write a program to create a class with name Student and perform the following tasks -
#  Declare a variable grade Print a sentence inside the class Create an object of class student and 
# see the output

class Student:
    def __init__(self,grade):
        self.grade=grade
    def display(self):
        print("My Grade is",self.grade)
s=Student("97%")
s.display()
