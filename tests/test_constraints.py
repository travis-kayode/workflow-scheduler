import pytest
from domain.assignment import Assignment
from solvers.pattern import Pattern
from constraints.separation_of_duty import SeparationOfDuty
from constraints.binding_of_duty import BindingOfDuty




#Test 1 - SoD -  Not violated as no SoD steps are assigned 
def test_SoD_no_steps_assgined():
    assignments = Assignment(["s1", "s2"])
    sod = SeparationOfDuty("s1", "s2")
    assert sod.is_violated(assignments) is False

#Test 2 - SoD - Not violated only 1 step assinged
def test_SoD_one_step_assgined():
    assignments = Assignment(["s1", "s2"])
    assignments.assign("s1", "u1")
    sod = SeparationOfDuty("s1", "s2")
    assert sod.is_violated(assignments) is False

#Test 3 - SoD - violated same user assinged to both steps
def test_SoD_same_user():
    assignments = Assignment(["s1", "s2"])
    assignments.assign("s1", "u1")
    assignments.assign("s2", "u1")
    sod = SeparationOfDuty("s1", "s2")
    assert sod.is_violated(assignments) is True

#Test 4 - SoD - Not violated steps assigned different users 
def test_SoD_diff_user():
    assignments = Assignment(["s1", "s2"])
    assignments.assign("s1", "u1")
    assignments.assign("s2", "u2")
    sod = SeparationOfDuty("s1", "s2")
    assert sod.is_violated(assignments) is False

#Test 5 - SoD -  Not violated as no SoD steps are assigned. PATTERN 
def test_SoD_no_steps_assgined_pattern():
    pattern = Pattern(["s1", "s2"])
    sod = SeparationOfDuty("s1", "s2")
    assert sod.is_violated_pattern(pattern) is False

#Test 6 - SoD - Not violated only 1 step assinged. PATTERN
def test_SoD_one_step_assgined_patttern():
    pattern = Pattern(["s1", "s2"])
    pattern.create_new_block("s1")
    sod = SeparationOfDuty("s1", "s2")
    assert sod.is_violated_pattern(pattern) is False

#Test 7 - SoD - violated same step assinged PATTERN
def test_SoD_same_user_pattern():
    pattern = Pattern(["s1", "s2"])
    pattern.create_new_block("s1")
    pattern.add_to_block("s2", 1)
    sod = SeparationOfDuty("s1", "s2")
    assert sod.is_violated_pattern(pattern) is True

#Test 8 - SoD - Not violated steps assigned different blocks PATTERN 
def test_SoD_diff_user_pattern():
    pattern = Pattern(["s1", "s2"])
    pattern.create_new_block("s1")
    pattern.create_new_block("s2")
    sod = SeparationOfDuty("s1", "s2")
    assert sod.is_violated_pattern(pattern) is False

#Test 9 - Ensuring invlove method works for SoD
def test_involves_SoD():
    sod = SeparationOfDuty("s1", "s2")
    assert sod.involves("s1") is True 
    assert sod.involves("s2") is True 
    assert sod.involves("s3") is False
   

#Test 10 - BoD -  Not violated as no BoD steps are assigned 
def test_BoD_no_steps_assgined():
    assignments = Assignment(["s1", "s2"])
    bod = BindingOfDuty("s1", "s2")
    assert bod.is_violated(assignments) is False

#Test 11 - BoD - Not violated only 1 step assinged
def test_BoD_one_step_assgined():
    assignments = Assignment(["s1", "s2"])
    assignments.assign("s1", "u1")
    bod = BindingOfDuty("s1", "s2")
    assert bod.is_violated(assignments) is False

#Test 12 - BoD - Not violated same user assinged to both steps
def test_BoD_same_user():
    assignments = Assignment(["s1", "s2"])
    assignments.assign("s1", "u1")
    assignments.assign("s2", "u1")
    bod = BindingOfDuty("s1", "s2")
    assert bod.is_violated(assignments) is False

#Test 13 - BoD -violated steps assigned different users 
def test_BoD_diff_user():
    assignments = Assignment(["s1", "s2"])
    assignments.assign("s1", "u1")
    assignments.assign("s2", "u2")
    bod = BindingOfDuty("s1", "s2")
    assert bod.is_violated(assignments) is True

#Test 14 - Ensuring invlove method works for BoD
def test_involves_BoD():
    bod = BindingOfDuty("s1", "s2")
    assert bod.involves("s1") is True 
    assert bod.involves("s2") is True 
    assert bod.involves("s3") is False