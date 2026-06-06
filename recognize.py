import cv2
import pandas as pd
import os
import json
from datetime import datetime


def mark_attendance():


    if not os.path.exists(
        "trainer.yml"
    ):

        print(
            "Register student first"
        )

        input()

        return


    if not os.path.exists(
        "names.json"
    ):

        print(
            "Register student first"
        )

        input()

        return


    recognizer = cv2.face.LBPHFaceRecognizer_create()


    recognizer.read(
        "trainer.yml"
    )


    with open(
        "names.json"
    ) as f:

        names = json.load(
            f
        )


    detector = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )


    # STRONG WINDOWS CAMERA FIX
    cam = cv2.VideoCapture(
        0,
        cv2.CAP_DSHOW
    )


    if not cam.isOpened():

        print(
            "Camera not opening"
        )

        input()

        return


    print(
        "Recognition Started"
    )


    while True:


        ret, img = cam.read()


        if not ret:
            continue


        gray = cv2.cvtColor(
            img,
            cv2.COLOR_BGR2GRAY
        )


        faces = detector.detectMultiScale(
            gray,
            1.2,
            5
        )


        for (x, y, w, h) in faces:


            face = gray[
                y:y+h,
                x:x+w
            ]


            face = cv2.resize(
                face,
                (200, 200)
            )


            student_id, confidence = recognizer.predict(
                face
            )


            if confidence < 65:


                name = names[
                    str(student_id)
                ]


                cv2.putText(
                    img,
                    name,
                    (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,255,0),
                    2
                )


                now = datetime.now()


                date = now.strftime(
                    "%d-%m-%Y"
                )


                time = now.strftime(
                    "%H:%M:%S"
                )


                if os.path.exists(
                    "attendance.csv"
                ):

                    df = pd.read_csv(
                        "attendance.csv"
                    )

                else:

                    df = pd.DataFrame(
                        columns=[
                            "Name",
                            "Date",
                            "Time"
                        ]
                    )


                df.loc[
                    len(df)
                ] = [
                    name,
                    date,
                    time
                ]


                df.to_csv(
                    "attendance.csv",
                    index=False
                )


                print(
                    "Attendance Saved"
                )


                cv2.imshow(
                    "Recognition",
                    img
                )


                cv2.waitKey(
                    2000
                )


                cam.release()

                cv2.destroyAllWindows()

                return


            else:


                cv2.putText(
                    img,
                    "Unknown",
                    (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,0,255),
                    2
                )


            cv2.rectangle(
                img,
                (x,y),
                (x+w,y+h),
                (0,255,0),
                2
            )


        cv2.imshow(
            "Recognition",
            img
        )


        if cv2.waitKey(1) == 27:
            break


    cam.release()

    cv2.destroyAllWindows()


if __name__ == "__main__":

    mark_attendance()