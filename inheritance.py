# class Animal:
#     def speak(self):
#         print("animal sound")

# class dog(Animal): 
#     def bark(self):
#         print("dog bark")

# d=dog()
# d.speak()
# d.bark()   

# class Person:
#  def __init__(self,name):
#   self.name=name 

#  def show_info(self):
#   print(f"name:{self.name}")

# class Student(Person):
#  def __init__(self,name,roll):
#   super().__init__(name)
#   self.roll=roll

#  def display(self):
#    print(f"rollno:{self.roll}")

# s1 = Student("rahul", 12)
# s1.display()
# s1.show_info()

#MUTIPLE INHERITANCE-----
# class Teacher:
#  def __init__(self,name):
#   self.name=name

# class Employee:
#    def __init__(self,salary):
#     self.salary=salary


# class Staff(Teacher,Employee):
#  def __init__(self,name,salary,department):
#    Teacher.__init__(self,name)
#    Employee.__init__(self,salary)
#    self.department=department

#  def show(self):
#    print(f"Name:{self.name}, Salary:{self.salary}, Department:{self.department}")


# s=Staff("moni",6000,"HR")  
# s.show()

#hierachial----
# class Animal:
#     def __init__(self,name):
#         self.name=name
#     def show(self):
#         print(f"Name:{self.name}")
# class Dog(Animal):
#     def __init__(self, name,breed):
#         super().__init__(name)  
#         self.breed=breed
#     def show(self):
#         print(f"dog breed:{self.breed}")    
# class Bird(Animal):
#     def __init__(self,name,color):
#         super().__init__(name) 
#         self.color=color
#     def show(self):
#         print(f"bird color:{self.color}")

# dog= Dog("monti","puppy")
# dog.show()
# bird= Bird("sparrow","white")
# bird.show()

#HYBRID------
# class Person:
#     def __init__(self,name):
#       self.name=name

# class Manager(Person):
#    def manage(self):
#     print(f"{self.name}is manager")

# class Employee(Person):
#    def work(self):
#       print(f"{self.name} is working")

# class trainer:
#    def __init__(self,age):
#       self.age=age
#    def train(self):
#        print(f"trainer age:{self.age}") 

# class Team(trainer):
#    def __init__(self, age,lead):
#      super().__init__(age)
#      self.lead=lead
#    def leads(self):  
#     print(f"leads:{self.lead}")

# t1=Team(21,"people")
# t1.leads()
# t1.train()
# m1=Manager("moni")
# m1.manage()
# e1=Employee("moni")
# e1.work()







  