from api import fetch_users
from processor import clean_users
from storage import save_to_json, save_to_sqlite

def main():
    print("Fetching users from API...")

    users = fetch_users()

    if not users:
        print("No data fetched. Exiting.")
        return

    cleaned_users = clean_users(users)

    save_to_json(cleaned_users)
    save_to_sqlite(cleaned_users)

    cities = set(user["city"] for user in cleaned_users)

    print("\n--- Summary ---")
    print("Total users:", len(cleaned_users))
    print("Unique cities:", len(cities))

if __name__ == "__main__":
    main()
