import csv

def save_results_to_csv(results, filepath):
    if not results:
        raise ValueError("No experiment results to write.")

    fieldnames = results[0].keys()

    with open(filepath, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(results)