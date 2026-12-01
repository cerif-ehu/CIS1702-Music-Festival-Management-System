with open("stages.txt", "r") as stage_file:
    stages = stage_file.read().splitlines()


def read_values(line_number):
    if line_number >= len(stages) or not stages[line_number]:
        return []
    return stages[line_number].split(",")


stage_names = read_values(1)
stage_capacities = read_values(4)
stage_locations = read_values(7)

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

        input("\nPress enter to return to the menu.")

if __name__ == "__main__":
    main()