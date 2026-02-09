import pandas as pd
import os
from datetime import datetime

DATA_DIR = "../data"
DATA_FILE = "../data/inventory.csv"

os.makedirs(DATA_DIR, exist_ok=True)

# Create inventory file if not exists
if not os.path.exists(DATA_FILE):
    df = pd.DataFrame(columns=["BloodGroup", "Units", "LastUpdated"])
    df.to_csv(DATA_FILE, index=False)

def add_blood(blood_group, units):
    df = pd.read_csv(DATA_FILE)

    if blood_group in df["BloodGroup"].values:
        df.loc[df["BloodGroup"] == blood_group, "Units"] += units
        df.loc[df["BloodGroup"] == blood_group, "LastUpdated"] = datetime.now()
    else:
        df.loc[len(df)] = [blood_group, units, datetime.now()]

    df.to_csv(DATA_FILE, index=False)
    print(f"Added {units} units of {blood_group}")

def remove_blood(blood_group, units):
    df = pd.read_csv(DATA_FILE)

    if blood_group not in df["BloodGroup"].values:
        print("Blood group not found")
        return

    available = int(df.loc[df["BloodGroup"] == blood_group, "Units"].values[0])

    if units > available:
        print("Not enough units available")
        return

    df.loc[df["BloodGroup"] == blood_group, "Units"] -= units
    df.loc[df["BloodGroup"] == blood_group, "LastUpdated"] = datetime.now()
    df.to_csv(DATA_FILE, index=False)
    print(f"Removed {units} units of {blood_group}")

def check_inventory():
    df = pd.read_csv(DATA_FILE)
    print("\nCurrent Blood Inventory:")
    print(df)

def menu():
    while True:
        print("\nBlood Bank Management System")
        print("1. Add Blood")
        print("2. Remove Blood")
        print("3. Check Inventory")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            bg = input("Enter blood group: ")
            units = int(input("Enter units: "))
            add_blood(bg, units)

        elif choice == "2":
            bg = input("Enter blood group: ")
            units = int(input("Enter units: "))
            remove_blood(bg, units)

        elif choice == "3":
            check_inventory()

        elif choice == "4":
            print("Exiting system")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    menu()
