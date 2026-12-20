import pytest
import ticket_manager as ticket

#tests if ticket is added correctly 
def test_add_ticket(): 
    ticket.ticket_name[:] = []
    ticket.ticket_price[:] = []
    ticket.ticket_quantity[:] = []
    
    ticket.add_ticket("test ticket", "10", "10")
    assert ticket.ticket_name == ["test ticket"]
    assert ticket.ticket_price == ["10"]
    assert ticket.ticket_quantity == ["10"]
    
#value error if ticket name is empty
def test_add_ticket_empty():
    with pytest.raises(ValueError):
        ticket.add_ticket("", "", "")