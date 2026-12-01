# Name : Zikri Adi Rahman
# NIM : 2611533015
# Question 5

n = int(input("Jumlah setoran: "))
cash = {}

for i in range(n):
    parts = input().split()
    name = parts[0]
    amount = int(parts[1])
    if name in cash:
        cash[name] = cash[name] + amount
    else:
        cash[name] = amount

total = 0
top_name = ""
top_total = -1
for name, subtotal in cash.items():
    print(name + ":", subtotal)
    total = total + subtotal
    if subtotal > top_total:
        top_name = name
        top_total = subtotal

print("Total cash:", total)
print("Top contributor: " + top_name + " (" + str(top_total) + ")")