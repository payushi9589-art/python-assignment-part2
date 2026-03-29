student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

print(f"Grades for {student_name}")

#for loop
for i in range(len(subjects)):
    subject_name = subjects[i]
    score = marks[i]
    
    #decide grade
    if score >= 90:
        grade = "A+"
    elif score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    else:
        grade = "F"
        
    print(f"{subject_name}: {score} - {grade}")

#work the math of sum
total_marks = sum(marks)
#way to find avg
average_marks = round(total_marks / len(marks), 2)

print(f"\nTotal marks: {total_marks}")
print(f"Average marks: {average_marks}")

#use max and min
highest_mark = max(marks)
lowest_mark = min(marks)

#try to get high and low amrk
highest_index = marks.index(highest_mark)
lowest_index = marks.index(lowest_mark)

print(f"Highest scoring subject: {subjects[highest_index]} ({highest_mark})")
print(f"Lowest scoring subject: {subjects[lowest_index]} ({lowest_mark})\n")

#can add new sub
new_subjects_added = 0

while True:
    new_subject = input("Enter a new subject (or type 'done' to stop): ").strip()
    
    #stop the loop
    if new_subject.lower() == "done":
        break
        
    new_mark_text = input(f"Enter the marks for {new_subject} (0-100): ").strip()
    
    #4.save from bad input
    try:
        new_mark = int(new_mark_text) 
        
        #verify us the provided number os valid and meaninful
        if 0 <= new_mark <= 100:
            subjects.append(new_subject) #add new sub
            marks.append(new_mark)       #add new score
            new_subjects_added += 1
        else:
            print("Warning: Marks must be between 0 and 100!")
            
    except ValueError:
        #if any string is fiven CHECK
        print("Warning: That is not a real number! Try again.")

#calculate new avg
print(f"\nNew subjects added: {new_subjects_added}")
new_total = sum(marks)
new_average = round(new_total / len(marks), 2)
print(f"Updated average: {new_average}")