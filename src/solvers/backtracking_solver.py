from .base_solver import BaseSolver
from domain.assignment import Assignment
import time 
class BacktrackingSolver(BaseSolver):
    def name(self):
        return "Backtracking Solver"    
    def solve(self, problem_instance):
        self.start = time.perf_counter()

        #creating the empty assingment dict
        assignment = Assignment(problem_instance.steps)

        self.success = self._search(problem_instance, assignment)

        self.stop = time.perf_counter()

        self.runtime = self.stop - self.start

        self.runtime = self.runtime

        return {
            "is_sat" : self.success,
            "assignment" : assignment.assignments if self.success else None,
            "runtime" : self.runtime
        }


    def _search(self ,problem_instance, assignment):

        #base case assignment complete 
        if assignment.is_complete() is True:
            return True
        
        
        #finding the next unassigned step
        s = None
        for steps in problem_instance.steps:
            if assignment.is_assigned(steps) is False:
                s = steps
                break
    
        
        #recursive solver
        for user in problem_instance.auth_set[s]:
            assignment.assign(s, user)
            violated = any(constraint.is_violated(assignment) for constraint in problem_instance.constraints_by_step[s])
            if not violated:
                success = self._search(problem_instance, assignment)
                if success:
                    return True
                
            
            assignment.unassign(s)
        
        
        return False
            

