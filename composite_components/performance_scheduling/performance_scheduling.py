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
            #print("\nAvailable Performers:\n")
            for i in performer_records:
                print(f"	{i}. {performer_records[str(i)]['Performer Name']} ({performer_records[str(i)]['Performer Name']})")
            performer_choice = int(input("Select a performer: "))

            stage_input = str(int(stage.item_print("use")) - 1)  # get user input
			#validate(stage_input, "stage")
            stage_choice = (int(stage_input))  # safe to subtract now

            day = int(input("Select a day (1-31): "))
            count = 0
            for i in list(["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]):
                 count += 1
                 print(f"{count}. {i}")
            month = int(input("Select a month: "))
            year = int(input("Select a year: "))

            count = 0
            for i in time_slots:
                if [[year,month,day],count] in scheduling_records.items():
                     print("Duplicate entry found")
                     continue
                count += 1
                print(f"{count}. {i}")
            time_slot_choice = (int(input("Select a time slot: ")) - 1)

        if choice == 2:
            print("view_performance()")

        if choice == 3:
            sys.exit()

if __name__ == "__main__":
	main()
