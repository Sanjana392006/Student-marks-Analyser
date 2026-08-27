name = input("Enter Student full Name: ")
num_subjects = int(input("Enter the Number of Subjects:"))
total_grade_points = 0
for i in range(num_subjects):
    grade_point = float(input(f"Enterthe Grade point for Subject {i+1}:"))
    total_grade_points += grade_point
cgpa = total_grade_points / num_subjects

print("\n---Student Result---")
print("Student Name: ",name )
print("CGPA: ",round(cgpa,2))
