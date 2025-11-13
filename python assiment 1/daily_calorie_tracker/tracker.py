# Name = Punit
# Roll no - 2501730426
# Section - G

print("Calorie Checker Tool")

meal_list = []
cal_list = []

count = int(input("Number of meals: "))

for i in range(count):
    name = input("Meal name: ")
    cal = float(input("Calories: "))
    meal_list.append(name)
    cal_list.append(cal)

s = sum(cal_list)
a = s / count
limit = float(input("Daily limit: "))

if s > limit:
    print("Limit crossed!")
else:
    print("Within limit.")

print("\nSummary")
print("------------")
for i in range(count):
    print(f"{meal_list[i]} : {cal_list[i]}")
print("Total =", s)
print("Average =", a)

save = input("Save report? (y/n): ")
if save == 'y':
    file = open("puneet_log.txt", "w")
    for i in range(count):
        file.write(f"{meal_list[i]} : {cal_list[i]}\n")
    file.write(f"Total = {s}\nAverage = {a}")
    file.close()
    print("Saved.")
else:
    print("Not saved.")