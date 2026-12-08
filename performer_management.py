"""
This file will be used to store the code for the performer management core component
(Ashleigh)
"""

# Performer Records Dictionary (Ashleigh)
performer_id = 0

performer_records = {
}

# Performer Management Options Functions (Ashleigh)
def add_performer(name, genre, email, performer_id):

    # Checks If Performer Record Already Exists (Ashleigh)
    if performer_id in performer_records:
        raise ValueError("Performer Record Already Exists")

    # Checks If Any Fields Entered Are Empty (Ashleigh)
    if (not name.strip()) or (not genre.strip()) or (not email.strip()):
        raise ValueError("All fields must be filled out")
    
    performer_records[performer_id] = {
        "Name": name,
        "Genre": genre,
        "Email": email
    }
    
    print("Added the following performer record:")
    print(f"{performer_id}: {performer_records[performer_id]}")

def view_performer(id_choice):

    # Checks If Entered Field Is An Integer (Ashleigh)
    if not isinstance(id_choice, int):
        raise ValueError("Insert a whole number for Performer ID")

# Performer Management Mainloop (Ashleigh)
def main(performer_id):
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
        performer_id += 1
        
        add_performer(name, genre, email, performer_id)

    elif performer_choice == 2:
        try:
            print(f"There are {performer_id} performer records.")
            id_choice = input("Enter Performer ID To View: ")
            view_performer(id_choice)

        except ValueError as error:
            print(error)

if __name__ == ("__main__"):
    main(performer_id)