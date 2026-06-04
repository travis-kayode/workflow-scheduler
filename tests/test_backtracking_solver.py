import pytest
from domain.problem_instance import ProblemInstance
from solvers.backtracking_solver import BacktrackingSolver

# Test 1 - Valid satisfiable instance 
def test_sat_instance():
    steps = ["s1"]
    users = ["u1"]
    auth = {"s1" : ["u1"]}
    instance = ProblemInstance(steps, users, auth, [], [])
    solver = BacktrackingSolver()
    result = solver.solve(instance)
    assert result["is_sat"] is True 
    assert result["assignment"]["s1"] == "u1"


#Test 2 - Unsatisfiable instance 
def test_unsat_instance():
    steps = ["s1", "s2"]
    users = ["u1"]
    auth = {
        "s1" : ["u1"],
        "s2" : ["u1"]
    }
    sod = [("s1", "s2")]

    instance = ProblemInstance(steps, users, auth, sod, [])
    solver = BacktrackingSolver()
    result = solver.solve(instance)
    assert result["is_sat"] is False
    assert result["assignment"] is None


#Test 3 - Assignment that respects auth and constraints 
def test_sat_auth_cons():
    steps = ["s1", "s2", "s3"]
    users = ["u1", "u2"]
    auth = {
        "s1" : ["u2"],
        "s2" : ["u1", "u2"],
        "s3" : ["u1"]
    }

    sod = [("s2", "s3")]
    bod = [("s1", "s2")]

    instance = ProblemInstance(steps, users, auth, sod, bod)
    solver = BacktrackingSolver()
    result = solver.solve(instance)
    assert result["is_sat"] is True
    assert result["assignment"]["s1"] == "u2"
