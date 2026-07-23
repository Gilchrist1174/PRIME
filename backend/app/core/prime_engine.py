from app.speech.transcriber import transcribe
from app.vision.detector import detect_person
from app.vision.Target_Selector import TargetSelector
from app.vision.tracker import PersonTracker
from app.core.memory.state import PrimeState


class PrimeEngine:

    def __init__(self):

        self.selector = TargetSelector()
        self.tracker = PersonTracker()
        self.state = PrimeState()

        print("PRIME Engine ONLINE")


    def status(self):

        return {
            "speech": True,
            "vision": True,
            "tracking": True
        }

    def process_vision(self, frame):

        persons = detect_person(frame)

        target = self.selector.select(
            persons,
            frame.shape[1]
        )

        tracked = self.tracker.update(target)

        if tracked:

            self.state.set_target("Person")

            return [tracked]


        else:

            self.state.clear_target()

            return []