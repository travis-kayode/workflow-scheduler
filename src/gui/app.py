import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from collections import defaultdict
import statistics
import threading
import shutil

from experiments.runner import many_generated_instances
from experiments.results import save_results_to_csv
from solvers.backtracking_solver import BacktrackingSolver
from solvers.fpt_solver import FptSolver

import matplotlib.pyplot as plt




_SOLVER_REGISTRY = {
    "Backtracking Solver": BacktrackingSolver,
    "FPT solver": FptSolver,
}


class WSPExperimentGUI:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("WSP Solver Experiment GUI")
        self.root.geometry("1050x720")
        self.root.resizable(True, True)

        self._last_results: list[dict] = []

        self._build_inputs()
        self._build_solver_toggles()
        self._build_plot_controls()
        self._build_output()

        self._build_status_bar()

   
    def _build_inputs(self) -> None:
        frame = ttk.LabelFrame(self.root, text="Experiment Configuration")
        frame.pack(fill="x", padx=10, pady=(10, 0))

        self.start_steps_var = tk.StringVar(value="4")
        self.end_steps_var = tk.StringVar(value="10")
        self.num_users_var = tk.StringVar(value="10")
        self.num_sod_var = tk.StringVar(value="3")
        self.num_bod_var = tk.StringVar(value="1")
        self.auth_density_var = tk.StringVar(value="0.7")
        self.seed_count_var = tk.StringVar(value="5")

        fields = [
            ("Start Steps", self.start_steps_var),
            ("End Steps", self.end_steps_var),
            ("Users", self.num_users_var),
            ("SoD Constraints", self.num_sod_var),
            ("BoD Constraints", self.num_bod_var),
            ("Auth Density", self.auth_density_var),
            ("Seed Count", self.seed_count_var),
        ]

        for col, (label, var) in enumerate(fields):
            ttk.Label(frame, text=label).grid(row=0, column=col, padx=5, pady=5)
            ttk.Entry(frame, textvariable=var, width=10).grid(row=1, column=col, padx=5, pady=5)

        self._run_btn = ttk.Button(frame, text="▶  Run Experiment", command=self._start_experiment_thread)
        self._run_btn.grid(row=1, column=len(fields), padx=10, pady=5)

        ttk.Button(frame, text="Clear Output", command=self._clear_output).grid(
            row=1, column=len(fields) + 1, padx=5, pady=5
        )

    def _build_solver_toggles(self) -> None:
        frame = ttk.LabelFrame(self.root, text="Solvers")
        frame.pack(fill="x", padx=10, pady=(4, 0))

        self._solver_vars: dict[str, tk.BooleanVar] = {}
        for col, name in enumerate(_SOLVER_REGISTRY):
            var = tk.BooleanVar(value=True)
            self._solver_vars[name] = var
            ttk.Checkbutton(frame, text=name, variable=var).grid(row=0, column=col, padx=10, pady=4, sticky="w")

    def _build_plot_controls(self) -> None:
        frame = ttk.LabelFrame(self.root, text="Actions")
        frame.pack(fill="x", padx=10, pady=(4, 0))

        ttk.Button(frame, text="Show Plot", command=self._show_plot).grid(row=0, column=0, padx=10, pady=4)
        ttk.Button(frame, text="Export CSV…", command=self._export_csv).grid(row=0, column=1, padx=5, pady=4)

    def _build_output(self) -> None:
        output_frame = ttk.LabelFrame(self.root, text="Results")
        output_frame.pack(fill="both", expand=True, padx=10, pady=(4, 0))

        scrollbar = ttk.Scrollbar(output_frame, orient="vertical")
        scrollbar.pack(side="right", fill="y")

        self._text_output = tk.Text(
            output_frame, wrap="word",
            yscrollcommand=scrollbar.set,
            font=("Georgia", 12),
        )
        self._text_output.pack(fill="both", expand=True, padx=5, pady=5)
        scrollbar.config(command=self._text_output.yview)

    def _build_status_bar(self) -> None:
        self._status_var = tk.StringVar(value="Ready.")
        status_bar = ttk.Label(
            self.root, textvariable=self._status_var,
            relief="sunken", anchor="w"
        )
        status_bar.pack(fill="x", padx=0, pady=(4, 0), side="bottom")



    def _parse_inputs(self) -> dict | None:
        """Parse and validate all experiment inputs.

        Returns a dict of validated parameters, or *None* on failure
        (an error dialog is shown before returning).
        """
        try:
            start_steps = int(self.start_steps_var.get())
            end_steps = int(self.end_steps_var.get())
            num_users = int(self.num_users_var.get())
            num_sod = int(self.num_sod_var.get())
            num_bod = int(self.num_bod_var.get())
            auth_density = float(self.auth_density_var.get())
            seed_count = int(self.seed_count_var.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "All fields must be numeric.")
            return None

        errors = []
        if start_steps < 1:
            errors.append("Start Steps must be ≥ 1.")
        if end_steps < start_steps:
            errors.append("End Steps must be ≥ Start Steps.")
        if num_users < 1:
            errors.append("Users must be ≥ 1.")
        if num_sod < 0:
            errors.append("SoD Constraints must be ≥ 0.")
        if num_bod < 0:
            errors.append("BoD Constraints must be ≥ 0.")
        if not (0.0 < auth_density <= 1.0):
            errors.append("Auth Density must be in the range (0, 1].")
        if seed_count < 1:
            errors.append("Seed Count must be ≥ 1.")

        active_solvers = [name for name, var in self._solver_vars.items() if var.get()]
        if not active_solvers:
            errors.append("At least one solver must be selected.")

        if errors:
            messagebox.showerror("Invalid Input", "\n".join(errors))
            return None

        return {
            "start_steps": start_steps,
            "end_steps": end_steps,
            "num_users": num_users,
            "num_sod": num_sod,
            "num_bod": num_bod,
            "auth_density": auth_density,
            "seed_count": seed_count,
            "active_solvers": active_solvers,
        }


    def _start_experiment_thread(self) -> None:
        params = self._parse_inputs()
        if params is None:
            return

        self._run_btn.config(state="disabled")
        self._set_status("Running experiment…")

        thread = threading.Thread(target=self._run_experiment, args=(params,), daemon=True)
        thread.start()

    def _run_experiment(self, params: dict) -> None:
        """Execute the experiment in a worker thread; post results to the main thread."""
        solvers = [_SOLVER_REGISTRY[name]() for name in params["active_solvers"]]
        seeds = list(range(1, params["seed_count"] + 1))
        all_results = []

        step_range = range(params["start_steps"], params["end_steps"] + 1)
        total_steps = len(step_range)

        for idx, num_steps in enumerate(step_range, start=1):
            self.root.after(0, self._set_status, f"Running… step {num_steps} ({idx}/{total_steps})")

            config = {
                "num_steps": num_steps,
                "num_users": params["num_users"],
                "num_sod": params["num_sod"],
                "num_bod": params["num_bod"],
                "auth_density": params["auth_density"],
            }
            results = many_generated_instances(config, solvers, seeds)
            all_results.extend(results)

        save_results_to_csv(all_results, "../Results/gui_results.csv")

        self.root.after(0, self._on_experiment_complete, all_results)

    def _on_experiment_complete(self, all_results: list[dict]) -> None:
        self._last_results = all_results
        self._display_summary(all_results)
        self._run_btn.config(state="normal")
        self._set_status(f"Done — {len(all_results)} result(s) collected.")
        self._show_plot()


    def _set_status(self, message: str) -> None:
        self._status_var.set(message)

    def _clear_output(self) -> None:
        self._text_output.delete("1.0", tk.END)

    def _write_output(self, text: str) -> None:
        self._text_output.insert(tk.END, text)

    def _display_summary(self, results: list[dict]) -> None:
        self._clear_output()

        grouped: dict[tuple, list[float]] = defaultdict(list)
        sat_counts: dict[tuple, int] = defaultdict(int)

        for row in results:
            key = (row["solver"], row["num_steps"])
            grouped[key].append(row["runtime"])
            if row["is_sat"]:
                sat_counts[key] += 1

        self._write_output("Experiment Summary\n")
        self._write_output("=" * 60 + "\n\n")

        prev_steps = None
        for (solver, num_steps), runtimes in sorted(grouped.items(), key=lambda x: (x[0][1], x[0][0])):
            if num_steps != prev_steps:
                if prev_steps is not None:
                    self._write_output("\n")
                prev_steps = num_steps

            avg_runtime = statistics.mean(runtimes)
            median_runtime = statistics.median(runtimes)
            min_runtime = min(runtimes)
            max_runtime = max(runtimes)
            sat_count = sat_counts[(solver, num_steps)]
            total_runs = len(runtimes)

            self._write_output(
                f"Steps: {num_steps:>3}  |  Solver: {solver}\n"
                f"  Runs : {total_runs}   SAT: {sat_count}/{total_runs}\n"
                f"  Mean : {avg_runtime:.6f} s\n"
                f"  Median: {median_runtime:.6f} s\n"
                f"  Min  : {min_runtime:.6f} s   Max: {max_runtime:.6f} s\n"
            )

        self._write_output("\n" + "=" * 60 + "\n")
        self._write_output("Results saved to experiments/gui_results.csv\n")



    def _show_plot(self) -> None:
        if not self._last_results:
            messagebox.showinfo("No Results", "Run an experiment first.")
            return

        self._plot_line(self._last_results)

    def _plot_line(self, results: list[dict]) -> None:
        grouped: dict[tuple, list[float]] = defaultdict(list)
        for row in results:
            grouped[(row["solver"], row["num_steps"])].append(row["runtime"])

        step_values = sorted({row["num_steps"] for row in results})
        solver_names = sorted({row["solver"] for row in results})

        fig, ax = plt.subplots(figsize=(8, 5))

        for solver_name in solver_names:
            x_vals, y_vals = [], []
            for step in step_values:
                runtimes = grouped.get((solver_name, step), [])
                if runtimes:
                    x_vals.append(step)
                    y_vals.append(statistics.mean(runtimes))
            ax.plot(x_vals, y_vals, marker="o", label=solver_name)

        ax.set_xlabel("Number of Steps")
        ax.set_ylabel("Average Runtime (seconds)")
        ax.set_title("Solver Runtime Comparison — Mean")
        ax.legend()
        ax.grid(True)
        fig.tight_layout()
        plt.show()


    def _export_csv(self) -> None:
        if not self._last_results:
            messagebox.showinfo("No Results", "Run an experiment first.")
            return

        dest = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            initialfile="wsp_results.csv",
            title="Save Results As",
        )
        if not dest:
            return

        try:
            shutil.copy("experiments/gui_results.csv", dest)
            self._set_status(f"Exported to {dest}")
        except OSError as exc:
            messagebox.showerror("Export Failed", str(exc))


if __name__ == "__main__":
    root = tk.Tk()
    app = WSPExperimentGUI(root)
    root.mainloop()