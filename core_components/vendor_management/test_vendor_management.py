"""This file will be used to store all tests for vendor_management (lucas) """
import pytest 
import core_components.vendor_management.vendor_management as vendor

def test_add_single_vendor():
    
    vendor.vendor_records.clear()
    vendor.add_vendor("Vendor 1", "Pizza", "A", 0)
    
    assert vendor.vendor_records == {0: {"Vendor ID": 0, 
                                         "Vendor Name": "Vendor 1",
                                         "Food Type": "Pizza", 
                                         "Pitch Location": "A"}}
    
def test_add_vendor_ValueError():
    
    vendor.vendor_records.clear()
    
    vendor.add_vendor("Vendor 1", "Pizza", "A", 0)
    
    with pytest.raises(ValueError):
        vendor.add_vendor("Vendor 1", "Burgers", "A", 0)
        
def test_add_vendor_no_fields_filled_out():
    vendor.vendor_records.clear()
    
    with pytest.raises(ValueError, match= "All Fields must be filled out"):
        vendor.add_vendor("", "", "", 0)
        
def test_delete_vendor():
    vendor.vendor_records.clear()
    
    vendor.add_vendor("Vendor 1", "Pizza", "A", 0)
    vendor.add_vendor("Vendor 2", "Burgers", "B", 1)
    vendor.delete_vendor(0)
    
    assert vendor.vendor_records == {1: {"Vendor ID": 1, 
                                         "Vendor Name": "Vendor 2", 
                                         "Food Type": "Burgers", 
                                         "Pitch Location": "B"}}
    
def test_delete_vendor_not_in_records():
    vendor.vendor_records.clear()
    
    vendor.add_vendor("Vendor 1", "Pizza", "A", 0)
   
    with pytest.raises(KeyError, match = "Vendor ID not in records"):
        vendor.delete_vendor(1)
        
def test_delete_vendor_empty_feild():
    
    with pytest.raises(ValueError, match = "Please enter a whole number"):
        vendor.delete_vendor("")
        
def test_view_vendor():
    vendor.vendor_records.clear()
        
    vendor.add_vendor("Vendor 1", "Pizza", "A", 0)
    
    assert vendor.view_vendor(0) == ("Vendor ID: 0\n"
                                     "Vendor Name: Vendor 1\n"
                                     "Food Type: Pizza\n"
                                     "Pitch Location: A\n")
    
def test_view_vendor_not_in_record():
    vendor.vendor_records.clear()
            
    vendor.add_vendor("Vendor 1", "Pizza", "A", 0)
    
    with pytest.raises(KeyError, match = "Vendor ID not in Record"):
        vendor.view_vendor(1)
        
def test_view_vendor_empty_feild():
    vendor.vendor_records.clear()
                
    vendor.add_vendor("Vendor 1", "Pizza", "A", 0)
    
    with pytest.raises(ValueError, match = "Please enter a whole number"):
        vendor.view_vendor("")
        
def test_update_vendor():
    vendor.vendor_records.clear()
                    
    vendor.add_vendor("Vendor 1", "Pizza", "A", 0)
    
    vendor.update_vendor("Vendor 1", "Burgers", "B", 0)
    assert vendor.vendor_records == {0: {
                                            "Vendor ID" : 0,
                                            "Vendor Name": "Vendor 1",
                                            "Food Type": "Burgers",
                                            "Pitch Location": "B"
                                         }}
    
def test_update_not_in_record():
     vendor.vendor_records.clear()
                        
     with pytest.raises(KeyError, match = "Vendor not in record"):
         vendor.update_vendor("Vendor 1", "Burgers", "B", 0)
         
         
def test_update_vendor_field_empty():
    vendor.vendor_records.clear()
    
    vendor.add_vendor("Vendor 1", "Pizza", "A", 0)
    
    with pytest.raises(ValueError, match = "All fields must be filled out"):
        vendor.update_vendor("","","",0)
    
    with pytest.raises(ValueError, match = "Vendor ID must be a whole number"):
        vendor.update_vendor("Vendor 1", "Burger", "B", "a")