class Pattern:
    def __init__(self, steps):
        self.steps = steps
        self.blocks = {} 
        self.step_to_block = {}
        self.next_block_id = 1

    def create_new_block(self, step):
        new_block_id = self.next_block_id

        new_block = {step}

        self.blocks[new_block_id] = new_block

        self.step_to_block[step] = new_block_id

        self.next_block_id += 1
        
    def add_to_block(self, step, block_id):
        self.blocks[block_id].add(step)

        self.step_to_block[step] = block_id

    def assigned_to_block(self, step):
        if step not in self.step_to_block:
            return False
        else:
            return True
        

    
    def remove(self, step):
        block_id = self.step_to_block[step]
        self.step_to_block.pop(step)

        self.blocks[block_id].remove(step)

        if len(self.blocks[block_id]) == 0:
            self.blocks.pop(block_id)

    def block_of(self, step):
        if step in self.step_to_block:
            return self.step_to_block[step]
        else:
            return None
        

    
    def is_complete(self):
        for step in self.steps:
            if step not in self.step_to_block:
                return False 
        
        return True

    
    def get_blocks(self):
        return self.blocks
    

