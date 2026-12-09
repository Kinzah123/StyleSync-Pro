def calculate_size(brand, chest, waist, weight):
    brand = brand.lower()
    
    # Brand-wise aur Chest/Waist/Weight ke hisab se smart logic
    if "khaadi" in brand:
        if chest > 40 or weight > 70:
            return "Large (Khaadi Fit)"
        elif chest > 36 or weight >= 50:
            return "Medium (Khaadi Fit)"
        else:
            return "Small (Khaadi Fit)"
            
    elif "outfitters" in brand:
        if chest > 42 or weight > 75:
            return "Large (Outfitters Fit)"
        elif chest > 38 or weight >= 55:
            return "Medium (Outfitters Fit)"
        else:
            return "Small (Outfitters Fit)"
    else:
        # Standard general logic agar brand match na ho
        if weight < 50:
            return "Small"
        elif weight <= 70:
            return "Medium"
        else:
            return "Large"

def add_user():
    name = input("Enter your name: ")
    brand = input("Enter brand name (e.g., Khaadi, Outfitters, General): ")
    try:
        height = float(input("Enter your height (in cm): "))
        weight = float(input("Enter your weight (in kg): "))
        chest = float(input("Enter your chest size (in inches): "))
        waist = float(input("Enter your waist size (in inches): "))
    except ValueError:
        print("Invalid input! Please enter numbers for height, weight, chest, and waist.")
        return

    recommended_size = calculate_size(brand, chest, waist, weight)
    print(f"\n[Result] Brand: {brand.capitalize()} | Recommended Size: {recommended_size}")

    file = open("stylesync_data.txt", "a")
    file.write(f"User: {name} | Brand: {brand} | Height: {height}cm | Weight: {weight}kg | Chest: {chest}\" | Waist: {waist}\" | Size: {recommended_size}\n")
    file.close()
    print("Saved successfully!")

def view_all_data():
    try:
        file = open("stylesync_data.txt", "r")
        content = file.read()
        print("\n--- All Saved User Data ---")
        print(content)
        file.close()
    except FileNotFoundError:
        print("No data found yet!")

def search_user():
    search_name = input("Enter the name to search: ")
    try:
        file = open("stylesync_data.txt", "r")
        found = False
        print(f"\n--- Search Results for '{search_name}' ---")
        for line in file:
            if search_name.lower() in line.lower():
                print(line.strip())
                found = True
        file.close()
        if not found:
            print("No record found for this name.")
    except FileNotFoundError:
        print("No data found yet!")

def delete_user():
    delete_name = input("Enter the name you want to delete: ")
    try:
        file = open("stylesync_data.txt", "r")
        lines = file.readlines()
        file.close()
        
        file = open("stylesync_data.txt", "w")
        deleted = False
        for line in lines:
            if delete_name.lower() not in line.lower():
                file.write(line)
            else:
                deleted = True
        file.close()
        
        if deleted:
            print("Record deleted successfully!")
        else:
            print("No record found with that name.")
    except FileNotFoundError:
        print("No data found yet!")

def update_user():
    update_name = input("Enter the name you want to update: ")
    try:
        file = open("stylesync_data.txt", "r")
        lines = file.readlines()
        file.close()
        
        updated = False
        new_lines = []
        for line in lines:
            if update_name.lower() in line.lower():
                print(f"Found record: {line.strip()}")
                brand = input("Enter new brand name: ")
                try:
                    new_height = float(input("Enter new height (in cm): "))
                    new_weight = float(input("Enter new weight (in kg): "))
                    new_chest = float(input("Enter new chest size (in inches): "))
                    new_waist = float(input("Enter new waist size (in inches): "))
                except ValueError:
                    print("Invalid input! Update cancelled.")
                    new_lines.append(line)
                    continue

                new_size = calculate_size(brand, new_chest, new_waist, new_weight)
                print(f"New recommended size: {new_size}")
                
                new_lines.append(f"User: {update_name} | Brand: {brand} | Height: {new_height}cm | Weight: {new_weight}kg | Chest: {new_chest}\" | Waist: {new_waist}\" | Size: {new_size}\n")
                updated = True
            else:
                new_lines.append(line)
                
        file = open("stylesync_data.txt", "w")
        file.writelines(new_lines)
        file.close()
        
        if updated:
            print("Record updated successfully!")
        else:
            print("No record found with that name.")
    except FileNotFoundError:
        print("No data found yet!")

def show_statistics():
    try:
        file = open("stylesync_data.txt", "r")
        lines = file.readlines()
        file.close()
        
        total_users = len(lines)
        small_count = 0
        medium_count = 0
        large_count = 0
        
        for line in lines:
            if "Small" in line:
                small_count += 1
            elif "Medium" in line:
                medium_count += 1
            elif "Large" in line:
                large_count += 1
                
        print("\n=== StyleSync Summary Report ===")
        print(f"Total Users Registered: {total_users}")
        print(f"Small Size Recommended: {small_count}")
        print(f"Medium Size Recommended: {medium_count}")
        print(f"Large Size Recommended: {large_count}")
    except FileNotFoundError:
        print("No data found yet!")

def give_feedback():
    print("\n--- Size Feedback System ---")
    name = input("Enter your name: ")
    print("How was the size fit?")
    print("1. Perfect Fit")
    print("2. Tight")
    print("3. Loose")
    fb_choice = input("Choose option (1/2/3): ")
    
    feedback_text = "Not Specified"
    if fb_choice == "1":
        feedback_text = "Perfect Fit"
    elif fb_choice == "2":
        feedback_text = "Tight"
    elif fb_choice == "3":
        feedback_text = "Loose"
        
    file = open("stylesync_feedback.txt", "a")
    file.write(f"User: {name}, Feedback: {feedback_text}\n")
    file.close()
    print("Thank you for your valuable feedback!")

def export_backup():
    try:
        file = open("stylesync_data.txt", "r")
        content = file.read()
        file.close()
        
        backup_file = open("stylesync_backup.txt", "w")
        backup_file.write(content)
        backup_file.close()
        print("Data exported successfully to stylesync_backup.txt")
    except FileNotFoundError:
        print("No data found to export!")

def main():
    while True:
        print("\n=== StyleSync Pro Menu ===")
        print("1. Add User & Brand-wise Size Recommendation")
        print("2. View All Data")
        print("3. Search User")
        print("4. Delete User")
        print("5. Update User Data")
        print("6. Show Statistics / Summary")
        print("7. Give Feedback")
        print("8. Export Data (Backup)")
        print("9. Exit")
        
        choice = input("Choose an option (1-9): ")
        
        if choice == "1":
            add_user()
        elif choice == "2":
            view_all_data()
        elif choice == "3":
            search_user()
        elif choice == "4":
            delete_user()
        elif choice == "5":
            update_user()
        elif choice == "6":
            show_statistics()
        elif choice == "7":
            give_feedback()
        elif choice == "8":
            export_backup()
        elif choice == "9":
            print("Exiting StyleSync. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")

main()