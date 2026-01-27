######################## Student Grade Tracker ###########################

grades = {}  # dictionary to store subjects and their grades

while True:
    subject = input("Enter subject name (or type 'done' to finish): ")

    if subject.lower() == "done":
        break

    subject_grades = []
    
    while True:
        grade = input(f"Enter grade for {subject} (or type 'done'): ")

        if grade.lower() == "done":
            break
        
        subject_grades.append(float(grade))

    grades[subject] = subject_grades

print("\n--- Grade Report ---")

total_sum = 0
total_count = 0

for subject, subject_grades in grades.items():
    average = sum(subject_grades) / len(subject_grades)
    print(f"{subject} Average: {average:.2f}")

    total_sum += sum(subject_grades)
    total_count += len(subject_grades)

if total_count > 0:
    overall_average = total_sum / total_count
    print(f"\nOverall Average: {overall_average:.2f}")
else:
    print("No grades entered.")



<<<<<<<<<<<<<<<<<<<<<< INPUT USER >>>>>>>>>>>>>>>>>>>>>>>>>>
Enter subject name (or type 'done' to finish): Math
Enter grade for Math (or type 'done'): 80
Enter grade for Math (or type 'done'): 90
Enter grade for Math (or type 'done'): done

Enter subject name (or type 'done' to finish): Science
Enter grade for Science (or type 'done'): 75
Enter grade for Science (or type 'done'): 85
Enter grade for Science (or type 'done'): done

Enter subject name (or type 'done' to finish): done




<<<<<<<<<<<<<<<<<<< OUTPUT >>>>>>>>>>>>>>>>

--- Grade Report ---
Math Average: 85.00
Science Average: 80.00

Overall Average: 82.50

