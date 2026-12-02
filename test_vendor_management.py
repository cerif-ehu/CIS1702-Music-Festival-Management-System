"""This file will be used to store all tests for vendor_management (lucas) """
import pytest 
import vendor_management as vendor

def test_add_single_vendor():
    
    vendor.vendor_records.clear()
    vendor.add_vendor("Vendor 1", "Pizza", "A", 0)
    
    assert vendor.vendor_records == {0: {"Vendor ID": 0, "Vendor Name": "Vendor 1", "Food Type": "Pizza", "Pitch Location": "A"}}