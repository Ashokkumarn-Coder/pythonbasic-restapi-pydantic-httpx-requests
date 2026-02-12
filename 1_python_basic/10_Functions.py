# ============================================================================
# 1. FUNCTION SCOPE
# ============================================================================

"""
Variables have different scopes: global, local, and nonlocal.
Scope determines where a variable can be accessed.
"""

# Global variable - accessible everywhere
global_var = "global"


def my_function():
    """Function demonstrating scope"""
    # Local variable - accessible only within function
    local_var = "local"
    print(f"Inside function - global_var: {global_var}")
    print(f"Inside function - local_var: {local_var}")


my_function()
print(f"Outside function - global_var: {global_var}")
# print(local_var)  # Error: local_var is not defined

# Accessing global variable
count = 0


def increment():
    """Increment global count"""
    global count  # Declare we're using global variable
    count += 1


increment()
print(f"Count: {count}")  # Output: 1


# Nonlocal variable - accessible in nested function
def outer_function():
    """Outer function with nested function"""
    outer_var = "outer"

    def nested_function():
        """Nested function"""
        nonlocal outer_var  # Access variable from enclosing scope
        outer_var = "modified"
        print(f"Nested function - outer_var: {outer_var}")

    print(f"Before nested - outer_var: {outer_var}")
    nested_function()
    print(f"After nested - outer_var: {outer_var}")


outer_function()

# ============================================================================
# 2. RECURSIVE FUNCTIONS
# ============================================================================

"""
Recursive functions call themselves.
They must have a base case to avoid infinite recursion.
"""

# Factorial using recursion
def factorial(n):
    """Calculate factorial recursively"""
    if n == 0:  # Base case
        return 1
    return n * factorial(n - 1)  # Recursive case

print(f"Factorial of 5: {factorial(5)}")  # Output: 120

# Fibonacci using recursion
def fibonacci(n):
    """Calculate nth Fibonacci number recursively"""
    if n <= 1:  # Base case
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)  # Recursive case

print("Fibonacci sequence:")
for i in range(10):
    print(f"  F({i}) = {fibonacci(i)}")

# Sum of list using recursion
def sum_list(lst):
    """Sum list elements recursively"""
    if len(lst) == 0:  # Base case
        return 0
    return lst[0] + sum_list(lst[1:])  # Recursive case

numbers = [1, 2, 3, 4, 5]
print(f"Sum of {numbers}: {sum_list(numbers)}")  # Output: 15

# ============================================================================
# 10. DOCSTRINGS
# ============================================================================

"""
Docstrings document functions.
They are accessed using help() or .__doc__
"""


def function_name():
    """This is a docstring describing the function."""
    pass


# Example: Well-documented function
def calculate_area(length, width):
    """
    Calculate the area of a rectangle.

    Parameters:
    length (float): Length of the rectangle
    width (float): Width of the rectangle

    Returns:
    float: Area of the rectangle
    """
    return length * width


# Accessing docstring
print(calculate_area.__doc__)
# help(calculate_area)  # Also shows docstring


# ============================================================================
# 11. TYPE HINTS (Python 3.5+)
# ============================================================================

"""
Type hints indicate expected types for parameters and return values.
They don't enforce types but help with documentation and IDE support.
"""


# Function with type hints
def add(a: int, b: int) -> int:
    """Add two integers"""
    return a + b


result = add(5, 3)
print(f"5 + 3 = {result}")  # Output: 8

# Multiple types
from typing import Union, List


def process_data(data: Union[int, str]) -> str:
    """Process integer or string data"""
    return str(data)


# List type hint
def sum_numbers(numbers: List[int]) -> int:
    """Sum list of integers"""
    return sum(numbers)


print(f"Sum: {sum_numbers([1, 2, 3, 4, 5])}")  # Output: 15


# ============================================================================
# 12. PRACTICAL EXAMPLES
# ============================================================================

# Example 1: Calculator functions
def calculator(operation, a, b):
    """Simple calculator"""
    operations = {
        "add": lambda x, y: x + y,
        "subtract": lambda x, y: x - y,
        "multiply": lambda x, y: x * y,
        "divide": lambda x, y: x / y if y != 0 else "Cannot divide by zero"
    }
    return operations.get(operation, lambda x, y: "Invalid operation")(a, b)


print("\nCalculator:")
print(f"  10 + 5 = {calculator('add', 10, 5)}")
print(f"  10 - 5 = {calculator('subtract', 10, 5)}")
print(f"  10 * 5 = {calculator('multiply', 10, 5)}")
print(f"  10 / 5 = {calculator('divide', 10, 5)}")


# Example 2: Data validation
def validate_email(email: str) -> bool:
    """Validate email format"""
    return "@" in email and "." in email.split("@")[1]


emails = ["user@example.com", "invalid", "test@domain"]
print("\nEmail validation:")
for email in emails:
    print(f"  {email}: {validate_email(email)}")


# Example 3: Higher-order function
def apply_operation(numbers, operation):
    """Apply operation to list of numbers"""
    return [operation(num) for num in numbers]


numbers = [1, 2, 3, 4, 5]
squares = apply_operation(numbers, lambda x: x ** 2)
cubes = apply_operation(numbers, lambda x: x ** 3)

print(f"\nNumbers: {numbers}")
print(f"Squares: {squares}")
print(f"Cubes: {cubes}")


# Example 4: Function with default and variable arguments
def create_user(name, email, *roles, **metadata):
    """Create user with roles and metadata"""
    user = {
        "name": name,
        "email": email,
        "roles": list(roles),
        "metadata": metadata
    }
    return user


user = create_user("Alice", "alice@example.com", "admin", "user",
                   department="IT", active=True)
print(f"\nUser: {user}")

# Example 5: Memoization (caching results)
cache = {}


def fibonacci_memo(n):
    """Fibonacci with memoization"""
    if n in cache:
        return cache[n]
    if n <= 1:
        result = n
    else:
        result = fibonacci_memo(n - 1) + fibonacci_memo(n - 2)
    cache[n] = result
    return result


print(f"\nFibonacci(10) with memoization: {fibonacci_memo(10)}")
