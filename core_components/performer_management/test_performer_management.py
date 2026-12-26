"""
This file will be used to store all tests for performer_management.py
(Ashleigh)
"""

import pytest
import core_components.performer_management.performer_management as performer

performer.performer_records = {
    "1": {
        "Performer Name": "test_name",
        "Genre": "test_genre",
        "Email": "test_email"
    }
}

def test_add_performer():
    assert performer.add_performer("test_name", "test_genre", "test_email") == {"1":{
        "Name": "test_name",
        "Genre": "test_genre",
        "Email": "test_email"
    }}

def test_add_same_performer():
    performer.performer_records.clear()
    performer.add_performer("test_name", "test_genre", "test_email")

    with pytest.raises(ValueError):
        performer.add_performer("test_name", "test_genre", "test_email")

def test_add_performer_empty_fields():
    performer.performer_records.clear()
    
    with pytest.raises(ValueError, match="All fields must be filled out"):
        performer.add_performer("", "", "")

def test_view_performer():
    performer.performer_records.clear()
    performer.add_performer("test_name", "test_genre", "test_email")
    
    assert performer.view_performer("1") == {"1":{
        "Name": "test_name",
        "Genre": "test_genre",
        "Email": "test_email"
    }}

def test_view_non_integer_performer():
    with pytest.raises((AssertionError, KeyError), match="Insert a whole number for Performer ID"):
        performer.view_performer("test_id")

def test_update_performer():
    assert performer.update_performer("1", "new_name", "new_genre", "new_email") == {"1":{
        "Name": "new_name",
        "Genre": "new_genre",
        "Email": "new_email"
    }}
