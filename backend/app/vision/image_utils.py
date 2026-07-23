import cv2


def resized_image(image, width, height):
    return cv2.resize(image, (width, height))


def grayscale(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


def rectangle(frame, x1, y1, x2, y2, color=(255,0,0)):

    cv2.rectangle(
        frame,
        (x1,y1),
        (x2,y2),
        color,
        2
    )

    return frame


def put_text(image, text, x, y, color=(255,0,0)):

    cv2.putText(
        image,
        text,
        (x,y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        color,
        2
    )

    return image


def save_image(image,path):

    cv2.imwrite(path,image)