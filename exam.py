exam = input("Enter Your Total Atendence Of This Month")
print("This is correct Atendence :", exam)

total_working_days = int(input("Enter the total number of working days: "))
days_absent = int(input("Enter the total number of days absent: "))

# 2. Calculate how many days the student actually attended
days_attended = total_working_days - days_absent

# 3. Calculate the percentage using basic math operators
attendance_percentage = (days_attended / total_working_days) * 100

# Print the result to see if it worked
print(f"The student's attendance is: {attendance_percentage}%")
# Optional: This asks for the attendance up front, though you calculate it later anyway!

if attendance_percentage >= 75:
    print("You are eligible for examination")
else:
    print("You are not eligible for examination\nTry next Month")
