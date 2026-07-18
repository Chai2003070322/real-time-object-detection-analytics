import cv2
import numpy as np
from collections import defaultdict
from database import create_database, save_detection
import time


create_database()

last_saved_time = time.time()


net = cv2.dnn.readNet("yolov3.weights", "yolov3.cfg")

layer_names = net.getLayerNames()

output_layers = [
    layer_names[i - 1]
    for i in net.getUnconnectedOutLayers().flatten()
]


with open("coco.names", "r") as f:
    classes = [
        line.strip()
        for line in f.readlines()
    ]


cap = cv2.VideoCapture(0)


while True:


    ret, frame = cap.read()

    
    if not ret:
        print("Error: Unable to access camera.")
        break

    height, width, _ = frame.shape


    
    blob = cv2.dnn.blobFromImage(
        frame,
        1 / 255.0,
        (416, 416),
        swapRB=True,
        crop=False
    )

    net.setInput(blob)

    
    outs = net.forward(output_layers)


    
    class_ids = []
    confidences = []
    boxes = []


    
    for out in outs:

        for detection in out:

            scores = detection[5:]

            class_id = np.argmax(scores)

            confidence = scores[class_id]


            
            if confidence > 0.5:

                center_x = int(
                    detection[0] * width
                )

                center_y = int(
                    detection[1] * height
                )

                w = int(
                    detection[2] * width
                )

                h = int(
                    detection[3] * height
                )


                x = int(
                    center_x - w / 2
                )

                y = int(
                    center_y - h / 2
                )


                boxes.append(
                    [x, y, w, h]
                )

                confidences.append(
                    float(confidence)
                )

                class_ids.append(
                    class_id
                )


    
    indexes = cv2.dnn.NMSBoxes(
        boxes,
        confidences,
        0.5,
        0.4
    )


    
    object_count = defaultdict(int)


    
    for i in indexes:
        if isinstance(i, (list, tuple, np.ndarray)):
            i = i[0]
        label = str(classes[class_ids[i]])
        object_count[label] += 1

        x, y, w, h = boxes[i]

        cv2.rectangle(
           frame,
           (x, y),
           (x + w, y + h),
           (0, 255, 0),
           2
        )

        cv2.putText(
           frame,
           label,
           (x, y - 10),
           cv2.FONT_HERSHEY_SIMPLEX,
           0.6,
           (0, 255, 0),
           2
         )


    
    y_offset = 20


    for obj, count in object_count.items():

        text = f"{obj}: {count}"

        cv2.putText(
            frame,
            text,
            (10, y_offset),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 0, 0),
            2
        )

        y_offset += 20


    
    current_time = time.time()


    
    if current_time - last_saved_time >= 5:

        for obj, count in object_count.items():

            save_detection(
                obj,
                count
            )

        last_saved_time = current_time


    
    cv2.imshow(
        "Object Detection",
        frame
    )


    
    if cv2.waitKey(1) == 27:
        break



cap.release()
cv2.destroyAllWindows()