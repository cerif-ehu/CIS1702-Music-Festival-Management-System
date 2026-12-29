import pytest
import vendor_allocation as allocate

test_vendordict = { # test dictionary
        "0": {
        "Vendor ID": "0",
        "Vendor Name": "Vendor 1",
        "Food Type": "Burger",
        "Pitch Location": "B"
    }
}

test_stage_names = ["StageA"] # test lists
test_stage_locations = ["Ormskirk"]

def test_vendor_assign(): # checks that vendor_assign joins stage and  vendor data into a dictionary correctly (ceri)
    newdictionary = {}
    stage_choice = "StageA"
    vendor_choice = "Vendor 1"

    allocate.assign(stage_choice, vendor_choice, newdictionary) # function that adds the allocation idk if two parameters is enough

    assert newdictionary == {
    "0": {
        "Stage Name": "StageA",
        "Stage Location": "Ormskirk",
        "Vendor Name": "Vendor 1",
        "Food Type": "Burger",
        "Pitch Location": "B"
        }
    }

def test_vendor_assign_not_in_list():
    stage_choice = "nonexistent stage"
    vendor_choice = "Vendor 1"

    with pytest.raises(IndexError):
        allocate.assign(stage_choice, vendor_choice)

def test_vendor_assign_not_in_dictionary():
    stage_choice = "StageA"
    vendor_choice = "nonexistent vendor"

    with pytest.raises(KeyError):
        allocate.assign(stage_choice, vendor_choice)

def test_view_allocation():
    result = allocate.view_allocation(1)
    assert all(value in result for value in ("StageA", "Ormskirk", "Vendor 1", "Burger", "B"))

def test_view_allocation_not_in_dictionary():
    view_choice = 500
    with pytest.raises(KeyError or ValueError):
        allocate.view_allocation(view_choice)

