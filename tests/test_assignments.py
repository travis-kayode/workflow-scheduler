import pytest 
from domain.assignment import Assignment

#Test 1 - No assignments / empty state
def test_construction_empty():
    test = Assignment(["s1", "s2"])
    assert test.is_complete() is False
    assert test.is_assigned("s1") is False
    assert test.get("s1") is None 

#Test 2 - Testing if step can be assigned user
def test_assignment():
    test = Assignment(["s1", "s2"])
    test.assign("s1", "u1")
    assert test.is_assigned("s1") is True 
    assert test.get("s1") == "u1"

#Test 3 - Testing if step can be unassigned
def test_unassignment():
    test = Assignment(["s1", "s2"])
    test.assign("s1", "u2")
    test.unassign("s1")
    assert test.is_assigned("s1") is False
    assert test.get("s1") is None

#Test 4 - Testing if completeness true when all steps assinged 
def test_complete_assignment():
    test = Assignment(["s1", "s2"])
    test.assign("s1", "u1")
    test.assign("s2", "u2")
    assert test.is_complete() is True 

#Test 5 - Testing if error is raised if try to assing same step twice 
def test_duplicate_assingment():
    test = Assignment(["s1", "s2"])
    test.assign("s1", "u1")
    
    with pytest.raises(ValueError):
        test.assign("s1", "u1")

#Test 6 - Testing if unknown step raises value error 
def test_unknown_step_assingment():
    test = Assignment(["s1", "s2"])
    with pytest.raises(ValueError):
        test.assign("s99", "u1")
