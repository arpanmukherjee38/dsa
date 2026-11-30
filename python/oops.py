# class Dog:
#     pass
# buddy = Dog()
# max_dog = Dog()

# print(type(buddy))
# print(buddy is max_dog)





#The __init__ Method and self
# class Dog:
#     def __init__(self,name,breed):
#         self.name = name
#         self.breed = breed
    
            
# buddy = Dog("Buddy","Labrador")
# max_dog = Dog("Max","Beagle")

# print(buddy.breed)
# print(max_dog.name)






#Attributes: Instance Variables vs. Class Variables
# class Dog:
#     # CLASS VARIABLE — shared by every Dog object
#     species = "Canis familiaris"
    
#     def __init__(self, name, age):
#          # INSTANCE VARIABLES — unique to each Dog object
#         self.name = name
#         self.age = age
        
# buddy = Dog("Buddy",3)
# max_dog=Dog("Max",5)

# print(buddy.species)
# print(max_dog.species) # same output for both

# print(buddy.name)
# print(max_dog.name) # Prints only individual names


# # Changing a class variable via the CLASS affects all objects
# Dog.species = "Canis lupus familiaris"
# print(buddy.species)
# print(max_dog.species)



# # But assigning it via an INSTANCE only creates a new instance variable
# # that shadows the class variable for THAT object alone
# buddy.species = "Special Breed"
# print(buddy.species)
# print(max_dog.species)






#Methods
# class Circle:
#     pi = 3.14159 # class variable
    
    
#     def __init__(self,radius):
#         self.radius = radius #instance variable
        
#     # INSTANCE METHOD — operates on a specific object's data (uses self)  
#     def area(self):
#         return Circle.pi * (self.radius **2)
       
#     # CLASS METHOD — operates on the class itself, not one object  
#     @classmethod
#     def from_diameter(cls, diameter):
#         return cls(diameter /2)
      
#     # STATIC METHOD — doesn't need self or cls; just lives here for organization
#     @staticmethod
#     def is_valid_radius(value):
#         return value>0

# c1 = Circle(5)
# print(c1.area())

# c2 = Circle.from_diameter(10) # alternate constructor
# print(c2.radius)

# print(Circle.is_valid_radius(c2.radius))
    
    
    
    


#Four PIllars of OOP

#Encapsulation
# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner =owner
#         self.__balance = balance #private
        
#     def deposit(self, amount):
#         if amount<=0:
#             print("Deposit ammount must be positive")
#             return
        
#         self.__balance += amount # x -> public, _x -> protected, __x->private
#         print(f"Deposited {amount}. New balance:{self.__balance}")
        
#     def withdrawl(self,amount):
#         if amount > self.__balance:
#             print("Insufficient Balance!")
#             return
#         self.__balance -=amount
#         print(f"Withdrew {amount}. New Balance: {self.__balance}")
        
#     def get_balance(self):
#         string = "you current balance"
#         return string, self.__balance
    
# account = BankAccount("Arpan",1000)
# account.deposit(500)
# account.withdrawl(200)
# print(account.get_balance())



# @property : Methods
# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance
        
#     @property # acts like a read-only attribute
#     def balance(self):
#         return self.__balance
    
#     @balance.setter # validation runs even though it LOOKS like a plain assignment
#     def balance(self, value):
#         if value<0:
#             raise ValueError("Balance can not be negative")
#         self.__balance = value
        

# acc = BankAccount(1000)
# print(acc.balance)
# acc.balance = 500




#Abstraction

# from abc import ABC, abstractmethod


# class PaymentMethod(ABC):
#     @abstractmethod
#     def pay(self,ammount):
#         pass
    
    
# class CreditCardPayment(PaymentMethod):
#     def pay(self,ammount):
#         print(f"Paid {ammount} using Credit Card.")
        

# class UpiPayment(PaymentMethod):
#     def pay(self,ammount):
#         print(f"paid {ammount} using UPI.")
        
        
# methods = [CreditCardPayment(), UpiPayment()]

# for method in methods:
#     method.pay(500)
    
# payment = PaymentMethod() # TypeError! Can't instantiate an abstract class
# payment.pay(500)






#Inheritance

# #Parent Class:
# class Animal:
#     def __init__(self,name):
#         self.name = name
        
#     def eat(self):
#         print(f"{self.name} is eating.")
        
#     def make_sound(self):
#         print(f"{self.name} makes a generic animal sound.")
        
        
# #Children Class:
# class Dog(Animal):
#     def __init__(self, name, breed):
#         super().__init__(name)  # calls the PARENT's __init__ to set up 'name'
#         self.breed = breed # then adds Dog-specific data
        
#     def make_sound(self): # OVERRIDING the parent's method
#         print(f"{self.name} braks: woof!")
        
#     def fetch(self): # a NEW method, only Dogs have this
#         print(f"{self.name} fetches the ball.")
        

# class Cat(Animal):
#     def make_sound(self):
#         print(f"{self.name} meows: Meow!")
        
        
# buddy = Dog("Buddy", "Labrador")
# whiskers = Cat("Whiskers")


# buddy.eat()  # inherited from Animal → "Buddy is eating."
# buddy.make_sound() # overridden in Dog     → "Buddy barks: Woof!"
# buddy.fetch()   # unique to Dog  → "Buddy fetches the ball."

  
# whiskers.make_sound()  # inherited from Animal → "Whiskers is eating."
# whiskers.eat() # overridden in Cat     → "Whiskers meows: Meow!"








# Polymorphism:


# class Animal:
#     def __init__(self,name):
#         self.name = name
        
#     def make_sound(self):
#         raise NotImplementedError("Subclasss must implement this ")
    
    
# class Dog(Animal):
#     def make_sound(self):
#         return f"{self.name}: Woof!"
    
# class Cat(Animal):
#     def make_sound(self):
#         return f"{self.name} Meow!"
    
# class Cow(Animal):
#     def make_sound(self):
#         return f"{self.name}: MOO!"
    
    
# animals = [Dog("Buddy"), Cat("Whiskers"), Cow("Bessie")]

# # THE SAME LOOP, THE SAME METHOD CALL — but each object behaves differently.
# # This is polymorphism: uniform interface, diverse behavior.
# for animal in animals:
#     print(animal.make_sound())








#Polymorphism : Duck Typing
class Duck:
    def sound(self):
        return "Quack"
    
class Robot:
    def sound(self):
        return "Beep Beep!"
    
def make_it_call(thing):
    print(thing.sound())
    
    
make_it_call(Duck())
make_it_call(Robot())