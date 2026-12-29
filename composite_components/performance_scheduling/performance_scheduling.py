import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent.parent # shows sys where the root is, so that files from core_components (sibling directory) can be reached - ceri
if str(root) not in sys.path:
	sys.path.insert(0, str(root))

from core_components.stage_management import stage_management as stage
from core_components.performer_management import performer_management as performer

performer_file_path = Path(performer.__file__).parent / "performers.json"
scheduling_file_path = Path(__file__).parent / "scheduling.json"

with open(performer_file_path) as performer_path:
	performer_records = json.load(performer_path)
with open(scheduling_file_path) as scheduling_path:
	scheduling_records = json.load(scheduling_path)

stage_names = stage.stage_names
stage_capacities = stage.stage_capacities
stage_locations = stage.stage_locations

time_slots = ["12:00 - 13:00","13:00 - 14:00","14:00 - 15:00","15:00 - 16:00","16:00 - 17:00","17:00 - 18:00","18:00 - 19:00","19:00 - 20:00", "20:00 - 21:00", "21:00 - 22:00", "22:00 - 23:00", "23:00 - 00:00"]
      
def add_schedule(performer: int, stage: int, year: int, month: int, day: int, time_slot: int):

    new_record = {
    "Performer Name": performer_records[str(performer)]["Performer Name"],
    "Genre": performer_records[str(performer)]["Genre"],
    "Stage Name": stage_names[stage],
    "Stage Capacity": stage_capacities[stage],
    "Stage Location": stage_locations[stage],
    "Time Slot": [[year,month,day],time_slot]
}

    scheduling_records[str(len(scheduling_records))] = new_record
    with open(scheduling_file_path, "w") as performer_path:
        json.dump(scheduling_records, performer_path, indent=4)
        # !!IMPORTANT TODO: MAKE THIS STOP WIPING THE FILE (it works in debug mode only??)
    print("\nSchedule added!")

def main():
    while True:
        try:
            choice = int(input(""" 
    Please pick an option 1-4:
    1. Add Performance
    2. View Performance Schedule
    4. Exit
    
"""))
        except ValueError:
            input("Error: Please pick a number from 1 to 3.")
            continue

        if choice == 1:
            try:
                for i in performer_records:
                    print(f"	{i}. {performer_records[str(i)]['Performer Name']} ({performer_records[str(i)]['Performer Name']})")
                performer_choice = int(input("Select a performer: "))
                if str(performer_choice) not in performer_records:
                     return KeyError
            except (ValueError, KeyError):
                 print("Error: Must be a number, and in the list of available performers. Returning to main menu\n")
                 main()
            try:
                stage_choice = int(stage.item_print("Select a stage", True)) - 1
                if not stage_names[stage_choice]:
                     return(IndexError)
            except (ValueError, IndexError):
                 print("hi")

            day = int(input("Select a day (1-31): "))
            count = 0
            for i in list(["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]):
                 count += 1
                 print(f"{count}. {i}")
            month = int(input("Select a month: "))
            year = int(input("Select a year: "))

            count = 0
            for i in time_slots:
                schedule_key = f"[[{year},{month},{day}],{count}]"
                # TODO: make duplicate entry identification actually work (ceri)
                if schedule_key in scheduling_records.values():
                    print("Duplicate entry found")
                    continue
                count += 1
                print(f"{count}. {i}")
            time_slot_choice = (int(input("Select a time slot: ")) - 1)

            confirm = int(input(f"""
    Performer Name: {performer_records[str(performer_choice)]["Performer Name"]}
    Performer Genre: {performer_records[str(performer_choice)]["Genre"]}

    Stage Name: {stage_names[stage_choice]}
    Stage Capacity: {stage_capacities[stage_choice]}
    Stage Location: {stage_locations[stage_choice]}

    Time Slot: {month} {day} {year}, {time_slot_choice}

    Confirm Schedule?

    1. Confirm
    2. Return to main menu """))
            try:
                if confirm == 1: # not integer so that it redirects user to menu on blank entry
                    add_schedule(performer_choice, stage_choice, year, month, day, time_slot_choice)
                else:
                    print(f"\nSchedule aborted")
            except ValueError:
                print("\nSchedule aborted")

        if choice == 2:
            print("view_performance()")

        if choice == 3 or choice == 4:
            sys.exit()

if __name__ == "__main__":
    main()
