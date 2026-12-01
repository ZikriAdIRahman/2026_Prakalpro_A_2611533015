# Name : Zikri Adi Rahman
# NIM : 2611533015
# Question 6 (bonus)

schedule = {
    "Monday": ["Algorithms", "Calculus"],
    "Tuesday": ["English"],
    "Wednesday": ["Algorithms", "Physics", "Discrete Math"],
    "Thursday": ["Physics", "Calculus"],
    "Friday": ["Discrete Math"],
}

# 6a: hari dengan mata kuliah terbanyak
busiest = ""
most = 0
for day, courses in schedule.items():
    if len(courses) > most:
        busiest = day
        most = len(courses)
print("Busiest day: " + busiest + " (" + str(most) + " courses)")

# 6b: jumlah hari kemunculan mata kuliah
course = input("Nama mata kuliah: ")
count = 0
for courses in schedule.values():
    if course in courses:
        count = count + 1
print(course + ":", count, "days")