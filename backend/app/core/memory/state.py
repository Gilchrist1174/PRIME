class PrimeState:

    def __init__(self):

        self.target = None
        self.mode = "idle"


    def set_target(self, target):

        self.target = target
        self.mode = "tracking"


    def clear_target(self):

        self.target = None
        self.mode = "idle"


    def get_state(self):

        return {
            "target": self.target,
            "mode": self.mode
        }