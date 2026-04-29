def save_data(data):
    with open("student_scores.txt", "w") as file:
        json.dump(data, file)

def add_student(data):
    name = input("Enter student name: ")
    score = float(input("Enter student score: "))
    data[name] = score
    save_data(data)
    print(f"Student {name} with score {score} added successfully.")

def view_students(data):
    if not data:
        print("No student data available.")
        return
    for name, score in data.items():
        print(f"Student: {name}, Score: {score}")

def update_student(data):
    name = input("Enter student name to update: ")
    if name in data:
        score = float(input("Enter new score: "))
        data[name] = score
        save_data(data)
        print(f"Student {name}'s score updated to {score}.")
    else:
        print(f"Student {name} not found.")

def delete_student(data):
    name = input("Enter student name to delete: ")
    if name in data:
        del data[name]
        save_data(data)
        print(f"Student {name} deleted successfully.")
    else:
        print(f"Student {name} not found.")

def calculate_stats(data):
    if not data:
        print("No student data available.")
        return
    scores = list(data.values())
    average = sum(scores) / len(scores)
    highest = max(scores)
    lowest = min(scores)
    print(f"Average Score: {average}")
    print(f"Highest Score: {highest}")
    print(f"Lowest Score: {lowest}")

def main():
    data = load_data()
    while True:
        print("\nStudent Score Tracker")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Calculate Statistics")
        print("6. Exit")
        choice = input("Enter your choice: ")
        
        if choice == '1':
            add_student(data)
        elif choice == '2':
            view_students(data)
        elif choice == '3':
            update_student(data)
        elif choice == '4':
            delete_student(data)
        elif choice == '5':
            calculate_stats(data)
        elif choice == '6':
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()