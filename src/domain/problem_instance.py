from constraints.separation_of_duty import SeparationOfDuty 
from constraints.binding_of_duty import BindingOfDuty

class ProblemInstance:
    def __init__(self, steps, users, auth, sod, bod):
        self.steps = steps
        self.users = users
        self.auth = auth
        self.sod = sod
        self.bod = bod
        #Made these lists into sets to ensure fast searching 0(1) time instead of O(n)
        self.steps_set = set(steps)
        self.users_set = set(users)
        self.auth_set = {step: set(auth[step]) for step in auth}    
        self.validation()

        
        self.constraints = []
        for (s1, s2) in self.sod:
            temp = SeparationOfDuty(s1, s2)
            self.constraints.append(temp)
        for (s1, s2) in self.bod:
            temp = BindingOfDuty(s1, s2)
            self.constraints.append(temp)

        self.constraints_by_step = {}
        for step in self.steps:
            self.constraints_by_step[step] = [c for c in self.constraints if c.involves(step)]

    def validation(self):
        # Validate all steps in auth are valid steps
        for step in self.auth:
            if step not in self.steps:
                raise ValueError(f"Step '{step}' in auth is not in steps list.")
        # Validate all steps in SoD and BoD are valid.
        for s1, s2 in self.sod:
            if s1 not in self.steps or s2 not in self.steps:
                raise ValueError(f"Steps '{s1}' and '{s2}' in SoD are not both in steps list.")
        for s1, s2 in self.bod:
            if s1 not in self.steps or s2 not in self.steps:
                raise ValueError(f"Steps '{s1}' and '{s2}' in BoD are not both in steps list.")
        # Validating that each step has at least one auth user
        for step in self.steps:
            if step not in self.auth or not self.auth[step]:
                raise ValueError(f"Step '{step}' does not have any authorised users!")
            for user in self.auth[step]:
                if user not in self.users:
                    raise ValueError(f"User: {user} in '{step}' doesnt exist.")
        
        #checking that all attributes correct type 
        if not isinstance(self.steps, list):
            raise ValueError(f"Steps must be a list")
        if not isinstance(self.users, list):
            raise ValueError(f"Users must be a list")
        if not isinstance(self.auth, dict):
            raise ValueError(f"Auth must be a dict")
        if isinstance(self.sod, list):
            for pair in self.sod:
                if ( not isinstance(pair,list) and not isinstance(pair, tuple) ) or len(pair) != 2:
                    raise ValueError(f"SoD rules must be a pair")
        if not isinstance(self.sod, list):
            raise ValueError(f"SoD must be a list")
        
        if isinstance(self.bod, list):
            for pair in self.bod:
                if ( not isinstance(pair, list) and not isinstance(pair, tuple) ) or len(pair) != 2:
                    raise ValueError(f"BoD rules must be a pair")
        if not isinstance(self.bod, list):
            raise ValueError(f"BoD must be a list")
     
