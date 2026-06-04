# Workflow Scheduler

A Python-based workflow scheduling system implementing the **Workflow Satisfiability Problem (WSP)** with support for **Separation of Duty (SoD)** and **Binding of Duty (BoD)** constraints.

The project compares two approaches to solving workflow assignment problems:

* **Backtracking Search** – explores assignments through exhaustive search.
* **Fixed Parameter Tractable (FPT) Solver** – uses pattern-based representations to reduce the search space and improve scalability.

An interactive graphical user interface (GUI) allows users to generate workflow instances, configure constraints, run experiments, and visualise solver performance.

This project was developed as part of my final-year Computer Science project at Royal Holloway, University of London.

---

## Features

* Model workflow instances with:

  * Workflow steps
  * Users
  * Authorisation relations
  * Security constraints

* Support for:

  * Separation of Duty (SoD)
  * Binding of Duty (BoD)

* Multiple solving approaches:

  * Backtracking Solver
  * Fixed Parameter Tractable (FPT) Solver

* Interactive GUI for:

  * Generating workflow instances
  * Configuring constraints
  * Running experiments
  * Comparing solver performance

* Experimental evaluation tools

* Runtime visualisation using graphs

* CSV export for experimental results

---

## Technologies Used

* Python
* Tkinter
* Matplotlib
* PyTest
* Git

---

## Screenshots

### Main Application

Add a screenshot of the GUI here.

```md
![Main GUI](screenshots/gui.png)
```

### Runtime Comparison Graph

Add a screenshot of one of your generated runtime comparison graphs here.

```md
![Runtime Comparison](screenshots/runtime_comparison.png)
```

---

## Project Structure

```text
workflow-scheduler/
│
├── constraints/
├── domain/
├── experiments/
├── gui/
├── solvers/
├── tests/
├── screenshots/
│
├── README.md
├── requirements.txt
└── .gitignore
```

### Key Components

#### constraints/

Contains workflow constraint implementations, including Separation of Duty and Binding of Duty relationships.

#### domain/

Core workflow models and data structures used throughout the system.

#### experiments/

Experimental drivers used to generate instances, evaluate solver performance, and produce runtime comparisons.

#### gui/

Graphical User Interface used to configure and execute workflow scheduling experiments.

#### solvers/

Implementation of the Backtracking and FPT solving algorithms.

#### tests/

Unit tests used to verify correctness of workflow models, constraints, and solver behaviour.

---

## Experimental Results

The project evaluates the performance of Backtracking and FPT approaches across workflow instances of increasing complexity.

### Key Findings

* Both approaches perform similarly on small workflow instances.
* Backtracking runtime increases rapidly as workflow size grows.
* The FPT solver remains significantly more scalable as the number of workflow steps increases.
* The performance gap becomes increasingly noticeable for larger problem instances.

These results demonstrate the practical advantages of parameterised approaches for solving constrained workflow assignment problems.

---

## Installation

### Requirements

* Python 3.10+
* pip

### Install Dependencies

```bash
pip install matplotlib pytest
```

---

## Running the Application

### Launch GUI

```bash
python3 -m gui.app
```

### Run Experiments

```bash
python3 -m experiments.driver
```

---

## Testing

Run the unit test suite with:

```bash
pytest
```

---

## Future Work

Potential future extensions include:

* Additional workflow constraints
* More advanced optimisation techniques
* Web-based deployment
* Cloud-hosted scheduling services
* Workforce scheduling applications
* Logistics and driver allocation systems
* Real-world route and resource planning integrations

---

## What I Learned

This project provided practical experience in:

* Algorithm design and analysis
* Object-oriented software development
* Security-focused workflow modelling
* Experimental evaluation and benchmarking
* GUI development in Python
* Test-driven development and software verification
* Version control using Git

---

## Author

**Travis Kayode**

BSc Computer Science (Software Engineering)
Royal Holloway, University of London
