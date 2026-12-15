"""This file will be used to store the code for the vendor management core component (lucas)"""
import json 
from pathlib import Path

vendor_file = Path(__file__).parent / "vendors.json"
vendor_records = {}
def save_vendors():
    with open(vendor_file, "w") as vendor_file:
        json.dump(vendor_records, vendor_file, indent = 4)

def add_vendor(name, food_type, pitch_location, id):
    """Function that will add vendor information to vendor_records (lucas)"""
    
    if str(id) in vendor_records:
                raise ValueError("Vendor ID alreadyexists ")
            
    if not name.strip() or not food_type.strip() or not pitch_location.strip():
                raise ValueError("All Fields must be filled out")
    
    vendor_records[str(id)] = {
                    "Vendor ID": id,
                    "Vendor Name": name,
                    "Food Type": food_type,
                    "Pitch Location": pitch_location
            
                }
    
    save_vendors()
          
    id += 1
    print("Vendor added")
    return id 
        
def delete_vendor(deleting):
    """Function to delete a chosen vendor from vendor_records (lucas)"""
    try:
         int(deleting)
    except ValueError:
        raise ValueError("Please enter a whole number")
    
    if deleting in vendor_records:
        del vendor_records[deleting]
        save_vendors()
        print(f"vendor {deleting} deleted")
    else:
        raise KeyError("Vendor ID not in records")
    
def view_vendor(viewing):
    "This function will print out items in dictionary one by one for chosen vendor (lucas)"
    try:
        int(viewing)
    except ValueError:
        raise ValueError("Please enter a whole number")
    
    if viewing not in vendor_records:
        raise KeyError("Vendor ID not in Record")
    
    output = ""
    for key, value in vendor_records[viewing].items():
        output += (f"{key}: {value}\n")
    
    return output 

def update_vendor(name, food_type, pitch_location, updating):
    """This code will update the chosen Vendors Information (lucas )"""
    try:
         int(updating)
        
    except:
        raise ValueError("Vendor ID must be a whole number")
    
    if name.strip() or food_type.strip() or pitch_location.strip():
        if updating in vendor_records:
            vendor_records[updating] = {"Vendor ID": updating,
                                        "Vendor Name": name,
                                        "Food Type": food_type,
                                        "Pitch Location": pitch_location}
            save_vendors()
            print(f"updated vendor {updating}")
        else:
            raise KeyError("Vendor not in records")
        
    else: 
        raise ValueError("All fields must be filled out")
    
def main():
    """main function that main code for vendor management will executed (lucas)"""
    global vendor_records
    global vendor_file
    with open(vendor_file, "r") as vendor_file:
         vendor_records = json.load(vendor_file)

    next_vendor_id = len(vendor_records) 
    while True:
        try:
            choice = int(input("""
                                    Select an option:
                                    
                                    1. Add a vendor
                                    2. Delete a vendor
                                    3. view a vendor
                                    4. Update a vendor 
                                    5. exit 
                            
                            """))
            
            if choice == 1:
                #catches ValueError from add_vendor (lucas)
                try:     
                        vendor_name = input("Eneter Vendor Name:")
                        food_type = input("Enter Food Type:")
                        pitch_location = input("Enter Pitch Location:")
                        next_vendor_id = add_vendor(vendor_name, food_type, pitch_location, next_vendor_id)
                        
                except ValueError as error:
                    print(error)      
            
                
            elif choice == 2:
                #catches KeyError and ValueError inside of delete_vendor (lucas)
                try:
                    deleting = input("Enter Vendor ID to delete: ")
                    delete_vendor(deleting)
                
                except (KeyError, ValueError) as error:
                    print(error)
                    
            elif choice == 3:
                #catches KeyError from view_vendor (lucas)
                print("Vendors to view: ")
                for keys in vendor_records.keys():
                    print(keys)
                try:
                    viewing = input("Enter Vendor ID to view")
                    print(view_vendor(viewing))
                except KeyError as error:
                    print(error)
                    
            elif choice == 4:
                
                try:
                    updating = input("Enter Vendor ID to update: ")
                    vendor_name = input("Enter Vendor Name: ")
                    food_type = input("Enter Vendor Food Type: ")
                    pitch_location = input("Enter Pitch location: ")
                    print(update_vendor(vendor_name, food_type, pitch_location, updating))
                except (KeyError, ValueError) as error:
                    print(error)
            elif choice == 5:
                break
        except ValueError:
            print("enter a whole number")
       
if __name__ == "__main__": #initilizer will call main function when file is exeucuted (lucas)
    main()