import pytest 
from solvers.pattern import Pattern

# Test 1 - creating a block
def test_creating_block():
    pattern = Pattern(["s1"])
    pattern.create_new_block("s1")
    block = pattern.get_blocks()

    assert block[1] == {"s1"}
    
# Test 2 - adding to existing block
def test_adding_to_block():
    pattern = Pattern(["s1", "s2"])
    pattern.create_new_block("s1")

    pattern.add_to_block("s2", 1)
    block = pattern.get_blocks()

    assert block[1] == {"s1", "s2"}

# Test 3 - multiple blocks - correct id creation
def test_multi_blocks():
    pattern = Pattern(["s1", "s2"])
    pattern.create_new_block("s1")
    pattern.create_new_block("s2")

    block = pattern.get_blocks()

    assert block[1] == {"s1"}
    assert block[2] == {"s2"}
# Test 4 - remove step from block
def test_remove_block():
    pattern = Pattern(["s1", "s2"])
    pattern.create_new_block("s1")
    pattern.add_to_block("s2", 1)
    pattern.remove("s1")
    block = pattern.get_blocks()

    assert block[1] == {"s2"}

# Test 5 - removing last step from block should remove it
def test_remove_block_empty():
    pattern = Pattern(["s1", "s2"])
    pattern.create_new_block("s1")
    pattern.remove("s1")
    block = pattern.get_blocks()

    assert block == {}

# Test 6 - checking is complete method
def test_is_complete():
    pattern = Pattern(["s1", "s2"])
    pattern.create_new_block("s1")
    assert pattern.is_complete() is False

    pattern.add_to_block("s2", 1)
    assert pattern.is_complete() is True 

# Test 7 - assigned to block test 
def test_assigned_to_block():
    pattern = Pattern(["s1", "s2"])
    pattern.create_new_block("s1")
    assert pattern.assigned_to_block("s1") is True
    assert pattern.assigned_to_block("s2") is False 
   

# Test 8 - testing block of 
def test_block_of():
    pattern = Pattern(["s1", "s2"])
    pattern.create_new_block("s1")
    assert pattern.block_of("s1") == 1
    assert pattern.block_of("s2") is None 