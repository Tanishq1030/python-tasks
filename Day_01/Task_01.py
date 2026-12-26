name = "sumit sartale"
email = "Student123@GMAIL.COM"
s = "rahul kumar sharma"
t = " Python Programming "
sentence = "I am learning Java"  
word = "banana"
string = "Data Science with Python"
students = ["Rahul", "Priya", "Amit"]
new_student = "Neha"
list = "Python is easy to learn"  
customer = " rAHul kuMAR " 
mobile = "9876543210"
alt = "98765abc10"
employees = "Rahul,Priya,Amit,Neha"  
words = ["I", "am", "learning", "Python"] 
# std1 = input("Enter the name of student 1: ")
# std2 = input("Enter the name of student 2: ")
# std3 = input("Enter the name of student 3: ")
# std4 = input("Enter the name of student 4: ")
# std5 = input("Enter the name of student 5: ")

hr = ["Rahul", "Priya"]
it = ["Amit", "Neha"]
sales = ["Rohit", "Sneha"]

text = "PyThOn ProGraMMing"

# username = input("Enter a username: ")

filename = "student_report.pdf"
website = "https://www.google.com"

products1 = ["Laptop", "Mouse"]
products2 = ["Keyboard", "Monitor"]

print("""\nAssignment: String Methods, 
Task 1: Convert string to uppercase""")
print(f"\nName: {name}")
print(f"Name in uppercase: {name.upper()}")

print("---------------------------------")

print("Task 2: Convert string to lowercase")
print(f"\nEmail: {email}")
print(f"Email in lowercase: {email.lower()}")

print("---------------------------------")

print("Task 3: Format a Full Name")
print(f"\nnon-formatted Full Name: {s}")
print(f"\n Formatted name: {s.title()}")

print("---------------------------------")

print("Task 4: Remove whitespace from the beginning and end of a string")
print(f"\nString with whitespace: '{t}'")
print(f"String without whitespace: '{t.strip()}'")

print("---------------------------------")

print("Task 5: Replace a word in a string with another word")
print(f"\nOriginal sentence: {sentence}")
print(f"Modified sentence: {sentence.replace('Java', 'Python')}")

print("---------------------------------")

print("Task 6: Count the number of occurrences of a substring in a string")
print(f"\nWord: {word}")
print(f"Number of occurrences of 'a': {word.count('a')}")

print("---------------------------------")

print("Task 7: Find the Position of a word")
print(f"\nString: {string}")
print(f"Position of 'Science': {string.find('Science')}")

print("---------------------------------")

print("Task 8: Add a new string to an exisitng list using .append() method")
print(f"\nList of students: {students}")
students.append(new_student)
print(f"Updated list of students: {students}")

print("---------------------------------")

print("task 9: Combine 2 Product lists using .extend() method")
print(f"\nProducts List 1: {products1}")
print(f"Products List 2: {products2}")
products1.extend(products2)
print(f"Combined Products List: {products1}")

print("---------------------------------")

print("Task 10: Convert a Sentence into a list, seperate every word in a sentence and store the words in a list")
print(f"\nSentence: {list}")
words_list = list.split()
print(f"List of words: {words_list}")

print("---------------------------------")

print("Task 11: Clean and Format a Customer Name")
print(f"\nCustomer Name: {customer}")
formatted_customer = customer.strip().title()
print(f"Formatted Customer Name: {formatted_customer}")

print("---------------------------------")

print("Task 12: Validate a Mobile Number, check if it contains only digits")
print(f"\nMobile Number: {mobile}")
print(f"Is the mobile number valid? \n{mobile.isdigit()}")


print(f"\nMobile Number: {alt}")
print(f"Is the mobile number valid? \n{alt.isdigit()}")

print("---------------------------------")

print("Task 13: Check file extension, check whether the given filename ends with a .pdf")
print(f"\nFilename: {filename}")
print(f"Does the filename end with .pdf? \n{filename.endswith('.pdf')}")

print("---------------------------------")

print("Task 14: check website protocol, check whether the given website starts with https://")
print(f"\nWebsite: {website}")
print(f"Does the website start with https://? \n{website.startswith('https://')}")

print("---------------------------------")

print("Task 15: Convert CSV Data into a list, names seperated by cloumns convert the strings into a list of individual names")
print(f"\nCSV Data: {employees}")
print(f"List of employes: {employees.split(',')}")

print("---------------------------------")

print("Task 16: Convert List into a String, combine all words from the given list into a single sentence with spaces in between")
print(f"\nlist of words: {words}")
print(f"combined sentence: {' '.join(words)}")

print("---------------------------------")

# print("Task 17: Store Student names in a List, Take 5 student names from user one by one and add them to an initially empty list using append()")
# print(f"\nStudent names entered: {std1}, {std2}, {std3}, {std4}, {std5}")
# std_list = []
# std_list.append(std1)
# std_list.append(std2)
# std_list.append(std3)
# std_list.append(std4)
# std_list.append(std5)
# print(f"List of student names: {std_list}")

print("---------------------------------")

print("Task 18: Merge Department Employees Lists, combine employee names from three departments into a single employee list using extend()")
print(f"\nHR Department Employees: {hr}")
print(f"IT Department Employees: {it}")
print(f"Sales Department Employees: {sales}")
all_employees = []
all_employees.extend(hr)
all_employees.extend(it)
all_employees.extend(sales) 
print(f"Combined Employee List: {all_employees}")

print("---------------------------------")

print("Task 19: Convert Uppercase to Lowercase and vice versa, convert all uppercase char into lowercase chat into uppercase")
print(f"\nOriginal Text: {text}")
print(f"Converted Text: {text.swapcase()}")

print("---------------------------------")

# print("task 20: validate a Username, Check wheather a username contains only letters and numbers, Special chars and spaces")
# print(f"\nUsername: {username}")
# print(f"Is the username valid? \n{username.isalnum()}")

students = [ " rahul kumar ", "PRIYA SHARMA ", " aMiT patel", "neha singh "] 
print(f"\nOriginal Student Names: {students}")

students = [student.strip().title() for student in students]

print(students)


# Task 22: Separate Numbers and Words

data = ["Python", "123", "Java", "456", "SQL", "789"]  

print(f"\nData: {data}")

numbers = [item for item in data if item.isdigit()]
words = [item for item in data if item.isdigit() == False]

print(f"Numbers: {numbers}")
print(f"Words: {words}")



# Task 23: Extract and Combine Product Names
# Input:

store1 = "Laptop,Mouse,Keyboard"
store2 = "Mobile,Charger"
store3 = "Monitor,Printer"

# Expected Output: [ "Laptop", "Mouse", "Keyboard", "Mobile", "Charger", "Monitor", "Printer"]

products = []
products.extend(store1.split(','))
products.extend(store2.split(','))
products.extend(store3.split(','))

print(products)



# Task 24: Separate Files Based on Extension  
# Input:  

files = [ "report.pdf", "photo.jpg", "main.py", "invoice.pdf", "student.png",  "app.py"]

# Expected Output: 
# pdf_files = ["report.pdf", "invoice.pdf"]
# image_files = ["photo.jpg", "student.png"]
# python_files = ["main.py", "app.py"]

pdf_files = [file for file in files if file.endswith('.pdf')]
image_files = [file for file in files if file.endswith('.jpg')]
py_files = [file for file in files if file.endswith('.py')]

print(f"Pdf files : {pdf_files}")
print(f"Image files : {image_files}")
print(f"Py files : {py_files}")




# Task 25: Customer Feedback Classification System

# Input:  

feedback = [
    " GOOD Service ",
    "Bad Experience ",
    " Excellent Product",
    "POOR  Quality ",
    "Product is average"
]

positive = []
negative = []
neutral = []

# 0 = neutral, 1 = positive, 2 = negative, 3 = both (positive priority)
buckets = [neutral, positive, negative, positive]

def classify(message: str) -> None:
    s = " ".join(message.split()).lower()
    pos = ("good" in s) or ("excellent" in s)
    neg = ("bad" in s) or ("poor" in s)
    buckets[int(pos) + 2 * int(neg)].append(s)

any(map(classify, feedback))  # triggers map without calling list()

print("positive =", positive)
print("negative =", negative)
print("neutral =", neutral)

