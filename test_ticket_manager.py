import pytest
import ticket_manager as ticket

#tests if ticket is added correctly (darcy)
def test_add_ticket(): 
    ticket.ticket_name[:] = []
    ticket.ticket_price[:] = []
    ticket.ticket_quantity[:] = []
    
    ticket.add_ticket("test ticket", "10", "10")
    assert ticket.ticket_name == ["test ticket"]
    assert ticket.ticket_price == ["10"]
    assert ticket.ticket_quantity == ["10"]
    
#value error if ticket is empty (darcy)
def test_add_ticket_empty():
    with pytest.raises(ValueError):
        ticket.add_ticket("", "", "")
        
#tests to see if ticket returns correctly (darcy)
def test_view_ticket():
    ticket.ticket_name[:] = ["test ticket"]
    ticket.ticket_price[:] = ["10"]
    ticket.ticket_quantity[:] = ["10"]
    
    result = ticket.view_tickets()
    assert ticket.view_tickets() == [{"name": "test ticket", "price": "10", "quantity": "10"}]