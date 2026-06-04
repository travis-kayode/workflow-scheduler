from experiments.instance_generator import generate_instance
from domain.problem_instance import ProblemInstance


def test_generate_instance_sizes():
    config = {
        "num_steps": 5,
        "num_users": 3,
        "num_sod": 2,
        "num_bod": 1,
        "auth_density": 0.5,
    }

    data = generate_instance(config, seed=42)

    assert len(data["steps"]) == 5
    assert len(data["users"]) == 3
    assert len(data["sod"]) == 2
    assert len(data["bod"]) == 1


def test_every_step_has_auth():
    config = {
        "num_steps": 6,
        "num_users": 2,
        "num_sod": 0,
        "num_bod": 0,
        "auth_density": 0.1,
    }

    data = generate_instance(config, seed=1)

    for step in data["steps"]:
        assert step in data["auth"]
        assert len(data["auth"][step]) >= 1


def test_constraints_reference_valid_steps():
    config = {
        "num_steps": 7,
        "num_users": 4,
        "num_sod": 3,
        "num_bod": 2,
        "auth_density": 0.5,
    }

    data = generate_instance(config, seed=10)

    step_set = set(data["steps"])

    for s1, s2 in data["sod"]:
        assert s1 in step_set
        assert s2 in step_set

    for s1, s2 in data["bod"]:
        assert s1 in step_set
        assert s2 in step_set


def test_generated_instance_builds_problem_instance():
    config = {
        "num_steps": 5,
        "num_users": 4,
        "num_sod": 2,
        "num_bod": 2,
        "auth_density": 0.5,
    }

    data = generate_instance(config, seed=99)

    instance = ProblemInstance(**data)
    assert len(instance.steps) == 5