import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent.parent # shows sys where the root is, so that files from core_components (sibling directory) can be reached - ceri
if str(root) not in sys.path:
	sys.path.insert(0, str(root))

from core_components.stage_management import stage_management as stage
from core_components.vendor_management import vendor_management as vendor

allocation_file = Path(__file__).parent / "allocated_vendors.json"
stages_file = Path(stage.__file__).parent / "stages.json"
vendor_file = Path(vendor.__file__).parent / "vendors.json"

stage_names = stage.stage_names
stage_capacities = stage.stage_capacities
stage_locations = stage.stage_locations

vendor_records = vendor.vendor_records

def main():
	while True:
		try:
			choice = int(input(""" 
			Please pick an option 1-3:
			1. Assign a Vendor
			2. View Allocations
			3. Remove Allocations
			4. Exit
			"""))
		except ValueError:
			input("Error: Please pick a number from 1 to 4.")
			continue

		if choice == 1:
			stage_choice = int(input(stage.item_print("add a vendor to"))) # prints every existing stage and lets users pick its number or name (ceri)
			stage.validate_stage(stage_choice)

			# TODO: add a for loop/selector for a vendor (ceri)
			# TODO: make validate_stage work?? maybe just make a new validation function (ceri)

			# allocation_save(stage_choice, Vendor_ID, Pitch_Location) or something

		elif choice == 2:
			vendor.main() 
		elif choice == 3:
			sys.exit()

if __name__ == "__main__":
	main()