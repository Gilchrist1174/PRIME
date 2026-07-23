import cv2
import time

from app.vision.detector import detect_person
from app.vision.Target_Selector import TargetSelector
from app.vision.tracker import PersonTracker
from app.vision.image_utils import rectangle, put_text

def start_camera():

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Erreur : caméra impossible à ouvrir")
        return


    selector = TargetSelector()
    tracker = PersonTracker()

    previous_time = 0


    while True:

        ret, frame = cap.read()

        if not ret:
            break


        persons = detect_person(frame)


        selected_target = selector.select(
            persons,
            frame.shape[1]
        )


        target = tracker.update(
            selected_target
        )


        for person in persons:

            x1, y1, x2, y2 = person["box"]
            confidence = person["confidence"]


            if person == target:

                frame = rectangle(
                    frame,
                    x1,
                    y1,
                    x2,
                    y2,
                    color=(0,255,0)
                )

                frame = put_text(
                    frame,
                    f"TARGET {confidence:.2f}",
                    x1,
                    y1-10,
                    color=(0,255,0)
                )


            else:

                frame = rectangle(
                    frame,
                    x1,
                    y1,
                    x2,
                    y2
                )


        current_time = time.time()

        fps = 1/(current_time - previous_time) if previous_time else 0

        previous_time = current_time


        frame = put_text(
            frame,
            f"FPS: {fps:.1f}",
            20,
            40
        )


        cv2.imshow(
            "PRIME Vision",
            frame
        )


        if cv2.waitKey(1) & 0xff == ord("q"):
            break


    cap.release()
    cv2.destroyAllWindows()