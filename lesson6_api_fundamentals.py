import requests

# Global list to store favorite activities
favorites = []

# Function 1: Get Random Activity
def get_random_activity():
    """
    Get a completely random activity suggestion
    API: https://bored-api.appbrewery.com/random
    """
    try:
        response = requests.get("https://bored-api.appbrewery.com/random")
        data = response.json()
        print("\nRandom Activity Suggestion:")
        print(f"Activity: {data['activity']}")
        print(f"Type: {data['type']}")
        print(f"Participants: {data['participants']}")
        return data['activity']
    except Exception as e:
        print("Error fetching random activity:", e)

# Function 2: Get Activity by Type
def get_activity_by_type():
    """
    Let user choose an activity type and get a suggestion
    API: https://bored-api.appbrewery.com/filter?type={type}
    """
    types = [
        "education", "recreational", "social", "diy", "charity",
        "cooking", "relaxation", "music", "busywork"
    ]
    print("\nAvailable Types:")
    for t in types:
        print("-", t)
    choice = input("Enter a type: ").strip().lower()

    if choice not in types:
        print("Invalid type. Please try again.")
        return

    try:
        response = requests.get(f"https://bored-api.appbrewery.com/filter?type={choice}")
        data = response.json()
        print("\nActivity Suggestion:")
        print(f"Activity: {data['activity']}")
        print(f"Type: {data['type']}")
        print(f"Participants: {data['participants']}")
        return data['activity']
    except Exception as e:
        print("Error fetching activity by type:", e)

# Function 3: Get Activity by Participants
def get_activity_by_participants():
    """
    Get activity suggestions based on number of participants
    API: https://bored-api.appbrewery.com/filter?participants={number}
    """
    try:
        num = int(input("Enter number of participants: "))
        response = requests.get(f"https://bored-api.appbrewery.com/filter?participants={num}")
        data = response.json()
        print("\nActivity Suggestion:")
        print(f"Activity: {data['activity']}")
        print(f"Type: {data['type']}")
        print(f"Participants: {data['participants']}")
        return data['activity']
    except ValueError:
        print("Please enter a valid number.")
    except Exception as e:
        print("Error fetching activity by participants:", e)

# Function 4: Save Favorite Activity
def save_favorite_activity():
    """
    Save an activity to the favorites list
    """
    activity = input("Enter the activity you want to save: ").strip()
    if activity:
        favorites.append(activity)
        print("Activity saved to favorites.")

# Function 5: View Saved Activities
def view_saved_activities():
    """
    Display saved activities
    """
    print("\nYour Saved Activities:")
    if not favorites:
        print("No activities saved yet.")
    else:
        for i, act in enumerate(favorites, 1):
            print(f"{i}. {act}")

# Menu Display
def show_menu():
    print("\nBored Activity Finder")
    print("=" * 21)
    print("1. Get a random activity")
    print("2. Get activity by type")
    print("3. Get activity by participants")
    print("4. Save my favorite activities")
    print("5. View my saved activities")
    print("6. Exit")

# Main Loop
def main():
    print("Welcome to the Bored Activity Finder!")
    while True:
        show_menu()
        choice = input("\nChoose an option (1-6): ").strip()

        if choice == '1':
            activity = get_random_activity()
        elif choice == '2':
            activity = get_activity_by_type()
        elif choice == '3':
            activity = get_activity_by_participants()
        elif choice == '4':
            save_favorite_activity()
        elif choice == '5':
            view_saved_activities()
        elif choice == '6':
            print("Thanks for using Bored Activity Finder!")
            break
        else:
            print("Invalid choice! Please choose 1-6.")

if __name__ == "__main__":
    main()