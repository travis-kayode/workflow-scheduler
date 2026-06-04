class Constraint:
    def involves(self, step):
       raise NotImplementedError
    
    def is_violated(self, assignment):
        raise NotImplementedError