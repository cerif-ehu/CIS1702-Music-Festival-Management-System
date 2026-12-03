"""
This file will be used to store all tests for performer_management.py
(Ashleigh)
"""

import pytest
import performer_management as performer

def test_add_performer():
    performer.performer_records.clear()
    performer.add_performer("test_name", "test_genre", "test_email", 0)
    
    assert performer.performer_records == {0:{
        "Name": performer.name,
        "Genre": performer.genre,
        "Email": performer.email
    }}
