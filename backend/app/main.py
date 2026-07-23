from app.core.prime_engine import PrimeEngine
import cv2


def main():

    prime = PrimeEngine()

    print("PRIME AI v1.0 ONLINE")
    print()
    print("Modules :", prime.status())


    cap = cv2.VideoCapture(0)


    while True:

        ret, frame = cap.read()

        if not ret:
            break


        result = prime.process_vision(frame)
        print(prime.state.get_state())


        if result:

            for obj in result:

                x1, y1, x2, y2 = obj["box"]

                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0,255,0),
                    2
                )


                cv2.putText(
                    frame,
                    "TARGET",
                    (x1,y1-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0,255,0),
                    2
                )


        cv2.imshow(
            "PRIME AI Vision",
            frame
        )


        if cv2.waitKey(1) & 0xff == ord("q"):
            break



    cap.release()
    cv2.destroyAllWindows()



if __name__ == "__main__":
    main()