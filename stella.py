users = {}

while len(users) < 10:
    name = input("Enter your name: ")

    age = int(input("Enter your age: "))

    gender = input("Enter your gender: ")

    if age >=3 or age <= 12:
        category = "child"
    elif age <= 19:
        category = "teenager"
    elif age <= 39:
        category = "young adult"
    elif age <= 64:
        category = "middle aged"
    elif age >= 65:
        category = "senior"
    else:
        category = "unknown"
    
    users[name] = [age, category, gender]
    print(users)
