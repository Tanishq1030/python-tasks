# ==========================================
# Easy Level Practicals (Basic Concepts)
# ==========================================

# 1. Comments & Print
print("--- 1. Comments & Print ---")
# a) Single line comment: Printing student details
print("Name: Alex Sharma")

# b) Multi-line comment (using #):
# Printing the college name and the course
# enrolled by the student
print("College: ABC Institute of Technology")

"""
c) Docstring:
This line prints the course name.
Docstrings are written inside triple quotes.
"""
print("Course: B.Sc Computer Science")
print()


# 2. Indentation Practice
print("--- 2. Indentation Practice ---")
# Corrected indentation (4 spaces is the standard in Python)
if True:
    print("Hello World")
    print("Welcome to Python")
print()


# 3. Variables Declaration
print("--- 3. Variables Declaration ---")
name = "Alex Sharma"      # string
age = 20                  # integer
height = 5.9              # float
is_student = True         # boolean

print(name, "->", type(name))
print(age, "->", type(age))
print(height, "->", type(height))
print(is_student, "->", type(is_student))
print()


# 4. Variable Naming Rules
print("--- 4. Variable Naming Rules ---")
"""
1st_name     -> Invalid (Cannot start with a number)       -> Fixed: first_name
my name      -> Invalid (Cannot contain spaces)            -> Fixed: my_name
total@amount -> Invalid (Cannot contain special chars '@') -> Fixed: total_amount
class        -> Invalid (Reserved keyword in Python)       -> Fixed: student_class
MyVar        -> Valid                                      -> MyVar
_score       -> Valid                                      -> _score
99marks      -> Invalid (Cannot start with a number)       -> Fixed: marks_99
"""
first_name = "Alex"
my_name = "Alex Sharma"
total_amount = 500
student_class = "FY B.Sc"
MyVar = 10
_score = 95
marks_99 = 99
print("All valid/fixed variables declared successfully.")
print()


# 5. Arithmetic Operators
print("--- 5. Arithmetic Operators ---")
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)
print("Division:", a / b if b != 0 else "Cannot divide by zero")
print("Floor Division:", a // b if b != 0 else "Cannot divide by zero")
print("Modulus:", a % b if b != 0 else "Cannot divide by zero")
print("Power:", a ** b)
print()


# 6. Comparison Operators
print("--- 6. Comparison Operators ---")
x = float(input("Enter first number: "))
y = float(input("Enter second number: "))

print("Equal (x == y):", x == y)
print("Not Equal (x != y):", x != y)
print("Greater (x > y):", x > y)
print("Smaller (x < y):", x < y)
print("Greater or Equal (x >= y):", x >= y)
print("Smaller or Equal (x <= y):", x <= y)
print()


# 7. Assignment Operators
print("--- 7. Assignment Operators ---")
a = 10
print("Initial value:", a)

a += 5
print("After += 5:", a)

a -= 3
print("After -= 3:", a)

a *= 2
print("After *= 2:", a)

a /= 4
print("After /= 4:", a)

a //= 2
print("After //= 2:", a)

a %= 2
print("After %= 2:", a)

a **= 3
print("After **= 3:", a)
print()


# 8. Local vs Global Variable
print("--- 8. Local vs Global Variable ---")
# Global variable
college = "ABC Institute of Technology"

def display_info():
    # Local variable (accessible only inside this function)
    department = "Computer Science"

    # Accessing global variable inside a function
    global college
    print("Inside function - College (Global):", college)
    print("Inside function - Department (Local):", department)

display_info()
print("Outside function - College (Global):", college)

# Trying to print 'department' outside will cause a NameError
# print(department)
print()


# ==========================================
# Medium Level Practicals
# ==========================================

# 9. Simple Calculator
print("--- 9. Simple Calculator ---")
num1 = float(input("Enter first number: "))
op = input("Enter operator (+, -, *, /, //, %, **): ")
num2 = float(input("Enter second number: "))

if op == '+':
    print("Result:", num1 + num2)
elif op == '-':
    print("Result:", num1 - num2)
elif op == '*':
    print("Result:", num1 * num2)
elif op == '/':
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Error: Cannot divide by zero.")
elif op == '//':
    if num2 != 0:
        print("Result:", num1 // num2)
    else:
        print("Error: Cannot divide by zero.")
elif op == '%':
    if num2 != 0:
        print("Result:", num1 % num2)
    else:
        print("Error: Cannot divide by zero.")
elif op == '**':
    print("Result:", num1 ** num2)
else:
    print("Invalid operator!")