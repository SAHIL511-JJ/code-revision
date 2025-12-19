# Lesson 12: Classes and Objects (OOP Basics)
# ============================================
# Object-Oriented Programming: organizing code as "things" (objects).


# ============================================
# PART 1: What is a Class?
# ============================================
print("--- PART 1: What is a Class? ---")

# A CLASS is a blueprint (like a cookie cutter)
# An OBJECT is the actual thing made from the blueprint (the cookie)

# Think: Class = Car Design, Object = Your actual Honda car


# ============================================
# PART 2: Creating a Simple Class
# ============================================
print("\n--- PART 2: Simple Class ---")

class Dog:
    # Class attribute (shared by all dogs)
    species = "Canis familiaris"
    
    # The __init__ method runs when you create an object
    # 'self' refers to the specific object being created
    def __init__(self, name, age):
        self.name = name    # Instance attribute
        self.age = age      # Instance attribute
    
    # Method (a function inside a class)
    def bark(self):
        print(self.name, "says: Woof!")
    
    def describe(self):
        print(self.name, "is", self.age, "years old.")


# Creating objects (instances of the class)
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

dog1.bark()        # Buddy says: Woof!
dog2.describe()    # Max is 5 years old.

print("Species:", dog1.species)  # Canis familiaris


# ============================================
# PART 3: Modifying Attributes
# ============================================
print("\n--- PART 3: Modifying ---")

dog1.age = 4
print(dog1.name, "is now", dog1.age, "years old.")

# Adding new attribute (Python allows this!)
dog1.color = "brown"
print(dog1.name, "is", dog1.color)


# ============================================
# PART 4: Class with Methods
# ============================================
print("\n--- PART 4: Practical Example ---")

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        print("Deposited Rs.", amount, "- New balance: Rs.", self.balance)
    
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds!")
        else:
            self.balance -= amount
            print("Withdrew Rs.", amount, "- New balance: Rs.", self.balance)
    
    def show_balance(self):
        print(self.owner + "'s balance: Rs.", self.balance)


# Using the class
account = BankAccount("Sahil", 1000)
account.show_balance()
account.deposit(500)
account.withdraw(200)
account.withdraw(2000)  # Should fail


# ============================================
# KEY CONCEPTS:
# ============================================
# class       - Blueprint for creating objects
# object      - Instance of a class
# __init__    - Constructor (runs when object is created)
# self        - Refers to the current object
# attribute   - Variable attached to an object
# method      - Function inside a class
