# Extras: Decorators
# ===================
# Decorators modify or enhance functions without changing their code.
# Advanced topic, but commonly asked in interviews!


# ============================================
# PART 1: Functions are Objects
# ============================================
print("--- PART 1: Functions are Objects ---")

# In Python, functions can be passed around like any other object

def greet(name):
    return "Hello, " + name + "!"

# Assign function to variable
say_hello = greet
print(say_hello("Sahil"))

# Pass function as argument
def call_twice(func, arg):
    print(func(arg))
    print(func(arg))

call_twice(greet, "World")


# ============================================
# PART 2: Basic Decorator
# ============================================
print("\n--- PART 2: Basic Decorator ---")

# A decorator is a function that takes a function and returns a new function

def my_decorator(func):
    def wrapper():
        print("Before the function runs")
        func()
        print("After the function runs")
    return wrapper

@my_decorator  # This applies the decorator
def say_hello():
    print("Hello!")

say_hello()
# Output:
# Before the function runs
# Hello!
# After the function runs


# ============================================
# PART 3: Decorator with Arguments
# ============================================
print("\n--- PART 3: With Arguments ---")

def my_decorator(func):
    def wrapper(*args, **kwargs):  # Accept any arguments
        print("Calling", func.__name__)
        result = func(*args, **kwargs)
        print("Finished", func.__name__)
        return result
    return wrapper

@my_decorator
def add(a, b):
    return a + b

result = add(3, 5)
print("Result:", result)


# ============================================
# PART 4: Practical Example - Timer
# ============================================
print("\n--- PART 4: Timer Decorator ---")

import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(func.__name__, "took", round(end - start, 4), "seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(0.5)  # Simulate slow operation
    print("Done!")

slow_function()


# ============================================
# PART 5: Built-in Decorators
# ============================================
print("\n--- PART 5: Built-in Decorators ---")

class MyClass:
    @staticmethod      # No 'self', doesn't access instance
    def static_method():
        print("Static method called")
    
    @classmethod       # Gets class as first argument
    def class_method(cls):
        print("Class method called on", cls)
    
    @property          # Access method like an attribute
    def my_property(self):
        return "I'm a property"

MyClass.static_method()
MyClass.class_method()

obj = MyClass()
print(obj.my_property)  # No parentheses needed!
