class Assignment:
    def __init__(self, steps):
        self.steps = steps
        self.create_assignments(self.steps)
        
    def check_step(self, step):
        if step not in self.assignments:
            raise ValueError(f"Step: {step} does not exist")
        
    def create_assignments(self, steps):
        self.assignments = {}
        for step in steps:
            self.assignments[step] = None
    
    def is_assigned(self, step):
        self.check_step(step)
        if self.assignments[step] is None:
            return False
        else:
            return True
            
        
    
    def is_complete(self):
        for step in self.assignments:
            if self.is_assigned(step) is False:
                return False
        return True

    
    def get(self, step):
        self.check_step(step)
        return self.assignments[step]
        
    def assign(self, step, user):
        self.check_step(step)
        if self.assignments[step] is None:
            self.assignments[step] = user
        else:
            raise ValueError(f"Step: {step} has already been assigned to user: {user}")
    
    def unassign(self, step):
        self.check_step(step)
        self.assignments[step] = None


