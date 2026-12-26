"""
This file will be used to store the code for the performer management core component
(Ashleigh)
"""

import json
import sys
from pathlib import Path

performer_path = Path(__file__).parent / "performers.json"

# Performer Records Dictionary (Ashleigh)

performer_id = 0

with open(performer_path) as performer_file:
    performer_records = json.load(performer_file)

# Performer Management Options Functions (Ashleigh)
def add_performer(name, genre, email):

    # Checks If Any Fields Entered Are Empty (Ashleigh)
    if (not name.strip()) or (not genre.strip()) or (not email.strip()):
        raise ValueError("All fields must be filled out")

    performer_id = str(len(performer_records) + 1)

    performer_records[performer_id] = {
        "Performer Name": name,
        "Genre": genre,
        "Email": email
    }
    parse()
    # Pretty prints the new dictionary entries
    input(f"""Added the following record:

        {performer_id}:
              Performer Name: {performer_records[performer_id]["Performer Name"]}
              Genre: {performer_records[performer_id]["Genre"]}
              Email: {performer_records[performer_id]["Email"]}
    
    Press enter to return to the main menu""")
    main()

def view_performer(id_choice):
    input(f"""
Performer {id_choice} information:
    Performer Name: {performer_records[id_choice]["Performer Name"]}
    Genre: {performer_records[id_choice]["Genre"]}
    Email: {performer_records[id_choice]["Email"]}

Press enter to return to the main menu
    """)
    main()

def update_performer(id_choice, new_name, new_genre, new_email):
    if (not new_name.strip()) or (not new_genre.strip()) or (not new_email.strip()):
        raise ValueError("All fields must be filled out")

    performer_records[id_choice] = {
        "Performer Name": new_name,
        "Genre": new_genre,
        "Email": new_email
    }
    parse()
    input(f"""Updated the following record:

        {performer_id}:
              Performer Name: {performer_records[id_choice]["Performer Name"]}
              Genre: {performer_records[id_choice]["Genre"]}
              Email: {performer_records[id_choice]["Email"]}
    
    Press enter to return to the main menu""")
    main()

def delete_performer(id_choice):
    del performer_records[id_choice]
    input(f"Performer {id_choice} deleted.\n\nPress enter to return to the main menu")
    main()

def parse(record="performer_records"): # Defaults to performer_records, uses reordered if used in delete_performer (ceri)
    with open(performer_path, "w") as performer_file:
        json.dump(record, performer_file, indent=4)

# Performer Management Mainloop (Ashleigh)
def main():
    performer_choice = int(input("""
                                // Performer Management Panel //
                                
                                Please select a numbered option:
                                
                                1: Add Performer Record
                                2: View Performer Record
                                3: Update Performer Record
                                4: Delete Performer Record
                                5: Exit
                                
                                Selected Numbered Option: """))

    # Decide Which Performer Management Option Was Selected (Ashleigh)
    if performer_choice == 1:
        name = str(input("Enter Performer Name: "))
        genre = str(input("Enter Music Genre: "))
        email = str(input("Enter Contact Email: "))
        
        add_performer(name, genre, email)

    elif performer_choice == 2:
        try:
            print(f"There are {len(performer_records)} performer records.")
            for i in performer_records:
                print(f"	{i}: {performer_records[str(i)]['Performer Name']} ({performer_records[str(i)]['Performer Name']})")
            id_choice = int(input("Enter Performer To View: "))
            view_performer(str(id_choice))

        except (ValueError, KeyError) as error:
            print(error)

    elif performer_choice == 3:
        try:
            print(f"There are {len(performer_records)} performer records.")
            for i in performer_records:
                print(f"	{i}: {performer_records[str(i)]['Performer Name']} ({performer_records[str(i)]['Performer Name']})")
            id_choice = int(input("Enter Performer To Update: "))
            new_name = str(input("Enter Performer Name: "))
            new_genre = str(input("Enter Music Genre: "))
            new_email = str(input("Enter Contact Email: "))
            update_performer(str(id_choice), new_name, new_genre, new_email)

        except ValueError as error:
            print(error)
    
    elif performer_choice == 4:
        try:
            print(f"There are {len(performer_records)} performer records.")
            for i in performer_records:
                print(f"	{i}: {performer_records[str(i)]['Performer Name']} ({performer_records[str(i)]['Performer Name']})")
            id_choice = int(input("Enter Performer To Delete: "))
            delete_performer(str(id_choice))
            input("Press enter to return to menu")
            main()

        except ValueError as error:
            print(error)

    elif performer_choice == 5:
        sys.exit()

if __name__ == ("__main__"):
    main()