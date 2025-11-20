users = {}

while len(users) < 10:
    name = input("Enter your name: ")

    age = int(input("Enter your age: "))

    gender = input("Enter your gender: ")

    if age >= 3 or age <= 12:
        category = "Child"
    elif age <= 19:
        category = "Teenager"
    elif age <= 39:
        category = "Young adult"
    elif age <= 64:
        category = "Middle aged"
    elif age >= 65:
        category = "Senior"
    else:
        category = "Unknown"
    
    users[name] = [age, category, gender]
    print(users)
