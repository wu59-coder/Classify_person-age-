 def classify_person():
    while True:
        age = int(input("Enter age: "))

        if age < 0:
            print("Age can't be negative")
        elif age < 18:
            print("Kid")
        elif age < 30:
            print("Young")
        elif age < 50:
            print("Adult")
        else:
            print("Senior")

classify_person()