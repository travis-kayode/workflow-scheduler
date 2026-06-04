from .constraint import Constraint

class SeparationOfDuty(Constraint):
    def __init__(self, s1, s2):
        self.s1 = s1
        self.s2 = s2 
    
    def is_violated(self, assignment):
        if not assignment.is_assigned(self.s1) or not assignment.is_assigned(self.s2):
            return False
        
        if assignment.get(self.s1) == assignment.get(self.s2):
            return True
        else:
            return False
        
    def is_violated_pattern(self, pattern):
        if not pattern.assigned_to_block(self.s1) or not pattern.assigned_to_block(self.s2):
            return False
        
        if pattern.block_of(self.s1) == pattern.block_of(self.s2):
            return True 
        else:
            return False
        
    
    def involves(self, step):
        if step == self.s1 or step == self.s2:
            return True 
        else:
            return False