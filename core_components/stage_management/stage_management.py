import json
from pathlib import Path

stages_file = Path(__file__).parent / "stages.json"

try:
    with open(stages_file, "r") as stage_file:
        stages = json.load(stage_file)
except FileNotFoundError:
    stages = [["StageA","StageB","StageC"], [1200,2400,3600], ["Oswestry","Blackpool","Ormskirk"]]
    with open(stages_file, "w") as stage_file:
        json.dump(stages, stage_file)
except json.JSONDecodeError:
    stages = [["StageA","StageB","StageC"], [1200,2400,3600], ["Oswestry","Blackpool","Ormskirk"]]
    with open(stages_file, "w") as stage_file:
        json.dump(stages, stage_file)

stage_names = stages[0]
stage_capacities = stages[1]
stage_locations = stages[2]

def view_stage(choice): # the stage index is found through id_find, and then used to print the corresponding data for names, capacities and locations (ceri)
    stage = id_find(choice)
    return (f'''
                Stage Name:  {stage_names[stage]}
                Capacity:    {stage_capacities[stage]}
                Location:    {stage_locations[stage]}
                ''')

def add_stage(name, capacity, location):
    validate_stage(name, capacity, location)
    stage_names.append(name)
    stage_capacities.append(capacity)
    stage_locations.append(location)

def update_stage(stage_choice, newname, newcap, newloc):
    stage = id_find(stage_choice)
    validate_stage(newname, newcap, newloc, current_index=stage) # current_index references the overwritten stage, it will not raise a ValueError if the new name and overwritten name are the same (ceri)
    stage_names[stage] = newname
    stage_capacities[stage] = newcap
    stage_locations[stage] = newloc

def delete_stage(choice): # 
    stage = id_find(choice)
    dname = stage_names.pop(stage)
    stage_capacities.pop(stage)
    stage_locations.pop(stage)
    return dname

def parse(): ## this function is run after each change and syncronises stages.json with the lists in the session (ceri)
    with open(stages_file, "w") as stage_file:
        json.dump([stage_names, stage_capacities, stage_locations], stage_file)

def id_find(id):
    '''
    this function is used to translate user input into an index that can be applied to names, stages and locations
    at first it checks if the input is a stage name;
    if this doesn't work, it tries converting the input into an integer and checking if it could be an index of the stage_names list.
    (ceri)
    '''
    if id in stage_names: # stage name check (ceri)
        return stage_names.index(id)
    try:
        number = int(id) # list integer check (ceri)
    except (TypeError, ValueError):
        raise ValueError(f"Unknown stage: {id}") from None

    if number < 1 or number > len(stage_names):
        raise IndexError(f"Stage number out of range: {number}")
    return number - 1 # subtracts 1 as lists start at 0, but item_print starts from 1 (ceri)

def item_print(action, customword=False):
    '''
    this function prints the current stages into enumerated lists in a way that can be found by id_find.
    it's done this way so that the user has the option to either input the stage name or its number, minimising the risk of user error.
    (ceri)
    '''
    stgcount = 0
    for i in stage_names:
        stgcount += 1
        print(f"    {stgcount}. {i}")
    if customword == True:
        return input(f"\n{action}: ")
    else:
        return input(f"\nEnter the stage number or the stage name to {action}: ") # the action parameter is to end the sentence with the purpose of the function e.g. "update it", "delete it" (ceri)

def validate_stage(name, capacity, location, current_index=None):
    if name == "" or capacity == "" or location == "": # checks that none of the fields are empty (ceri)
        raise ValueError("Cannot have empty fields for stage name, capacity, or location")
    if name in stage_names and (current_index == None or stage_names.index(name) != current_index):
        '''
        checks if the stage name already exists in stage_names
        and for update_stage, it checks if the new stage name is the same as the current stage name (if it is, it won't raise an error)
        (ceri)
        '''
        raise ValueError(f"Stage already exists: {name}")

def main():
    while True:
        try:
            stage_choice = int(input("""
    Please pick an option 1-5:
    1. View Stages
    2. Add a Stage
    3. Update a Stage
    4. Delete a Stage
    5. Exit
    """))
        except ValueError:
            print("Please enter a number from 1 to 5.")
            continue

        try:
            if stage_choice == 1:
                print(f"\n// Available Stages ({len(stage_names)}):\n")
                print(view_stage(item_print("view its details")))
            elif stage_choice == 2:
                print("\n// Adding a new stage:\n")
                add_stage(
                    input("Enter stage name: "),
                    input("Enter stage capacity: "),
                    input("Enter stage location: "),
                )
                parse()
            elif stage_choice == 3:
                print(f"\n// Available Stages ({len(stage_names)}):\n")
                update_choice = item_print("update it")
                update_stage(
                    update_choice,
                    input("Enter new stage name: "),
                    input("Enter new stage capacity: "),
                    input("Enter new stage location: "),
                )
                parse()
            elif stage_choice == 4:
                print(f"\n// Available Stages ({len(stage_names)}):\n")
                delete_stage(item_print("delete it"))
                parse()
            elif stage_choice == 5:
                print("Exiting the program.")
                break
            else:
                print("Please enter a number from 1 to 5.")
                continue
        except (IndexError, ValueError) as error:
            print(error)

        input("Press enter to return to the menu.")

if __name__ == "__main__":
    main()