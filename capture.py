import cv2
import os
import time


def capture_faces():

    name = input(
        "Enter student name: "
    ).strip().lower()


    path = os.path.join(
        "dataset",
        name
    )


    os.makedirs(
        path,
        exist_ok=True
    )


    cam = cv2.VideoCapture(
        0,
        cv2.CAP_DSHOW
    )


    detector = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )


    count = 0


    print(
        "Show front, left, right faces"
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


            count += 1


            cv2.imwrite(

                os.path.join(
                    path,
                    f"{count}.jpg"
                ),

                face

            )


            print(
                f"Image {count} Saved"
            )


            cv2.rectangle(
                img,
                (x,y),
                (x+w,y+h),
                (0,255,0),
                2
            )


            time.sleep(0.7)


            if count >= 10:

                cam.release()

                cv2.destroyAllWindows()

                print(
                    "Capture Completed"
                )

                return


        cv2.imshow(
            "Student Registration",
            img
        )


        if cv2.waitKey(1) == 27:
            break


    cam.release()

    cv2.destroyAllWindows()