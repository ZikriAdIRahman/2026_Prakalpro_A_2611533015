# Name : Zikri Adi Rahman
# NIM : 2611533015
# Question 4

all_students = input("Class list: ").split()
submitted_list = input("Submitted: ").split()

submitted = set(submitted_list)
not_submitted = set(all_students) - submitted

print("Submitted:", len(submitted), "students")
print("Not submitted:", len(not_submitted), "students")

for number in all_students:
    if number not in submitted:
        print(number)