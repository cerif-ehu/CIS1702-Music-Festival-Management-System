import json
import sys
import json 
from pathlib import Path

root = Path(__file__).resolve().parent.parent.parent # shows sys where the root is, so that files from core_components (sibling directory) can be reached - ceri
if str(root) not in sys.path:
	sys.path.insert(0, str(root))

from core_components.stage_management import stage_management as stage
from core_components.vendor_management import vendor_management as vendor

allocation_file_path = Path(__file__).parent / "allocated_vendors.json"
stages_file = Path(stage.__file__).parent / "stages.json"
vendor_file_path = Path(vendor.__file__).parent / "vendors.json"

with open(vendor_file_path) as vendor_file:
	vendor_records = json.load(vendor_file)
		
with open(allocation_file_path) as allocation_file:
	allocation = json.load(allocation_file)

stage_names = stage.stage_names
stage_capacities = stage.stage_capacities
stage_locations = stage.stage_locations

def assign(stage_choice, vendor_choice, newdictionary):
   length = len(newdictionary) 
   new = str(length) 
   print("ID assinged", new)
   newdictionary[new] = {
				"Stage Name": stage_names[stage_choice],
				"Stage Location": stage_locations[stage_choice],
				"Vendor Name": vendor_records[str(vendor_choice)]['Vendor Name'],
				"Food Type": vendor_records[str(vendor_choice)]['Food Type'],
				"Pitch Location": vendor_records[str(vendor_choice)]['Pitch Location']
			}
   
   confirm = input(f"""
			Stage Name: {newdictionary[new]['Stage Name']}
			Stage Location: {newdictionary[new]['Stage Location']}
			
			Vendor Name: {newdictionary[new]['Vendor Name']}
			Food Type: {newdictionary[new]['Food Type']}
			Pitch Location: {newdictionary[new]['Pitch Location']}
		
		Confirm booking?
		
			1. Confirm
			2. Return to main menu """)
   
   if confirm == "1":
					with open(allocation_file_path, "w") as allocation_file:
						json.dump(newdictionary, allocation_file, indent=4)
					print("\nAllocation added")
					return newdictionary
					
     
   else:
					print("\nAllocation aborted")

def validate(value, validation_type="stage", func=None):
	"""
	This function checks if a name/value from either integer is valid. If not, it sends a message that indicates the data is invalid. (ceri)
	
	// PARAMETERS:

	- value: the data to check, can either be a stage/performer name or ID
	- validation_type: can be either "stage" or "vendor", depending on what is being checked. defaults to false
	- func: the function to be ran if validation fails. this is used to restart the function, or redirect to main menu. defaults to main
	"""
	if func is None:
		func = main
	if validation_type == "stage":
			try:
				valid = int(value) in range(0, len(stage_names))
			except (TypeError, ValueError):
				valid = False

	elif validation_type == "vendor":
			try:
				valid = int(value) in range(0, len(vendor_records))
			except (TypeError, ValueError):
				valid = False
	else:
		raise ValueError("validation_type must be 'stage' or 'vendor'")

	if not valid:
		input(f"{value} is not a registered {validation_type}. Press enter to continue: ")
		func()

# TODO: add each file path to be accessed into main function as parameter - (lucas)
def main():
 with open (allocation_file_path, "r") as allocation_file:
     newdictionary = json.load(allocation_file)        
 while True:
		try:
			choice = int(input(""" 
			Please pick an option 1-4:
			1. Assign a Vendor
			2. View a Allocation
			3. View all Allocations
			4. Remove Allocations
			5. Exit
			"""))
		except ValueError:
			input("Error: Please pick a number from 1 to 4.")
			continue

		if choice == 1:
			stage_input = str(int(stage.item_print("add a vendor to")) - 1)  # get user input
			validate(stage_input, "stage")  # validate before subtracting 1
			stage_choice = (int(stage_input))  # safe to subtract now
			print("\n")

			for vendor_key in vendor_records:
				print(f"	{(int(vendor_key) + 1)}. {vendor_records[vendor_key]['Vendor Name']}")
			vendor_choice = str(int(input("\nEnter the vendor number: ")) - 1)
			validate(vendor_choice, "vendor")

			newdictionary = assign(stage_choice, vendor_choice, newdictionary)
			

		elif choice == 2:
				for key in allocation.keys():
					print(key)
     
				allocation_chosen = str(input("Enter which allocation ID to view"))
				for key , value in allocation[allocation_chosen].items():
					print(key, ":", value)

		elif choice == 3:

				for key, value in allocation.items():
							print("=" * 12)
							print(key, value)	
    
		elif choice == 4:
			for key in allocation.keys():
				print(key)
    
			allocation_chosen = str(input("which allocation ID do you want to delete: "))

			with open(allocation_file_path, "w") as allocation_file:
				del(newdictionary[allocation_chosen])
    
				json.dump(newdictionary, allocation_file, indent=4)

		elif choice == 5:
				break 

if __name__ == "__main__":
	main()