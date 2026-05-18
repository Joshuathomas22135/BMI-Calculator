# Write a Python program that takes height and weight as an input from the user, 
# calculates BMI and, based on the value of BMI,
#  displays the resultant category in which the user falls.

height = int(input("Enter your height: "))
weight = int(input("Enter your weight: "))

bmi = weight / height**2

if bmi < 18.5:
    print("Underweight")
elif bmi >= 18.5 and bmi <= 24.9:
    print("Healty Weight!")
elif bmi >= 25 and bmi <= 29.9:
    print("Overweight")
elif bmi >= 30 and bmi <= 34.9:
    print("Obese C1")
elif bmi >= 35 and bmi <= 39.9:
    print("Obese C2")
else:
    print("Obese C3")