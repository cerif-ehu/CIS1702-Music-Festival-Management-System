import json

def load_tickets():
    
    try:
        with open("tickets.json", "r") as file:
            return json.load(file)
    
    except FileNotFoundError:
        return []

def save_tickets(tickets):
    
    with open("tickets.json", "w") as file:
        json.dump(tickets, file, indent=4)
