"""Write a Python program that accepts a student's marks (out of 100) as input and prints the corresponding grade according to the
following grading scheme:
Marks Range Grade
90 – 100 A (Distinction)
75 – 89 B (First Division)
60 – 74 C (Second Division)
40 – 59 D (Pass)
Below 40 F (Fail)"""
marks = float(input("Enter the student's marks (out of 100): "))
if marks >= 90:
   print("Grade: A (Distinction)")
   grade = "A (Distinction)"
elif marks >= 75:
    print("Grade: B (First Division)")
    grade = "B (First Division)"
elif marks >= 60:
    print("Grade: C (Second Division)")
    grade = "C (Second Division)"
elif marks >= 40:
    print("Grade: D (Pass)")
    grade = "D (Pass)"
else:
    print("Grade: F (Fail)")
    grade = "F (Fail)"

print(f"The student's grade is: {grade}")
"""Write a Python program using a for loop that iterates over the list [3, 7, 2, 9, 4, 6, 1, 8, 5, 10] and performs the following operations:
1. Print each element and its square on the same line in the format: 3 --&gt; 9
2. Compute and print the total sum of all elements after the loop completes
3. Compute and print separately the sum of elements greater than 5"""
list= [3, 7, 2, 9, 4, 6, 1, 8, 5, 10]
total_sum = 0
sum_greater_than_5 = 0

for element in list:
    print(f"{element} : {element ** 2}")
    total_sum += element
    if element > 5:
        sum_greater_than_5 += element

print(f"Total sum of all elements: {total_sum}")
print(f"Sum of elements greater than 5: {sum_greater_than_5}")
"""Write a Python program using a while loop that prints all integers from 1 to 20 but skips multiples of 3 using the continue statement,
and stops the loop entirely if the number 15 is reached using the break statement. Predict the output before running your code and
verify it."""
#output: 1,2,4,5,7,8,10,11,13,14
num = 1

while num <= 20:
    if num == 15:
        break

    if num % 3 == 0:
        num += 1
        continue

    print(num)
    num += 1
    """A simple voting eligibility system applies the following nested rules:
– If the applicant is 18 years of age or older, check whether they are a registered citizen.
– If they are a registered citizen, print: &quot;Eligible to vote&quot;.
– If they are not a registered citizen, print: &quot;Not eligible — registration required&quot;.
– If the applicant is under 18, print: &quot;Not eligible — below voting age&quot;.
Accept age (integer) and registration status (True or False) as user input and implement this system using nested conditional
statements."""
