from domain.problem_instance import ProblemInstance
from experiments.instance_generator import generate_instance

def one_solver_one_instance(raw_instance, solver):
    problem = ProblemInstance(**raw_instance)

    result = solver.solve(problem)

    return {
        "solver": solver.name(),
        "is_sat": result["is_sat"],
        "runtime": result["runtime"],
        "num_steps": len(raw_instance["steps"]),
        "num_users": len(raw_instance["users"]),
        "num_sod": len(raw_instance["sod"]),
        "num_bod": len(raw_instance["bod"])
    }

def all_solvers_one_instance(raw_instance, solvers):

    results = []

    for solver in solvers:
        solver_result = one_solver_one_instance(raw_instance, solver)
        results.append(solver_result)

    
    return results

def many_generated_instances(data, solvers, seeds):
    
    experiment_results = []

    for seed in seeds:
        raw_instance = generate_instance(data, seed = seed)
        rows = all_solvers_one_instance(raw_instance, solvers)
        for row in rows:
            row['seed'] = seed
        experiment_results.extend(rows)

    return experiment_results





