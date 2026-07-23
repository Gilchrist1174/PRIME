class TargetSelector:


    def __init__(self):
        self.target = None



    def select(self, persons, frame_width):


        if len(persons) == 0:
            self.target = None
            return None



        center_camera = frame_width / 2


        best_person = None
        smallest_distance = float("inf")



        for person in persons:


            x1, y1, x2, y2 = person["box"]


            person_center = (x1 + x2) / 2


            distance = abs(
                center_camera - person_center
            )



            if distance < smallest_distance:

                smallest_distance = distance
                best_person = person



        self.target = best_person


        return self.target