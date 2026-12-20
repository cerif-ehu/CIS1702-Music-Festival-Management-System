from file_handler import load_tickets, save_tickets

tickets = load_tickets()

def add_ticket():
    
    ticket_name = input("Enter ticket name: ")
    ticket_price = float(input("Enter ticket price: "))
    ticket_quantity = int(input("Enter ticket quantity: "))

    ticket = {
        "name": ticket_name,
        "price": ticket_price,
        "quantity": ticket_quantity    
        }
    
    tickets.append(ticket)
    
    save_tickets(tickets)
    
    print("Ticket added")
    
def view_tickets():
    
    for ticket in tickets:
        print(ticket)

def update_ticket():
    
    ticket_name = input("Ticket to update: ")
    
    for ticket in tickets:
        
        if ticket["name"] == name:
            
            ticket["price"] = float(input("new price:"))
            ticket["quantity"] = int(input("new quantity:"))
            save_tickets(tickets)
            print("Ticket updated")
            
def delete_ticket():
    
    ticket_name = input("ticket to delete:")
    
    for ticket in tickets:
        if ticket["name"] == name:
            
            tickets.remove(ticket)
            save_tickets(tickets)
            print("Ticket deleted")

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
        
        elif choice == "2":
            view_tickets()
        
        elif choice == "3":
            update_ticket()
        
        elif choice == "4":
            delete_ticket()

        elif choice == "5":
            break
menu()