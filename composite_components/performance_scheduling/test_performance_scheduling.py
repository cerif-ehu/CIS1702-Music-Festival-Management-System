import pytest
import performance_scheduling as performance

performance.scheduling_records = {}

test_performerdict = { # test performer dictionary
    "1": {
        "Performer Name": "test_name",
        "Genre": "test_genre"
    }
}
test_stage_names = ["StageA"] # test lists
test_stage_capacities = [1200]
test_stage_locations = ["Ormskirk"]

performance.performer_records = test_performerdict
performance.stage_names = test_stage_names
performance.stage_capacities = test_stage_capacities
performance.stage_locations = test_stage_locations

def test_schedule_add():
    performance.add_schedule(1, 0, 2026, 12, 31, 4)
    assert performance.scheduling_records == {
            "0": {
        "Performer Name": "test_name",
        "Genre": "test_genre",
        "Stage Name": "StageA",
        "Stage Capacity": 1200,
        "Stage Location": "Ormskirk",
        "Time Slot": [
            [
                2026,
                12,
                31
            ],
            4
        ]
    }
}

def schedule_add_not_in_list():
    with pytest.raises(IndexError):
        performance.add_schedule(999, 999, 999, 999, 999, 999)

def schedule_add_not_int():
    with pytest.raises(ValueError):
        performance.add_schedule("Name", "Stage", "Year", "Month", "Day", "Time Slot")