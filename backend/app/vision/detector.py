from ultralytics import YOLO


# Chargement du modèle YOLO
model = YOLO("yolov8n.pt")


def detect_objects(frame):

    # Détection avec YOLO
    results = model(frame)

    detections = []

    # Parcours des résultats
    for result in results:

        boxes = result.boxes

        # Parcours des objets détectés
        for box in boxes:

            # Classe de l'objet
            cls = int(box.cls[0])

            # Niveau de confiance
            confidence = float(box.conf[0])

            # Coordonnées de la boîte
            x1, y1, x2, y2 = box.xyxy[0]

            detection = {
                "class": cls,
                "confidence": confidence,
                "box": (
                    int(x1),
                    int(y1),
                    int(x2),
                    int(y2)
                )
            }

            detections.append(detection)

    return detections


def detect_person(frame):
    objets=detect_objects(frame)
    persons = []
    for obj in objets:
        if obj["class"] == 0:
            persons.append(obj)
    return persons