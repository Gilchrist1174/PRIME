class PersonTracker:


    def __init__(self):

        self.target = None



    def update(self, selected_target):


        if selected_target is None:

            self.target = None

            return None



        self.target = selected_target


        return self.target