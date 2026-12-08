"""
This file will be used to store all tests for performer_management.py
(Ashleigh)
"""

import pytest
import core_components.performer_management.performer_management as performer

def test_add_performer():
    performer.performer_records.clear()
    performer.add_performer("test_name", "test_genre", "test_email", 0)
    
    assert performer.performer_records == {0:{
        "Name": "test_name",
        "Genre": "test_genre",
        "Email": "test_email"
    }}

def test_add_same_performer():
    performer.performer_records.clear()
    performer.add_performer("test_name", "test_genre", "test_email", 0)

    with pytest.raises(ValueError):
        performer.add_performer("test_name", "test_genre", "test_email", 0)

def test_add_performer_empty_fields():
    performer.performer_records.clear()
    
    with pytest.raises(ValueError, match="All fields must be filled out"):
        performer.add_performer("", "", "", 0)

def test_view_performer():
    performer.performer_records.clear()
    performer.add_performer("test_name", "test_genre", "test_email", 0)
    
    assert performer.view_performer(0) == {0:{
        "Name": "test_name",
        "Genre": "test_genre",
        "Email": "test_email"
    }}

def test_view_non_integer_performer():
    
    with pytest.raises(ValueError, match="Insert a whole number for Performer ID"):
        performer.view_performer("test_id")