# Lesson 13: Inheritance
# =======================
# Inheritance lets you create a new class based on an existing one.
# The new class "inherits" all attributes and methods of the parent.


# ============================================
# PART 1: Basic Inheritance
# ============================================
print("--- PART 1: Basic Inheritance ---")

# Parent class (also called Base class or Superclass)
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        print(f"{self.name} makes a sound.")
    
    def sleep(self):
        print(f"{self.name} is sleeping... Zzz")


# Child class (also called Derived class or Subclass)
class Dog(Animal):  # Dog inherits from Animal
    def speak(self):  # Override the parent method
        print(f"{self.name} says: Woof!")


class Cat(Animal):
    def speak(self):
        print(f"{self.name} says: Meow!")


# Usage
dog = Dog("Buddy")
cat = Cat("Whiskers")

dog.speak()   # Buddy says: Woof!
cat.speak()   # Whiskers says: Meow!
dog.sleep()   # Inherited from Animal: Buddy is sleeping... Zzz


# ============================================
# PART 2: Using super()
# ============================================
print("\n--- PART 2: super() ---")

# super() calls the parent class's methods

class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def info(self):
        print(f"Vehicle: {self.brand} {self.model}")


class Car(Vehicle):
    def __init__(self, brand, model, fuel_type):
        # Call parent's __init__ first
        super().__init__(brand, model)
        # Then add child-specific stuff
        self.fuel_type = fuel_type
    
    def info(self):
        super().info()  # Call parent's info
        print(f"Fuel: {self.fuel_type}")


my_car = Car("Toyota", "Camry", "Petrol")
my_car.info()


# ============================================
# PART 3: Multiple Inheritance
# ============================================
print("\n--- PART 3: Multiple Inheritance ---")

# A class can inherit from multiple parents

class Flyer:
    def fly(self):
        print("Flying high!")

class Swimmer:
    def swim(self):
        print("Swimming fast!")

class Duck(Flyer, Swimmer):  # Inherits from BOTH
    def quack(self):
        print("Quack quack!")


duck = Duck()
duck.fly()    # From Flyer
duck.swim()   # From Swimmer
duck.quack()  # Own method


# ============================================
# PART 4: Checking Inheritance
# ============================================
print("\n--- PART 4: isinstance & issubclass ---")

print(f"Is dog an Animal? {isinstance(dog, Animal)}")      # True
print(f"Is Dog a subclass of Animal? {issubclass(Dog, Animal)}")  # True


# ============================================
# KEY CONCEPTS:
# ============================================
# Parent/Base class   - The original class
# Child/Derived class - The new class that inherits
# Override            - Child replaces parent's method
# super()             - Call parent's method from child
# isinstance()        - Check if object is of a class
# issubclass()        - Check if class inherits from another
