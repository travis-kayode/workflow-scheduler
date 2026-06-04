from experiments.instance_generator import generate_instance
from experiments.runner import many_generated_instances
from experiments.results import save_results_to_csv
from solvers.backtracking_solver import BacktrackingSolver
from solvers.fpt_solver import FptSolver


def run_vary_steps_experiment():
    solvers = [BacktrackingSolver(), FptSolver()]
    seeds = [1, 2, 3, 4, 5, 6, 7, 8]

    all_results = []

    for num_steps in [4, 5, 6, 7, 8, 9, 10, 11]:
        config = {
            "num_steps": num_steps,
            "num_users": 10,
            "num_sod": 3,
            "num_bod": 1,
            "auth_density": 0.7,
        }

        results = many_generated_instances(config, solvers, seeds)
        all_results.extend(results)

    save_results_to_csv(all_results, "../Results/vary_steps_results.csv")
    return all_results


def run_vary_users_experiment():
    solvers = [BacktrackingSolver(), FptSolver()]
    seeds = [1, 2, 3, 4, 5]

    all_results = []

    for num_users in [5, 10, 20, 40]:
        config = {
            "num_steps": 6,
            "num_users": num_users,
            "num_sod": 2,
            "num_bod": 1,
            "auth_density": 0.7,
        }

        results = many_generated_instances(config, solvers, seeds)
        all_results.extend(results)

    save_results_to_csv(all_results, "../Results/vary_user_results.csv")
    return all_results


def run_vary_constraints_experiment():
    solvers = [BacktrackingSolver(), FptSolver()]
    seeds = [1, 2, 3, 4, 5]

    all_results = []

    for num_sod, num_bod in [(3, 1), (3, 1), (3, 1), (4, 2)]:
        config = {
            "num_steps": 10,
            "num_users": 10,
            "num_sod": num_sod,
            "num_bod": num_bod,
            "auth_density": 0.7,
        }

        results = many_generated_instances(config, solvers, seeds)
        all_results.extend(results)

    save_results_to_csv(all_results, "../Results/vary_constraints_results.csv")
    return all_results


def run_all_experiments():
    results = {
        "vary_steps": run_vary_steps_experiment(),
        "vary_users": run_vary_users_experiment(),
        "vary_constraints": run_vary_constraints_experiment(),
    }
    return results


if __name__ == "__main__":
    run_all_experiments()