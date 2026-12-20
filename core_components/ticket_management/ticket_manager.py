tickets = []

#adds tickets with the name, price and quantity to the tickets list (Darcy)
def add_ticket():
    
    name = input("Enter ticket name: ")
    price = float(input("Enter ticket price: "))
    quantity = int(input("Enter ticket quantity: "))
    
    ticket = {
        "name": name,
        "price": price,
        "quantity": quantity    
        }
    
    tickets.append(ticket)
    
    print("Ticket added")

#views all tickets in the tickets list (Darcy)
def view_tickets():
    
    for ticket in tickets:
        print(ticket)
        
#updates the price and quantity of a ticket in the tickets list (Darcy)
def update_ticket():
    
        name = input("Ticket to update: ")
    
    for ticket in tickets:
        
        if ticket["name"] == name:
            
            ticket["price"] = float(input("new price:"))
            ticket["quantity"] = int(input("new quantity:"))
            print("Ticket updated")

#deletes a ticket from the tickets list (Darcy)       
def delete_ticket():
    
    name = input("ticket to delete:")
    
    for ticket in tickets:
        if ticket["name"] == name:
            
            tickets.remove(ticket)
            print("Ticket deleted")

#menu function that allows the user to choose between adding, viewing, updating, deleting tickets or exiting the program (Darcy)           
def menu():
    while True:
        choice = input(
'''1. Add Ticket 
    2. View Tickets 
    3. Update Ticket 
    4. Delete Ticket 
    5. Exit 
    choose an option: '''
    )
        if choice == "1":
            add_ticket()
        
        elif choice =="2":
            view_tickets()
        
        elif choice == "3":
            update_ticket()
        
        elif choice == "4":
            delete_ticket()

        elif choice == "5":
            break