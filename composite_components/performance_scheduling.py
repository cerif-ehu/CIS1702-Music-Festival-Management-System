import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent # shows sys where the root is, so that files from core_components (sibling directory) can be reached - ceri
if str(root) not in sys.path:
	sys.path.insert(0, str(root))

from core_components.stage_management import stage_management as stage
from core_components.vendor_management import vendor_management as vendor
 

stages_file = Path(stage.__file__).parent / "stages.json"
vendor_file = Path(vendor.__file__).parent / "vendors.json"


stage_names = stage.stage_names
stage_capacities = stage.stage_capacities
stage_locations = stage.stage_locations

vendor_records = vendor.vendor_records

def main():
	choice = int(input(""" 
						what do you want to do 

						1) assign schedule 
						2) view shcedule 
						3) view_stages
						4) view vendors

	"""))
	if choice == 1:
		print("hi")
	elif choice == 2:
		vendor.main() 
	elif choice == 3:
		stage.view_stage(1)
	elif choice == 4:
		vendor.vendor_view(1)

if __name__ == "__main__":
	main()