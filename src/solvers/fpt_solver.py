from .base_solver import BaseSolver
from .pattern import Pattern
from domain.assignment import Assignment
import time


class FptSolver(BaseSolver):
    def name(self):
        return "FPT solver"   
    def solve(self, problem_instance):
        self.start = time.perf_counter()
        self.final_assignment = None
        pattern = Pattern(problem_instance.steps)

        self.success = self._search(problem_instance, pattern)


        realised = self.final_assignment

        self.stop = time.perf_counter()

        self.runtime = self.stop - self.start

        return {
            "is_sat" : self.success,
            "assignment" : realised.assignments if realised else None,
            "runtime" : self.runtime

        }
    
    def _search(self, problem_instance, pattern):

        #Base case
        if pattern.is_complete():
            realised = self._realise_pattern(problem_instance, pattern)
            if realised is not None:
                self.final_assignment = realised
                return True
            return False
    
        #Finding the next unassigned step 
        s = None
        for step in problem_instance.steps:
            if pattern.assigned_to_block(step) is False:
                s = step
                break

        #Branch A : Existing blocks 
        for block in pattern.blocks:
            pattern.add_to_block(s, block)
            violated = any(constraint.is_violated_pattern(pattern) for constraint in problem_instance.constraints_by_step[s])
            if not violated:
                success = self._search(problem_instance, pattern)
                if success:
                    return True
                
            pattern.remove(s)
        
        #Branch B: New block
        pattern.create_new_block(s)
        violated = any(constraint.is_violated_pattern(pattern) for constraint in problem_instance.constraints_by_step[s])
        if not violated:
            success = self._search(problem_instance, pattern)
            if success:
                return True
                
        pattern.remove(s)
        
        
        return False
    

    def _realise_pattern(self, problem_instance, pattern):
        assignment = Assignment(problem_instance.steps)

        used_users = set()

        for block_id, step_set in pattern.get_blocks().items():
            steps_in_block = list(step_set)

            common_users = set(problem_instance.auth_set[steps_in_block[0]])

            for step in steps_in_block[1:]:
                common_users = common_users.intersection(problem_instance.auth_set[step])

            # remove users already assigned to another block
            common_users = common_users - used_users

            if not common_users:
                return None

            chosen_user = next(iter(common_users))
            used_users.add(chosen_user)

            for step in steps_in_block:
                assignment.assign(step, chosen_user)

        return assignment
                    
                    

