name = str(input("Enter your name: "))
student_id = int(input("Enter your student ID: "))
student_class = str(input("Enter your class: "))
age = int(input("Enter your age: "))
while age < 5 or age > 18:
    print("Invalid input! Please enter an age between 5 and 18.")
    age = int(input("Enter your age: "))
gender = str(input("Enter your gender: "))
while gender.lower() not in ["male", "female", "other"]:
    print("Invalid input! Please enter 'Male', 'Female', or 'Other'.")
    gender = str(input("Enter your gender: "))

maths = int(input("Enter your Maths marks: "))
while maths < 0 or maths > 100:
    print("Invalid input! Please enter marks between 0 and 100.")
    maths = int(input("Enter your Maths marks: "))
science = int(input("Enter your Science marks: "))
while science < 0 or science > 100:
    print("Invalid input! Please enter marks between 0 and 100.")
    science = int(input("Enter your Science marks: "))
social_studies = int(input("Enter your Social Studies marks: "))
while social_studies < 0 or social_studies > 100:
    print("Invalid input! Please enter marks between 0 and 100.")
    social_studies = int(input("Enter your Social Studies marks: "))
telugu = int(input("Enter your Telugu marks: "))
while telugu < 0 or telugu > 100:
    print("Invalid input! Please enter marks between 0 and 100.")
    telugu = int(input("Enter your Telugu marks: "))
english = int(input("Enter your English marks: "))
while english < 0 or english > 100:
    print("Invalid input! Please enter marks between 0 and 100.")
    english = int(input("Enter your English marks: "))
hindi = int(input("Enter your Hindi marks: "))
while hindi < 0 or hindi > 100:
    print("Invalid input! Please enter marks between 0 and 100.")
    hindi = int(input("Enter your Hindi marks: "))

total_marks = maths + science + social_studies + telugu + english + hindi
percentage = (total_marks / 600) * 100


status = ""
if maths >= 35 and science >= 35 and social_studies >= 35 and telugu >= 35 and english >= 35 and hindi >= 35:
    status = "Pass"
else:
    status = "Fail"

grade = ""
if percentage >= 90 and percentage <= 100:
    grade = "You scored A grade, Keep it up!"
elif percentage >= 80 and percentage < 90:
    grade = "You scored B grade, Good job!"
elif percentage >= 70 and percentage < 80:
    grade = "You scored C grade, Keep trying!"
elif percentage >= 60 and percentage < 70:
    grade = "You scored D grade, You can do better!"
else:
    grade = "You scored F grade, Please try harder!" 

print("STUDENT REPORT CARD".center(50))
print("VIIT".center(50))
print("------------------------------".center(50))

print(f"Name: {name}".center(50))
print(f"Student ID: {student_id}".center(50))
print(f"Class: {student_class}".center(50))
print(f"Age: {age}".center(50))
print(f"Gender: {gender}".center(50))
print("------------------------------".center(50))
print(f"Maths: {maths}".center(50))
print(f"Science: {science}".center(50))
print(f"Social Studies: {social_studies}".center(50))
print(f"Telugu: {telugu}".center(50))
print(f"English: {english}".center(50))
print(f"Hindi: {hindi}".center(50))
print("------------------------------".center(50))
print(f"Total Marks: {total_marks}".center(50))
print(f"Percentage: {percentage:.2f}%".center(50))
print(f"Grade: {grade}".center(50))
print(f"Status: {status}".center(50))
print("------------------------------".center(50))

print("Thank you for using the Student Report Card Program!".center(50))
