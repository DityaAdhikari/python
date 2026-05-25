#.............Assignment 1..............
"""Declare a variable named student_name and assign your
own name to it. Print the variable and also print its data
type using the type() function."""
student_name = "Ditya"
print(student_name)
print(type(student_name))
"""Declare two integer variables x = 45 and y = 12.
Compute and print the result of: addition, subtraction,
multiplication, integer division, and modulus."""
x = 45
y = 12
print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Integer Division:", x // y)
print("Modulus:", x % y)
"""Write a program that accepts two numbers from the user
as input, converts them to integers, and prints their sum.
Use appropriate input prompts."""
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
print("The sum is:", num1 + num2)
"""Declare variables: an integer (your age), a float (your
GPA, e.g. 3.85), a string (your department name), and a
Boolean (is_enrolled = True). Print each variable along
with its type using print(type(...))."""
age = 20
gpa = 2.8
department_name = "Computer Science"
is_enrolled = True
print("Age=",age)
print(type(age))
print("GPA=",gpa)
print(type(gpa))
print("Department Name=",department_name)
print(type(department_name))
print("Is Enrolled=",is_enrolled)
print(type(is_enrolled))
"""Use string formatting (the .format() method) to print the
sentence: &quot;The student Sagar Dhakal has secured a GPA
of 3.85 in Semester IV.&quot; Store the name, GPA, and
semester as separate variables."""
name = "sagar dhakal"
gpa = 3.85
semester = "IV"
print("The student {name} has secured a GPA of {gpa} in Semester {semester}.".format(name=name, gpa=gpa, semester=semester))
"""Write a multi-line comment block describing what your
program does. Also write at least two single-line
comments within your code to annotate variable
declarations."""
"""This program is designed to finish the assignment 1 of python programming.
It demonstrates various concepts such as variable declaration, type casting, string formatting, and basic arithmetic operations.
The program also includes comments to explain the purpose of each section and the variables used."""
#apple
#ball
"""Integrated Task: Develop a Student Profile Program. -
Accept the following inputs from the user: name (str), age
(int), GPA (float), enrolled (bool — accept &#39;True&#39;/&#39;False&#39;
as input). - Print a formatted profile summary using
.format() or f-strings. - Print the data type of each
variable. - Use comments to describe each section of your
code."""
name = str(input("Enter your name: "))
age = int(input("Enter your age: "))
gpa = float(input("Enter your GPA: "))
enrolled = input("Are you enrolled? (True/False): ") == "True"
print(f"{name} is {age} years old and has a GPA of {gpa} and is currently enrolled in computer engineering is: {enrolled}")
"""Write a program to demonstrate type casting: (a) cast an
integer 75 to float, (b) cast a float 9.99 to integer, (c) cast
an integer 1 to Boolean. Print each result."""
#typecasting:implicit-automatically and explicit-manually(type casting)
float_75 = float(75)
int_9_99 = int(9.99)
bool_1 = bool(1)
print("Integer 75 cast to float:", float_75)
print("Float 9.99 cast to integer:", int_9_99)
print("Integer 1 cast to Boolean:", bool_1)