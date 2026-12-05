import pytest
import stage_management as stage

def test_view_stage():

    stage.stage_names[:] = ["stage 1"]
    stage.stage_capacities[:] = ["1000"]
    stage.stage_locations[:] = ["A"]
    
    result = stage.view_stage(1)
    assert all(value in result for value in ("stage 1", "1000", "A"))

def test_view_out_of_range():
    stage.stage_names[:] = ["stage 1"]
    stage.stage_capacities[:] = ["1000"]
    stage.stage_locations[:] = ["A"]

    with pytest.raises(IndexError):
        stage.view_stage(2)

def test_view_not_in_list():
    stage.stage_names[:] = ["stage 1"]
    stage.stage_capacities[:] = ["1000"]
    stage.stage_locations[:] = ["A"]

    with pytest.raises(ValueError):
        stage.view_stage("nonexistent stage")

def test_view_empty():
    with pytest.raises(ValueError):
        stage.view_stage("")


def test_add_stage():
    stage.stage_names[:] = []
    stage.stage_capacities[:] = []
    stage.stage_locations[:] = []

    stage.add_stage("Test Stage", "1200", "Nowhere")
    assert stage.stage_names == ['Test Stage']
    assert stage.stage_capacities == ['1200']
    assert stage.stage_locations == ['Nowhere']

def test_add_same_stage(): # tests if duplicate stage names are allowed (ceri)
    stage.stage_names[:] = ["Test Stage"]
    stage.stage_capacities[:] = ["1200"]
    stage.stage_locations[:] = ["Nowhere"]
    with pytest.raises(ValueError):
        stage.add_stage("Test Stage", "1200", "Nowhere")

def test_add_no_value():
     with pytest.raises(ValueError):
        stage.add_stage("", "", "")


def test_delete_stage():
    stage.stage_names[:] = ["stage 1"]
    stage.stage_capacities[:] = ["1000"]
    stage.stage_locations[:] = ["A"]

    stage.delete_stage(1)

    assert stage.stage_names == []
    assert stage.stage_capacities == []
    assert stage.stage_locations == []
    
def test_stage_delete_out_of_range():
    stage.stage_names[:] = ["stage 1"]
    stage.stage_capacities[:] = ["1000"]
    stage.stage_locations[:] = ["A"]

    with pytest.raises(IndexError):
        stage.delete_stage(2)
        
def test_delete_not_in_list():
    stage.stage_names[:] = ["stage 1"]
    stage.stage_capacities[:] = ["1000"]
    stage.stage_locations[:] = ["A"]

    with pytest.raises(ValueError):
        stage.delete_stage("nonexistent stage")

def test_delete_empty():
    with pytest.raises(ValueError):
        stage.delete_stage("")

def test_update_stage():
    stage.stage_names[:] = ["stage 1"]
    stage.stage_capacities[:] = ["1000"]
    stage.stage_locations[:] = ["A"]

    stage.update_stage(1, "stage 2", "2000", "B")

    assert stage.stage_names == ["stage 2"]
    assert stage.stage_capacities == ["2000"]
    assert stage.stage_locations == ["B"]
    
def test_update_out_of_range():
    stage.stage_names[:] = ["stage 1"]
    stage.stage_capacities[:] = ["1000"]
    stage.stage_locations[:] = ["A"]

    with pytest.raises(IndexError):
        stage.update_stage(2, "stage 2", "2000", "B")
        
def test_update_not_in_list():
    stage.stage_names[:] = ["stage 1"]
    stage.stage_capacities[:] = ["1000"]
    stage.stage_locations[:] = ["A"]

    with pytest.raises(ValueError):
        stage.update_stage("nonexistent stage", "stage 2", "2000", "B")

def test_update_same_stage(): # tests if duplicate stage names are allowed (ceri)
    stage.stage_names[:] = ["stage 1", "stage 2"]
    stage.stage_capacities[:] = ["1000", "2000"]
    stage.stage_locations[:] = ["A", "B"]

    with pytest.raises(ValueError):
        stage.update_stage(2, "stage 1", "2000", "B")

def test_update_empty():
    with pytest.raises(ValueError):
        stage.update_stage(1, "", "", "")