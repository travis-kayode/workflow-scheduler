import pytest 
from domain.problem_instance import ProblemInstance
import copy

def make_valid_instance():
    return  {
               "steps" : ['s1', 's2', 's3'],
               "users" : ['Alice', 'Bob', 'Charlie'],
                "auth" : { 
                            's1' : ['Alice', 'Bob', 'Charlie'],
                            's2' : ['Alice', 'Bob', 'Charlie'],
                            's3' : ['Alice', 'Bob', 'Charlie']
                        },
                "sod" : [('s1', 's2')],
                "bod" : [('s1', 's2')]
    }
    
#Test 1 - Valid input -> expected to pass
def test_valiation_pass():
    data = copy.deepcopy(make_valid_instance())
    instance = ProblemInstance(**data)
    assert len(instance.steps_set) == 3
    assert set(instance.auth_set["s1"]) == {"Alice", "Bob", "Charlie"}
    assert "Alice" in instance.auth_set["s1"]

#Test 2 - Auth contains step not in steps -> expected to fail
def test_auth_invalid_step():
    data = copy.deepcopy(make_valid_instance())
    data["auth"]["s999"] = []
    
    with pytest.raises(ValueError):
        ProblemInstance(**data)

#Test 3 - Step exists but has no Auth entry -> expected to fail
def test_step_no_auth():
    data = copy.deepcopy(make_valid_instance())
    del(data["auth"]["s2"])

    with pytest.raises(ValueError):
        ProblemInstance(**data)

#Test 4 - Step has empty authorised users -> expected to fail
def test_step_no_auth_users():
    data = copy.deepcopy(make_valid_instance())
    data["auth"]["s1"] = []

    with pytest.raises(ValueError):
        ProblemInstance(**data)

#Test 5 - Auth contains user not in user list -> expected to fail
def test_auth_invalid_user():
    data = copy.deepcopy(make_valid_instance())
    data["auth"]["s1"].append("Travis")

    with pytest.raises(ValueError):
        ProblemInstance(**data)

#Test 6 - SoD references an unknown step -> expected to fail
def test_sod_invalid_step():
    data = copy.deepcopy(make_valid_instance())
    data["sod"] = [("s1", "s999")]

    with pytest.raises(ValueError):
        ProblemInstance(**data)

#Test 7 - BoD references an unknown step -> expected to fail
def test_bod_invalid_step():
    data = copy.deepcopy(make_valid_instance())
    data["bod"] = [("s1", "s999")]

    with pytest.raises(ValueError):
        ProblemInstance(**data)
    
#Test 8 - SoD entry isnt a pair -> expected to fail
def test_sod_not_pair():
    data = copy.deepcopy(make_valid_instance())
    data["sod"] = [("s1")]

    with pytest.raises(ValueError):
        ProblemInstance(**data)
    
#Test 9 - BoD entry isnt a pair -> expected to fail
def test_bod_not_pair():
    data = copy.deepcopy(make_valid_instance())
    data["bod"] = [("s1", "s2", "s3")]

    with pytest.raises(ValueError):
        ProblemInstance(**data) 

   